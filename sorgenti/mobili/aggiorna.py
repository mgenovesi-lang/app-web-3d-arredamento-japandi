"""Il controllo di ogni giorno: rilegge i prodotti nei negozi, aggiorna i prezzi e mette da parte quelli che non si possono comprare.

Lo lancia GitHub (.github/workflows/listino.yml); a mano: python aggiorna.py [--prova]
listino.json tiene tutto: i prodotti, le cinque scelte di ogni mobile e le riserve. Chi e' esaurito lascia il posto alla prima riserva
e lo riprende quando torna; chi e' sparito dal negozio esce. Quando le riserve sono poche se ne cercano di nuove (cerca.py).
Alla fine scrive ../../mobili.json, che e' quello che legge l'app. Solo libreria standard."""
import datetime, json, math, os, re, sys, threading, time
import cerca as C, negozi as N

QUI = os.path.dirname(os.path.abspath(__file__)); LIS, APP = os.path.join(QUI, 'listino.json'), os.path.join(QUI, '..', '..', 'mobili.json')
SCELTE, RISERVE, ATTESA = 5, 2, 45          # quante se ne mostrano, quante se ne tengono pronte, giorni in cui si aspetta che un esaurito torni
CERCA, MINUTI, PAUSA, CIECO = 14, 25, 7, 21     # mobili per cui si cerca in un giorno e per quanto, giorni fra due ricerche a vuoto, giorni senza riuscire a leggere un prodotto

num = lambda x: f'{x:.1f}'.rstrip('0').rstrip('.').replace('.', ',')
def testo_misure(v, r=None):
    a, b, h = C.lati(v, r)
    if r and r is C.R['tenda'] or r is C.R['tendaC']: return f'{num(a)} × {num(h)} a telo'
    if v['d'][1] is None and a and not (r and r['tondo'] and h and abs(a - h) < 4) and (r is None or r['tondo'] or re.search(r'[Øø]|rotond|\btond', v['n'], re.I)): return f'Ø {num(a)}' + (f' × {num(h)}' if h else '')
    if r and r['ritto'] and v['d'][0] and v['d'][1]: return f"{num(v['d'][0])} × {num(v['d'][1])}"
    if r and r['tondo'] and a and (b or h) and all(abs(a - x) < 4 or x < 9 for x in (b, h) if x): return f'Ø {num(a)}'
    if a and b: return ' × '.join(num(x) for x in (a, b, h) if x)
    return f'{num(a)} (larghezza)' if a else f'altezza {num(h)}' if h else ''
COLORI = r"(?:bianc|beige|marron|grigi|natural|crema|panna|tortora|ros[ae]\b|verde|chiar|avorio|legno\b|finta|capiente|bouclé|boucl|impiallacc|ecru|noce\b|rovere\b|multicolor|alt[oi] \d|lin[oa]\b|iuta|juta|metallo|tessuto|ciniglia)"
def nome(v):
    """il titolo del negozio, accorciato: che cos'e' e il nome della serie"""
    n, s = re.sub('ppendibiti', 'ppendiabiti', re.sub(r'^SONGMICS |\bda interno ', '', v['n'])).replace('Round dining table', 'Tavolo da pranzo rotondo'), v['s']
    if s == 'i':
        m = re.match(r'((?:[A-ZÅÄÖØÉ0-9]{2,}[ /]*)+)\s+(.*?)(?: - .*)?$', n); t = (re.sub(r' \d+x\d+.*', '', m[2].split(',')[0]) + ' ' + m[1].strip()) if m else n.split(' - ')[0]; return (t[:1].upper() + t[1:])[:60]
    m = re.search(r'pannell\w .*?(bianco|nero|beige) con listell\w (.*?) - (\w+)', n, re.I)
    if m: return f"{'Pannelli' if 'Set' in n else 'Pannello'} a listelli {m[3]}, {m[2]} su {m[1]}"
    w = re.search(r' - ([^-]+)$', n) if s == 'd' else re.search(r'\b[A-Z]{3,}(?: [A-Z0-9]+)*\b', n) if s in 'bo' else re.search(r"\b([A-Z][\w']+)$", n) if s == 'k' else re.search(r"\b([A-Z][\w']+)(?= (?:Grigi|Beige|Bianc|Crema|Natur|Verde|Ros|Marron|Multi|Panna|Avorio|Terra|Giall|Blu|Tortora|Taupe|Sabbia))", n) if s == 't' else None; serie = (w[1] if s in 'dkt' else w[0]) if w else ''
    serie = ' '.join(x for x in re.split(r' con ', serie)[0].split() if not re.match(r'(kids|design)$', x, re.I) or s == 'd').title() if serie.isupper() or s == 'd' else serie
    t = n[:w.start()] if w and s != 'd' and w.start() > 3 else re.sub(r' - [^-]+$', '', n) if w else n
    t = re.sub(r'(?:[ØøL↑]?\s?\d+(?:[.,]\d+)?\s*(?:cm)?\s*[xX×/]\s*)+[HPh]?\d+(?:[.,]\d+)?\s?h?\s*(?:cm)?|[ØøO↑]\s?\d+(?:[.,]\d+)?(?:\s*cm)?|\b[HLPD]?\d+(?:[.,]\d+)?\s?h?\s*cm\b|[ØøO↑]\s?\d+|\b[LD]\d+\b', ' ', t)
    t = re.split(r'\s(?:(?:in|con|effetto|colore?i?|da interno|stile|a forma|finitura|e|ed|moderno|salvaspazio)\b|' + COLORI[3:-1] + r')|\s(?:da|per)(?= ?$)|,| - |\(|;', re.sub(r'\s+', ' ', t), flags=re.I)[0].strip(' -,.')
    t = re.sub(r'(?:\s(?:da|di|per|con|in|cm|e|il|a))+\s*$', '', t)
    if serie and serie.lower() not in t.lower(): t += ' ' + serie
    if ' ' not in t: t += next((' ' + x for x in re.findall(r'rotondo|tondo|ovale', n)), '') + next((' in ' + x for x in re.findall(r'\b(rovere|bambù|pino|teak|acacia|legno|juta|rafia|cotone|lino|acciaio|rattan)\b', n, re.I)), '')
    t = re.sub(r'\s+', ' ', re.sub(r'[^\w\s/\'’.-]', '', t)); t = t if len(t) <= 56 else t[:56].rsplit(' ', 1)[0]; return t[:1].upper() + t[1:]
def chiave(s, n):
    """due prodotti con la stessa chiave sono lo stesso mobile in un'altra misura o colore: non si propongono insieme"""
    w = [x for x in re.findall(r"[\w'’]+", re.sub(r' \((set|coppia).*| kids$|, .*', '', n, flags=re.I))]; return s, w[-1].lower() if len(w) > 1 and w[-1][:1].isupper() else n[:16].lower()
def avviso(v):
    """che cosa non e' compreso, quando il titolo lo fa capire"""
    n = v['n']
    if re.match(r'paralume|\S+ paralume', n, re.I): return 'È solo il paralume: cavo e lampadina si comprano a parte.'
    if v['s'] == 'i':
        if re.search(r'Struttura letto|\bLettino\b', n): return 'Materasso a parte.'
        if re.search(r'\bCucina\b', n): return 'Elettrodomestici e lavello si comprano a parte.'
        if re.search(r'Mobile per lavabo con', n): return 'Il lavabo si compra a parte.'
def materia(v):
    """materiali e colore: quelli della scheda, altrimenti quel che dice il titolo"""
    a = v['a']
    if not a and v['s'] == 'i' and ' - ' in v['n']: a = re.sub(r',? ?\d+(?:[x,.]\d+)*(?: cm)?$', '', v['n'].split(' - ', 1)[1])
    if not a: a = ', '.join(dict.fromkeys(x.lower() for x in re.findall(r'\b(legno(?: di \w+)?|frassino|truciolato|ceramica|bambù|rattan|acciaio|metallo|vetro|velluto|tessuto|lino|cotone|juta|rovere|pino|quercia|noce|bianc[oa]|beige|naturale|grigio|nero)\b', v['n'], re.I)))
    return (a[:1].upper() + a[1:])[:80]
def pezzi(n):
    """quanti ce ne sono in una confezione"""
    m = re.search(r'\b(?:set|pack|pacco|confezione) (?:di|da) (\d)\b(?! (?:cassett|ante|ripian))|^(\d) (?:sedie|poltrone|comodini|sgabelli)|\b[Cc]oppia\b', n, re.I); return int(m[1] or m[2] or 2) if m else 1
def scrivi_prodotto(v, oggi, vecchio=None, r=None):
    """la voce del listino; nome, misure, materiali e note scritti a mano restano"""
    p = dict(vecchio or {}); p.update(s=v['s'], c=p.get('c') or v['c'], u=p.get('u') or v['u'], p=v['p'], v=oggi)
    p.setdefault('n', nome(v)); p.setdefault('m', testo_misure(v, r)); p.setdefault('a', materia(v)); p.setdefault('d', v['d']); p.setdefault('f', v['f'])
    for k, x in (('o', v.get('o')), ('sp', v.get('sp') or (N.deghi_sped(v['kg']) if v['s'] == 'd' and v.get('kg') else None))):
        if x: p[k] = x
        else: p.pop(k, None)
    if not vecchio and pezzi(v['n']) > 1: p['n'] = (p['n'] if re.search(r'\b(set|coppia|pack)\b', p['n'], re.I) else f"{p['n']} (set di {pezzi(v['n'])})"); p['x'] = f"Il prezzo è per {pezzi(v['n'])} pezzi."; p['k'] = pezzi(v['n'])
    p.setdefault('b', v['p'])
    if not vecchio and not p.get('x') and avviso(v): p['x'] = avviso(v)
    p.pop('z', None); return p
def sku(v): return v['s'] + '-' + (v['u'].rstrip('/').rsplit('-', 1)[-1] if v['s'] == 'i' else v['c'])
def foto_ok(u, s):
    """la foto si apre?"""
    try: r = N.urllib.request.urlopen(N.urllib.request.Request(u + ('?f=xxs' if s == 'i' else ''), headers={'User-Agent': N.UA}), timeout=25); return r.status == 200 and 'image' in r.headers.get('content-type', '')
    except N.urllib.error.HTTPError as e: return e.code not in (404, 410, 403)
    except Exception: return True          # la rete non va: non si decide nulla

def controlla(P, oggi, dice):
    """rilegge tutti i prodotti, un negozio per filo. Da' {sku: 'ok'|'esaurito'|'sparito'|'muto'}"""
    E = {}
    def filo(s):
        for k in [k for k in P if k[0] == s]:
            try:
                v = N.scheda(P[k]['u'], corta=True); E[k] = 'sparito' if v is None else 'ok' if v['ok'] else 'esaurito'
                if E[k] == 'ok':
                    P[k] = scrivi_prodotto(v, oggi, P[k])
                    if not foto_ok(P[k]['f'], s): P[k]['f'] = v['f']
            except N.Muto as e: E[k] = 'muto'; dice(f'  {k}: {e}')
            except Exception as e: E[k] = 'muto'; dice(f'  {k}: {e!r}'[:200])
    T = [threading.Thread(target=filo, args=(s,)) for s in sorted({k[0] for k in P})]; [t.start() for t in T]; [t.join() for t in T]
    for s in sorted({k[0] for k in P}):    # se meta' di un negozio sparisce in un giorno e' cambiato il sito, non il catalogo
        K = [k for k in P if k[0] == s]; via = [k for k in K if E[k] == 'sparito']; es = [k for k in K if E[k] == 'esaurito']
        if len(K) >= 4 and len(via) + len(es) > len(K) * .5:
            dice(f'ATTENZIONE {N.NOMI[s]}: {len(via)} spariti e {len(es)} esauriti su {len(K)}, non ci credo'); E.update({k: 'muto' for k in via + es})
        dice(f"{N.NOMI[s]}: {len(K)} prodotti, {len(es)} esauriti, {len(via)} spariti, {sum(E[k] == 'muto' for k in K)} non letti")
    return E

_cand, _viste = {}, {}
def candidati(k, nostre, per=4):
    """i candidati di un ruolo; in una stessa passata ogni scheda si legge una volta sola"""
    def una(f):
        def g(u):
            if (f, u) not in _viste: _viste[f, u] = f(u)
            return _viste[f, u]
        return g
    if k not in _cand: _cand[k] = C.candidati(k, nostre, per=per, scheda=una(N.scheda), taglie=una(N.taglie), log=lambda x: x[:4] != '  no' and print(x, flush=True))
    return _cand[k]

def rifornisci(L, k, nostre, oggi, dice):
    """cerca nuovi prodotti per un mobile, uno per negozio a turno, e li mette fra le riserve"""
    g = L['scelte'][k]; r = C.R[g['k']]; P = L['prodotti']; ho = {chiave(P[x]['s'], P[x]['n']) for x in g['p'] + g['ris'] if x in P}; scarti = set(g.get('no', [])) | set(g['p'] + g['ris']); q = {}
    for x in g['p'] + g['ris']: q[x[0]] = q.get(x[0], 0) + 1
    nuovi = [v for _, v in candidati(g['k'], nostre) if sku(v) not in scarti and (C.R[g['k']]['ritto'] or chiave(v['s'], nome(v)) not in ho)]
    while nuovi and len(g['ris']) < RISERVE + 1:
        nuovi.sort(key=lambda v: q.get(v['s'], 0)); v = nuovi.pop(0); s = sku(v)       # prima i negozi meno presenti; a parita' resta l'ordine del voto
        if s in g['ris'] or not r['ritto'] and chiave(v['s'], nome(v)) in ho or not foto_ok(v['f'], v['s']): continue
        if s not in P: P[s] = scrivi_prodotto(v, oggi, r=r)
        g['ris'].append(s); ho.add(chiave(v['s'], nome(v))); q[v['s']] = q.get(v['s'], 0) + 1; dice(f"  nuovo per {k}: {P[s]['n']} ({N.NOMI[v['s']]}, {v['p']:g} €)")

def giorni(a, b): return (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days
def quanti(g, x, p):
    """quanti pezzi di questo prodotto servono: scritto a mano, oppure con la regola del mobile"""
    if x in g.get('quanti', {}): return g['quanti'][x]
    r = C.R[g['k']]; q = g.get('q') or r['q']
    return math.ceil(int(q[1:]) / p['k']) if q and q[0] == 'n' and p.get('k') else C.q_per(r, p, q)
def nota(g, x, p, q):
    """che cosa cambia rispetto al disegno: la nota scritta a mano, oppure il confronto fra le misure"""
    if x in g.get('note', {}): return g['note'][x]
    r = C.R[g['k']]; L = C.lati(p, r)[0] if p.get('d') else None; N_ = (g.get('nostre') or [None])[0]; k = g.get('q') or r['q'] or ''
    if k[:1] == 'l' and L: return f'{q} in fila fanno {num(L * q)} cm.' if q > 1 else f'Da noi lo spazio è di {num(N_)} cm.' if N_ and L < N_ * .8 else ''
    if not L or not N_ or k[:1] == 't' or abs(L - N_) < max(8, N_ * .1): return ''
    return f"{num(abs(L - N_))} cm in {'più' if L > N_ else 'meno'} del nostro disegno, in larghezza."
def componi(L, A):
    """mobili.json dal listino: A e' quello di prima, con la geometria gia' dentro"""
    P = L['prodotti']; usati = {}
    for m in A['mobili']:
        g = L['scelte'][m['r'] + '-' + m['i']]; m['p'] = []
        for x in g['p']:
            usati[x] = {k: v for k, v in P[x].items() if k in ('s', 'n', 'c', 'p', 'o', 'm', 'a', 'u', 'f', 'sp', 'x', 'z', 'v') and v not in (None, '') and (k, v) != ('v', L['visto'])}; q = quanti(g, x, P[x]); n = nota(g, x, P[x], q); m['p'].append([x, q] + ([n] if n else []))
    A['visto'] = L['visto']; A['prodotti'] = {k: usati[k] for k in P if k in usati}; A['novita'] = [n for n in L.get('novita', []) if n['ora']]
    return {k: A[k] for k in ('visto', 'novita', 'prodotti', 'mobili', 'punti')}
def scrivi(f, d, **k):
    with open(f + '~', 'w', encoding='utf8') as h: json.dump(d, h, ensure_ascii=False, **k)
    os.replace(f + '~', f)

def tetto(k, p):
    """il prezzo oltre il quale non e' piu' a basso costo: quello del suo tipo di mobile, oppure un terzo in piu' di quando e' entrato"""
    return max(C.R[k]['pz'][1] * p.get('k', 1), p.get('b', p['p']) * 1.33)
def giro(L, A, oggi, dice=print, controllo=controlla, cerca=rifornisci):
    P = L['prodotti']; [p.setdefault('b', p['p']) for p in P.values()]; E = controllo(P, oggi, dice); nov = []; t0 = time.time(); fatte = 0
    nomi = {m['r'] + '-' + m['i']: (m['r'], m['n']) for m in A['mobili']}
    for k, e in E.items():
        if e == 'esaurito': P[k]['z'] = P[k].get('z') or oggi
    def perche(k, x):
        """perche' un prodotto non si propone: None se va bene"""
        p = P.get(x) or {}; e = E.get(x, 'ok')
        if not p or e == 'sparito': return 'finito'
        if p.get('z'): return 'esaurito'
        if giorni(p.get('v', oggi), oggi) > CIECO: return 'cieco'
        if p['p'] > tetto(L['scelte'][k]['k'], p): return 'caro'
    def vivi(k):                                          # chi non e' sparito e non e' esaurito da troppo tempo
        g = L['scelte'][k]; return [x for x in g['p'] + g['ris'] if perche(k, x) != 'finito' and not (P[x].get('z') and giorni(P[x]['z'], oggi) > ATTESA)]
    buoni = lambda k: sum(perche(k, x) is None for x in vivi(k))
    for k in sorted(L['scelte'], key=buoni):              # si cerca prima per chi ha meno scelte
        g = L['scelte'][k]; n = buoni(k); tutti = vivi(k); prima = list(g['p'])
        g['p'], g['ris'] = [x for x in prima if x in tutti], [x for x in tutti if x not in prima]
        if n < SCELTE + RISERVE and fatte < CERCA and time.time() - t0 < MINUTI * 60 and (n < SCELTE and giorni(g.get('cercato', '2000-01-01'), oggi) > 1 or giorni(g.get('cercato', '2000-01-01'), oggi) >= PAUSA):
            fatte += 1; dice(f'cerco per {k}: {n} disponibili'); g['cercato'] = oggi
            try: cerca(L, k, g.get('nostre'), oggi, dice)
            except Exception as e: dice(f'  ricerca per {k}: {e!r}'[:200])
        ordine = [x for x in g.get('ordine', []) if x in g['p'] + g['ris']]; ordine += [x for x in g['p'] + g['ris'] if x not in ordine]; g['ordine'] = ordine
        # i primi cinque dell'ordine che si possono comprare; se non bastano, in fondo restano anche gli altri, segnati
        si = [x for x in ordine if perche(k, x) is None]; no = [x for x in ordine if x not in si]
        g['p'] = (si + no)[:SCELTE]; g['ris'] = [x for x in ordine if x not in g['p']]
        via, ora = [x for x in prima if x not in g['p']], [x for x in g['p'] if x not in prima]
        for a in via:
            b = ora.pop(0) if ora else None; pa = P.get(a) or {}; t = perche(k, a) or 'tornato'
            nov.append(dict(d=oggi, r=nomi[k][0], i=k.split('-', 1)[1], m=nomi[k][1], via=pa.get('n', ''), ora=P[b]['n'] if b else None, t=t)); dice(f"{k}: via {pa.get('n')} ({t}), entra {nov[-1]['ora']}")
    L['novita'] = (nov + [n for n in L.get('novita', []) if giorni(n['d'], oggi) <= 30])[:60]
    usati = {x for g in L['scelte'].values() for x in g['p'] + g['ris']}; L['prodotti'] = {k: v for k, v in P.items() if k in usati}; L['visto'] = oggi
    return E

if __name__ == '__main__':
    t = time.time(); L, A = json.load(open(LIS, encoding='utf8')), json.load(open(APP, encoding='utf8')); oggi = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).date().isoformat(); righe = []
    def dice(x): righe.append(x); print(x, flush=True)
    E = giro(L, A, oggi, dice); muti = sum(e == 'muto' for e in E.values()); dice(f'{len(E)} prodotti riletti in {time.time() - t:.0f} s, {muti} non letti')
    if muti > len(E) * .6: sys.exit('quasi nessun negozio risponde: non cambio nulla')
    if '--prova' not in sys.argv: scrivi(LIS, L, indent=1); scrivi(APP, componi(L, A), separators=(',', ':'))
    if os.environ.get('GITHUB_STEP_SUMMARY'): open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write('\n'.join('- ' + x for x in righe) + '\n')

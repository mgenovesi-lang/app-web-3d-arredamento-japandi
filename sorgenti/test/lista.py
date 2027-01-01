"""L'aggiornamento della lista, senza rete: prodotti spariti, esauriti, tornati, rincarati, negozi muti, riserve finite. python lista.py
--dopo: solo i controlli che la lista vera deve passare prima di essere salvata (con gli esauriti di oggi le scelte possono essere meno di cinque)"""
import copy, datetime, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'mobili')); import aggiorna as A, cerca as C, negozi as N, casa
L0, M0 = json.load(open(A.LIS, encoding='utf8')), json.load(open(A.APP, encoding='utf8')); bad = 0; zitto = lambda x: None
def ok(n, v, i=''):
    global bad; bad += not v; print(('ok   ' if v else 'FAIL ') + n, i)
def giorno(n): return (datetime.date.fromisoformat(L0['visto']) + datetime.timedelta(n)).isoformat()
def prova(stati, n=1, L=None, cerca=lambda *a: None, prezzi={}):
    """un giro con gli stati dati: {sku: stato}; gli altri stanno bene"""
    L = L or copy.deepcopy(L0); M = copy.deepcopy(M0); E = {}
    def controllo(P, oggi, dice):
        for k in P:
            E[k] = stati.get(k, 'ok')
            if E[k] == 'ok': P[k].pop('z', None); P[k]['v'] = oggi; P[k]['p'] = prezzi.get(k, P[k]['p'])
        return E
    A.giro(L, M, giorno(n), zitto, controllo, cerca); return L, A.componi(L, M)
sano = lambda L, M: all(x in L['prodotti'] for g in L['scelte'].values() for x in g['p'] + g['ris']) and all(x[0] in M['prodotti'] and x[1] > 0 for m in M['mobili'] for x in m['p']) and all(len(set(g['p'] + g['ris'])) == len(g['p'] + g['ris']) for g in L['scelte'].values())

DOPO = '--dopo' in sys.argv; c5 = sum(len(g['p']) == 5 for g in L0['scelte'].values()); ok('cinque scelte per ogni mobile', c5 >= 85 and all(g['p'] for g in L0['scelte'].values()) if DOPO else c5 == len(L0['scelte']), c5); ok('tutto al suo posto', sano(L0, M0)); ok('lista e casa coincidono', {m['r'] + '-' + m['i'] for m in casa.ALL} == set(L0['scelte']) == {m['r'] + '-' + m['i'] for m in M0['mobili']})
ok('ogni mobile sa che cosa cercare', all(g['k'] in C.R for g in L0['scelte'].values())); DOPO or ok('tutti dentro al prezzo del loro tipo', all(L0['prodotti'][x]['p'] <= A.tetto(g['k'], L0['prodotti'][x]) for g in L0['scelte'].values() for x in g['p']))
ok('mobili.json si ricompone uguale', json.dumps(A.componi(copy.deepcopy(L0), copy.deepcopy(M0))) == json.dumps(M0))
ok('pallini e scatole ci sono', len(M0['punti']) == 30 and all(m['b'] for m in M0['mobili']))
if DOPO: print('FAILED %d' % bad if bad else 'ALL OK'); sys.exit(bool(bad))
# si parte da un giorno tranquillo: nessun esaurito, nessuna novita'
for p in L0['prodotti'].values(): p.pop('z', None); p['v'] = L0['visto']
L0['novita'] = []; L0, M0 = prova({}, 0); L0['novita'] = []; M0['novita'] = []
L, M = prova({}); ok('se va tutto bene non cambia nulla', [g['p'] for g in L['scelte'].values()] == [g['p'] for g in L0['scelte'].values()] and not L['novita'] and L['visto'] == giorno(1) and sano(L, M))

K = 'salotto-divano'; g0 = L0['scelte'][K]; a, r = g0['p'][0], g0['ris'][0]
L, M = prova({a: 'sparito'}); g = L['scelte'][K]; n = L['novita'][0]; ok('chi sparisce esce ed entra la prima riserva', a not in g['p'] + g['ris'] and g['p'] == g0['p'][1:] + [r] and len(g['p']) == 5 and a not in L['prodotti'] and sano(L, M), n['via'] + ' → ' + n['ora']); ok('e si racconta', n['t'] == 'finito' and M['novita'][0]['ora'] == L['prodotti'][r]['n'] and n['r'] == 'salotto')
L, M = prova({a: 'esaurito'}); g = L['scelte'][K]; ok('chi e\' esaurito lascia il posto ma resta di riserva', a in g['ris'] and r in g['p'] and L['prodotti'][a]['z'] == giorno(1) and sano(L, M))
L, M = prova({}, 5, L); g = L['scelte'][K]; ok('quando torna riprende il suo posto', g['p'] == g0['p'] and 'z' not in L['prodotti'][a] and L['novita'][0]['t'] == 'tornato', L['novita'][0]['ora'])
L, M = prova({a: 'esaurito'}); L, M = prova({a: 'esaurito'}, 20, L); ok('la data dell\'esaurito non si sposta', L['prodotti'][a]['z'] == giorno(1)); L, M = prova({a: 'esaurito'}, 47, L); ok('dopo 45 giorni esce davvero', a not in L['prodotti'] and sano(L, M))
L, M = prova({a: 'muto'}); ok('se il negozio non risponde resta com\'e\'', L['scelte'][K]['p'] == g0['p'] and L['prodotti'][a]['v'] == L0['prodotti'][a]['v']); L, M = prova({a: 'muto'}, 30, L); ok('ma non per sempre', a not in L['scelte'][K]['p'] and L['novita'][0]['t'] == 'cieco')
L, M = prova({}, prezzi={a: 1400}); ok('se diventa caro lascia il posto', a not in L['scelte'][K]['p'] and any(n['t'] == 'caro' for n in L['novita'])); L, M = prova({}, 3, L, prezzi={a: 320}); ok('e torna se scende', a in L['scelte'][K]['p'] and next(p for p in M['prodotti'] if p == a) and M['prodotti'][a]['p'] == 320)

via = {x: 'sparito' for x in g0['p'][:4] + g0['ris']}; L, M = prova(via); ok('senza ricambi restano meno scelte, senza errori', len(L['scelte'][K]['p']) == 1 and sano(L, M) and len([m for m in M['mobili'] if m['i'] == 'divano'][0]['p']) == 1)
L, M = prova({x: 'esaurito' for x in g0['p'] + g0['ris']}); m = next(m for m in M['mobili'] if m['i'] == 'divano'); ok('tutti esauriti: si vedono ancora, segnati', len(m['p']) == 5 and all(M['prodotti'][x[0]]['z'] for x in m['p']))
cercati = []
def finta(L, k, nostre, oggi, dice):
    cercati.append(k); v = dict(s='d', u='https://www.deghi.it/prova-' + k, ok=True, n='Mobile da prova 200x90x80 cm in rovere - Zeta', p=100.0, o=None, d=[200.0, 90.0, 80.0], a='rovere', c='ZZ' + k, f='https://x/y.jpg', kg=None); s = A.sku(v); L['prodotti'][s] = A.scrivi_prodotto(v, oggi, r=C.R[L['scelte'][k]['k']]); L['scelte'][k]['ris'].append(s)
L, M = prova(via, cerca=finta); ok('quando mancano si cercano di nuovi, prima chi ne ha meno', cercati[0] == K and 1 <= len(cercati) <= A.CERCA, len(cercati)); m = next(m for m in M['mobili'] if m['i'] == 'divano'); ok('e quello nuovo compare', any(M['prodotti'][x[0]]['n'] == 'Mobile da prova Zeta' for x in m['p']) and sano(L, M), str(m['p'][-1]))
cercati.clear(); prova({}, 2, L, cerca=finta); ok('lo stesso mobile non si cerca tutti i giorni', K not in cercati and len(cercati) <= A.CERCA)
def rotta(*a): raise RuntimeError('rete')
L, M = prova(via, cerca=rotta); ok('se la ricerca si rompe il giro finisce lo stesso', sano(L, M))

# mezzo negozio sparito in un giorno: e' cambiato il sito, non il catalogo
vero, N.scheda = N.scheda, lambda u, corta=False: None if 'deghi.it' in u else dict(s='x', ok=True, p=99.0, o=None, n='x', u=u, d=[1, 1, 1], a='', c='c', f='', kg=None); foto, A.foto_ok = A.foto_ok, lambda *a: True
P = {k: dict(v) for k, v in list(L0['prodotti'].items())}; E = A.controlla(P, giorno(1), zitto); N.scheda, A.foto_ok = vero, foto; ok('un negozio che cambia sito non svuota la lista', all(e == 'muto' for k, e in E.items() if k[0] == 'd') and E[next(k for k in P if k[0] == 'i')] == 'ok')
P = L0['prodotti']; ok('nomi puliti', all(6 <= len(p['n']) <= 75 and not __import__('re').search(r'\d ?[xX×] ?\d| (?:da|di|con|in|cm)$|  ', p['n']) for p in P.values()), [p['n'] for p in P.values() if len(p['n']) > 75][:3]); ok('link sicuri', all(p['u'].startswith('https://') and p['f'].startswith('https://') for p in P.values()))
ok('misure dal titolo', N.nel_nome('Specchio tondo 100 cm')[0] == 100 and N.misure('Scrivania 120x60x75h cm') == [120, 60, 75])
print('FAILED %d' % bad if bad else 'ALL OK'); sys.exit(bool(bad))

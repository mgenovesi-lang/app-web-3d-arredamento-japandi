"""I negozi: come si legge una scheda e come si sfoglia il catalogo di ciascuno. Solo libreria standard.

scheda(url) -> dict con s, u, n (titolo del negozio), c (codice), p (prezzo), o (prezzo pieno), d ([largo, profondo, alto] o diametro),
               a (materiale e colore), f (foto), kg, ok (si puo' comprare adesso); None se la pagina non c'e' piu'.
indice(s)   -> elenco (url, testo) di tutto quello che il negozio vende; il testo serve solo a cercare.
Si rispettano i robots.txt dei negozi e si fa una richiesta alla volta per negozio, con una pausa in mezzo."""
import gzip, html, json, re, threading, time, urllib.error, urllib.parse, urllib.request

NOMI = dict(d='Deghi', m='Mondo Convenienza', i='IKEA', j='JYSK', k='SKLUM', b='Beliani', t='benuta', l='Lampade.it', g='SONGMICS', o='Miliboo')
SITI = {'www.deghi.it': 'd', 'www.mondoconv.it': 'm', 'www.ikea.com': 'i', 'jysk.it': 'j', 'www.sklum.com': 'k', 'www.beliani.it': 'b', 'www.benuta.it': 't', 'www.lampade.it': 'l', 'www.songmics.it': 'g', 'www.miliboo.it': 'o'}
UA, PAUSA = 'Mozilla/5.0 (compatible; ListinoCasa/1.0)', .6
_sem, _ult, _memo, _L = {}, {}, {}, threading.Lock()

class Muto(Exception):
    """il negozio non risponde o rifiuta: non si sa nulla del prodotto"""

def prendi(url, dati=None, prove=3):
    """(stato, indirizzo finale, testo); stato 404 o 410 se la pagina non c'e' piu'. Solleva Muto se il negozio non risponde"""
    host = url.split('/')[2]
    with _L: sem = _sem.setdefault(host, threading.Lock())
    for k in range(prove):
        with sem:
            time.sleep(max(0, _ult.get(host, 0) + PAUSA - time.time())); q = dict([('User-Agent', UA), ('Accept-Language', 'it-IT,it;q=0.9'), ('Accept', 'text/html,application/xml,application/json,*/*'), ('Accept-Encoding', 'gzip')] + ([('Content-Type', 'application/json')] if dati else []))
            try:
                r = urllib.request.urlopen(urllib.request.Request(url, headers=q, data=json.dumps(dati).encode() if dati else None), timeout=40); b = r.read()
                return r.status, r.url, (gzip.decompress(b) if b[:2] == b'\x1f\x8b' else b).decode('utf8', 'replace')
            except urllib.error.HTTPError as e:
                if e.code in (404, 410): return e.code, url, ''
                err = f'{e.code}'
            except Exception as e: err = str(e)[:80]
            finally: _ult[host] = time.time()
        if k < prove - 1: time.sleep(3 * (k + 1))
    raise Muto(f'{host}: {err}')

# ---------- piccoli attrezzi
num = lambda x: float(re.sub(r'[^\d.]', '', str(x).replace('.', '').replace(',', '.') if ',' in str(x) else str(x)) or 0)
pulito = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
def righe(b):
    """il testo della pagina, un pezzo per riga"""
    t = re.sub(r'<(script|style|noscript)[^>]*>.*?</\1>', '', b, flags=re.S); return [x.strip() for x in html.unescape(re.sub(r'<[^>]+>', '\n', t)).replace('\xa0', ' ').split('\n') if x.strip()]
def ld(b, *tipi):
    """i dati strutturati (schema.org) della pagina"""
    for x in re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>', b, re.S):
        try: d = json.loads(x, strict=False)
        except ValueError: continue
        for e in (d if isinstance(d, list) else d.get('@graph', [d])):
            if isinstance(e, dict) and e.get('@type') in tipi: return e
    return None
def dopo(R, *nomi, lung=60):
    """il valore scritto nella riga dopo un'etichetta"""
    for n in nomi:
        for x, y in zip(R, R[1:]):
            if re.fullmatch(n + r'\s*:?', x, re.I) and len(y) <= lung: return y
    return ''
def cm(t):
    """la prima misura di un testo, in cm"""
    m = re.search(r'(\d+(?:[.,]\d+)?)\s*(cm|mm|m\b)?', t or ''); return None if not m else round(float(m[1].replace(',', '.')) * {'mm': .1, 'm': 100}.get(m[2], 1), 1)
def misure(t):
    """misure scritte in un testo: '120 x 60 x 75', 'Ø80', 'L56 x P113 x H82'"""
    t = (t or '').replace('×', 'x'); N = r'(\d+(?:[.,]\d+)?)'; f = lambda x: float(x.replace(',', '.')); alto = re.search(r'(?:\bH|altezza|alt\.)\s*' + N, t, re.I)
    m = re.search(rf'(?:\bL|\bB|larg\w*\.?)?\s*{N}\s*(?:cm)?\s*x\s*[PLDH]?\s*{N}\s*(?:cm)?(?:\s*x\s*[HAP]?\s*{N})?', t, re.I); o = re.search(r'(?:[ØøO]|diam\w*\.?)\s*' + N, t)
    if m: return [f(m[1]), f(m[2]), f(m[3]) if m[3] else f(alto[1]) if alto else None]
    if o: return [f(o[1]), None, f(alto[1]) if alto else None]
    return [None, None, f(alto[1]) if alto else None]
loc = lambda b: [html.unescape(x).strip() for x in re.findall(r'<loc>\s*(?:<!\[CDATA\[)?([^<\]]+)', b)]
parole = lambda u: re.sub(r'[-_/]+', ' ', urllib.request.unquote(u.split('//', 1)[1].split('/', 1)[1])).lower()
def unisci(*p): return ', '.join(dict.fromkeys(x.strip(' .,').lower() for y in p for x in (y if isinstance(y, list) else [y]) if isinstance(x, str) and x.strip() and len(x) < 70))
def voce(s, u, ok, n, p, o=None, d=None, a='', c='', f='', kg=None):
    p = round(num(p), 2); o = round(num(o), 2) if o else 0; return dict(s=s, u=u, ok=bool(ok and p and f), n=pulito(n), p=p, o=o if o > p + .5 else None, d=d or [None] * 3, a=a, c=str(c), f=f, kg=kg)

# ---------- Deghi: la pagina e' fatta con Nuxt, lo stato e' una funzione con parametri e argomenti; qui si legge senza eseguirla
def js(s, i, env):
    while s[i] in ' \n\t\r': i += 1
    if s[i] == '{':
        o = {}; i += 1
        while True:
            while s[i] in ' \n\t\r,': i += 1
            if s[i] == '}': return o, i + 1
            if s[i] == '"': k, i = js(s, i, env)
            else: m = _id.match(s, i); k = m.group(); i = m.end()
            while s[i] != ':': i += 1
            o[k], i = js(s, i + 1, env)
    if s[i] == '[':
        a = []; i += 1
        while True:
            while s[i] in ' \n\t\r,': i += 1
            if s[i] == ']': return a, i + 1
            v, i = js(s, i, env); a.append(v)
    if s[i] == '"': return json.JSONDecoder(strict=False).raw_decode(s, i)
    m = _nu.match(s, i)
    if m: return float(m.group()), m.end()
    m = _va.match(s, i); k = m.group(); return {'true': True, 'false': False}.get(k, env.get(k)), m.end()
_id, _nu, _va = re.compile(r'[\w$]+'), re.compile(r'-?\.?\d[\d.eE+-]*'), re.compile(r'Array\(\d+\)|void 0|[\w$]+')
def nuxt(b):
    i = b.index('window.__NUXT__=(function('); j = b.index(')', i + 26); P = b[i + 26:j].split(','); c = b[j + 1:b.index('</script>', j)]
    for m in re.finditer(r'\}\((?=[^)])', c):
        f, A = m.end(), []
        try:
            while True:
                while c[f] in ' ,\n': f += 1
                if c[f] == ')': break
                v, f = js(c, f, {}); A.append(v)
        except (IndexError, AttributeError, ValueError, RecursionError): continue
        if len(A) == len(P): return js(c, c.index('data:[') + 5, dict(zip(P, A)))[0]
def deghi_sped(kg):
    """spedizione a casa, dalla tabella dei pesi di Deghi"""
    if 'sped' not in _memo: _memo['sped'] = json.loads(prendi('https://www.deghi.it/graphql', {'query': '{getPesoPrezzi{peso_min peso_max prezzo}}'})[2])['data']['getPesoPrezzi']
    return next((x['prezzo'] for x in _memo['sped'] if x['peso_min'] <= kg <= x['peso_max']), None)
def nel_nome(n):
    """le misure scritte nel titolo, quando la scheda non le dice: 'tondo 80 cm', '120x46 cm'"""
    d = misure(n); m = re.search(r'\b(\d{2,3}) ?cm\b', n); return d if any(d) else [float(m[1]) if m else None, None, None]
def s_deghi(u, corta):
    st, uu, b = prendi(u)
    if st != 200 or 'window.__NUXT__' not in b: return None
    d = (nuxt(b) or [{}])[0]; p = d.get('product') if d else None
    if not p or not p.get('price'): return None
    q = sum(x.get('arqQuantita') or 0 for x in p.get('quantity') or []); J = d.get('jsonld') or {}; ok = q > 0 and 'InStock' in str(J.get('offers')); f = next((m['content'] for m in d['head']['meta'] if m and m.get('property') == 'og:image'), '') or ''
    kg = num(p.get('product_weight') or 0); dim, a = None, ''
    if ok and not corta:
        r = json.loads(prendi('https://www.deghi.it/graphql', {'query': 'query($p:Int,$c:Int){getProductAttributes(product_id:$p,category_id:$c){attribute{yea_MagNome} values{value_label}}}', 'variables': {'p': int(p['product_id']), 'c': int(p['category']['category_id'])}})[2])
        A = {}; [A.setdefault(x['attribute']['yea_MagNome'].strip().lower(), x['values']['value_label']) for x in (r.get('data') or {}).get('getProductAttributes') or [] if x.get('attribute') and x.get('values') and x['values'].get('value_label')]
        g = lambda *k: next((A[x] for x in k if A.get(x)), ''); dim = misure(g('dimensioni', 'dimensione', 'dimensioni piano', 'misure')); D = cm(g('diametro', 'diametro piano'))
        dim = [D or cm(g('larghezza', 'lunghezza')) or dim[0], None if D else cm(g('profondità', 'larghezza' if g('lunghezza') else 'profondità')) or dim[1], cm(g('altezza', 'altezza massima', 'altezza totale')) or dim[2]]
        if not any(dim): dim = nel_nome(p.get('product_nameWeb') or p['product_name'])
        a = unisci(*[v for k, v in A.items() if re.match(r'(materiale|finitura)', k)][:2], *[v for k, v in A.items() if k.startswith('colore')][:2])
    return voce('d', uu, ok, p.get('product_nameWeb') or p['product_name'], p['price']['final_price'], p['price'].get('old_price'), dim, a, p.get('product_sku'), f, kg)

# ---------- Mondo Convenienza: si chiede al catalogo, per codice o per categoria
MC = 'sku name url mc_inline_description mc_dimension_width mc_dimension_depth mc_dimension_height mc_color_information{description} price_range{minimum_price{final_price{value} regular_price{value}}} image{path}'
MC_CAT = 'soggiorni letti armadi divani divani/poltrone-1 divani/poltroncine-e-panche tavoli-e-sedie camerette/librerie camerette/scrivanie camerette/letti camerette/mobili camerette/sedie-girevoli bagni accessori cucine/composizioni-fisse cucine/moderne'.split()
def mc_voce(x):
    pr = x['price_range']['minimum_price']; d = [x.get('mc_dimension_' + k) or None for k in ('width', 'depth', 'height')]
    return voce('m', 'https://www.mondoconv.it' + x['url'], True, f"{x.get('mc_inline_description') or ''} {x['name']}", pr['final_price']['value'], pr['regular_price']['value'], d, unisci((x.get('mc_color_information') or {}).get('description')), x['sku'], 'https://media.mondoconv.it/media/catalog/product/cache/6bed51cf675418cc5e9239fbc8949906' + x['image']['path'] if (x.get('image') or {}).get('path') else '')
def mc(filtro, pag=1): return json.loads(prendi('https://www.mondoconv.it/graphql', {'query': '{products(filter:{%s},pageSize:100,currentPage:%d){total_count items{%s}}}' % (filtro, pag, MC)})[2])['data']['products']
def s_mc(u, corta):
    sku = u.rsplit('-', 1)[-1].split('.')[0].upper(); I = [x for x in mc('sku:{eq:"%s"}' % sku)['items'] if x and x['sku'].upper() == sku]
    if not I: return None
    st, _, b = prendi(u); v = mc_voce(I[0]); v['u'] = u; v['ok'] = v['ok'] and st == 200 and 'OutOfStock' not in str((ld(b, 'Product') or {}).get('offers')); return v

# ---------- gli altri, dalla scheda
def s_ikea(u, corta):
    st, uu, b = prendi(u); p = ld(b, 'Product') if st == 200 else None
    if not p: return None
    o = p.get('offers') or {}; o = o[0] if isinstance(o, list) else o; im = p.get('image') or ['']; im = im[0] if isinstance(im, list) else im; n = p['name']; t = misure(n); R = righe(b) if not corta else []
    D = cm(dopo(R, 'Diametro')); ps = o.get('priceSpecification') or []; ps = ps if isinstance(ps, list) else [ps]; pr = lambda barrato: next((x['price'] for x in ps if ('Strike' in str(x.get('priceType'))) == barrato), 0); d = [D or cm(p.get('width') or dopo(R, 'Larghezza')) or t[0], None if D else cm(p.get('depth') or dopo(R, 'Profondità', 'Lunghezza')) or t[1], cm(p.get('height') or dopo(R, 'Altezza')) or t[2]]
    solo = re.search(r'[\s,](\d+) cm$', n.strip())                     # una misura sola nel nome: e' la lunghezza
    if solo and not D and max([x or 0 for x in d[:2]]) < float(solo[1]) * .8: d = [float(solo[1]), d[0] or d[1], d[2]]
    if re.search(r'\btend[ae]\b', n, re.I) and 'x' in n: d = [t[0], None, t[1]]                # larghezza e altezza del telo
    if t[2] and d[1] and abs(t[1] - d[1]) > max(8, t[1] * .25): d = t                         # le cucine: nella scheda la profondita' e' quella con le ante aperte
    return voce('i', uu, 'InStock' in str(o.get('availability')) or 'LimitedAvailability' in str(o.get('availability')), n, o.get('price') or o.get('lowPrice') or pr(False), pr(True), d, unisci(p.get('color')), p.get('mpn') or p.get('sku') or '', (im.get('contentUrl') if isinstance(im, dict) else im).split('?')[0])
def ikea_cerca(q):
    """la ricerca del sito: (indirizzo, nome, prezzo, [misure], colore) dei prodotti che si possono ordinare"""
    if 'i?' + q not in _memo:
        L = []
        for x in json.loads(prendi('https://sik.search.blue.cdtapps.com/it/it/search-result-page?size=72&types=PRODUCT&q=' + urllib.parse.quote(q))[2])['searchResultPage']['products']['main']['items']:
            p = x.get('product') or {}
            for v in [p] + ((p.get('gprDescription') or {}).get('variants') or []):
                pr = (v.get('salesPrice') or {}).get('numeral'); t = v.get('typeName') or p.get('typeName') or ''
                if v.get('pipUrl') and pr and v.get('onlineSellable', True): L.append((v['pipUrl'], f"{v.get('name') or p.get('name')} {t} {v.get('itemMeasureReferenceText') or ''}", float(pr), [x for x in misure(v.get('itemMeasureReferenceText') or '') if x] or [float(x) for x in re.findall(r'^(\d+) cm', v.get('itemMeasureReferenceText') or '')], re.sub(r'.*?/p/|-s?\d+/?$', '', v['pipUrl']).replace('-', ' ')))
        _memo['i?' + q] = L
    return _memo['i?' + q]
def s_jysk(u, corta):
    st, uu, b = prendi(u); p = ld(b, 'Product', 'ProductGroup') if st == 200 else None
    if not p or not p.get('offers'): return None
    R = righe(b); o = p['offers']; o = o[0] if isinstance(o, list) else o; m = re.search(r'data-testid="atp-option-online-sales".*?headlessui-description[^>]*>([^<]*)<', b, re.S); t = dopo(R, 'Dimensioni da montato', 'Dimensioni', lung=90); D = re.search(r'Diametro (\d+)', t); g = lambda k: cm((re.search(k + r' (\d+(?:[.,]\d+)?)', t) or [None, ''])[1]); n = misure(p['name'])
    d = [cm(D[1]) if D else g('Larghezza') or n[0], None if D else g('Profondità') or g('Lunghezza') or n[1], g('Altezza') or n[2]]
    return voce('j', uu, bool(m) and not re.search(r'non disponi|esaurit', re.sub(r'<[^>]+>', ' ', b[m.start():m.end()]), re.I), p['name'], o['price'], None, d, unisci(dopo(R, 'Materiale', lung=40), dopo(R, 'Colore')), p.get('sku', ''), p['image'][0] if isinstance(p.get('image'), list) else p.get('image', ''))
def s_sklum(u, corta):
    """un articolo ha piu' colori: vale quello della foto, cioe' quello scritto nella scheda"""
    st, uu, b = prendi(u); p = ld(b, 'Product', 'ProductGroup') if st == 200 else None
    if not p: return None
    O = p.get('offers') or [{}]; O = O if isinstance(O, list) else [O]; A = {x['name']: x['value'] for x in p.get('additionalProperty') or [] if isinstance(x, dict) and x.get('value')}; R = righe(b); col = dopo(R, 'Colore') or A.get('Colore') or ''
    o = next((x for x in O if col and str(x.get('color')).lower() == col.lower()), O[0]); D = cm(dopo(R, 'Diametro')); im = p.get('image') or ''; ps = o.get('priceSpecification') or {}
    d = [D or cm(dopo(R, 'Larghezza', 'Lunghezza')), None if D else cm(dopo(R, 'Profondità', 'Larghezza' if dopo(R, 'Lunghezza') else 'Profondità')), cm(dopo(R, 'Altezza', 'Altezza totale', 'Altezza massima'))]
    return voce('k', uu, 'InStock' in str(o.get('availability')), p['name'], o.get('price') or 0, ps.get('price') if isinstance(ps, dict) else None, d, unisci(A.get('Materiale') or dopo(R, 'Materiale'), col), str(p.get('sku', '')).split('-')[0], im[0] if isinstance(im, list) else im)
def s_beliani(u, corta):
    st, uu, b = prendi(u)
    if st != 200: return None
    m = re.search(r"event: 'eec\.detail'.*?name: '(.*?)',.*?price: '([\d.]+)'", b, re.S)
    if not m: return None
    R = righe(b); im = re.search(r'property="og:image" content="([^"]+)', b); t = ' '.join(R); D = cm(dopo(R, 'Diametro')); c = dopo(R, 'Articolo'); i = re.search(r'-(\d{5,})\.html', uu)
    pic = re.search(r'picid_(\d+)_', im[1]) if im else None; foto = next(iter(re.findall(r'https://pictureserver\.net/pic_storage/[\w/]+picid_' + pic[1] + r'_x_1000_type_whitesh_image\.webp\?ver=\d+', b)), im[1]) if pic else ''
    ok = bool(i and re.search(r'stock-' + i[1] + r'\s+available', b)) or not re.search(r'Non disponibile\. In magazzino dal: \d|Esaurito', t)
    d = [D or cm(dopo(R, 'Lunghezza') or dopo(R, 'Larghezza')), None if D else cm(dopo(R, 'Profondità') or (dopo(R, 'Larghezza') if dopo(R, 'Lunghezza') else '')), cm(dopo(R, 'Altezza', 'Altezza totale'))]
    return voce('b', uu, ok, html.unescape(m[1]).replace("\\'", "'"), m[2], None, d, unisci(dopo(R, 'Materiale primario', 'Materiale'), dopo(R, 'Colore')), c.split('-')[-1], foto)
def taglie(u):
    """un tappeto ha tante misure: una voce per ciascuna, con #larghezzaxlunghezza in fondo all'indirizzo"""
    st, uu, b = prendi(u.split('#')[0]); p = ld(b, 'ProductGroup', 'Product') if st == 200 else None; V = []
    for v in (p or {}).get('hasVariant') or []:
        t = re.sub(r'\s|cm', '', v.get('size') or '').lower(); o = v['offers'][0] if isinstance(v['offers'], list) else v['offers']; d = misure(v.get('size')); tondo = re.search(r'[Øø]|rotond|tond[oi]\b', v.get('size', '') + p['name'] + uu, re.I)
        V.append(voce('t', uu.split('#')[0] + '#' + t, 'InStock' in str(o.get('availability')), p['name'], o['price'], None, [d[0], None if tondo else d[1], None], unisci(v.get('material')), v['sku'], v.get('image') or p['image'][0]))
    return V
def s_benuta(u, corta): return next((v for v in taglie(u) if v['u'].split('#')[1] == u.split('#')[1]), None)
def s_lampade(u, corta):
    st, uu, b = prendi(u); p = ld(b, 'Product') if st == 200 else None
    if not p: return None
    o = p.get('offers') or {}; o = o[0] if isinstance(o, list) else o; R = righe(b); g = lambda k: cm(next((x for x in R if re.match(k + r'\s*:?\s*\d', x, re.I)), '')); D = g('Diametro'); im = p.get('image') or ''; im = im[0] if isinstance(im, list) else im
    return voce('l', uu, 'InStock' in str(o.get('availability')), p['name'], o.get('price') or 0, None, [D or g('Larghezza') or g('Lunghezza'), None if D else g('Profondità'), g('Altezza') or g('Altezza totale')], unisci(re.sub(r'\s*/\s*', ', ', p.get('material') or ''), p.get('color')), p.get('sku', ''), re.sub(r'w_1600;h_1600', 'w_700;h_700', im))
def s_songmics(u, corta):
    st, uu, b = prendi(u.split('?')[0] + '.js')
    if st != 200: return None
    j = json.loads(b); v = next((x for x in j['variants'] if x['available']), j['variants'][0]); im = (v.get('featured_image') or {}).get('src') or j.get('featured_image') or ''
    return voce('g', u, j['available'], j['title'], v['price'] / 100, (v.get('compare_at_price') or 0) / 100, misure(re.sub(r'(?i)portata.*', '', pulito(j['title'] + ' ' + (j['description'] or '')))), unisci(v.get('title') if v.get('title') != 'Default Title' else ''), v.get('sku', ''), ('https:' + im if im.startswith('//') else im).split('?')[0] + '?width=700' if im else '')
def s_miliboo(u, corta):
    st, uu, b = prendi(u); g = lambda k: html.unescape((re.search(rf'itemprop="{k}"[^>]*?(?:content|href)="([^"]*)"', b) or ['', ''])[1])
    if st != 200 or not g('name'): return None
    R = righe(b); d = misure(dopo(R, 'Dimensioni totali', 'Dimensioni', lung=80)); return voce('o', uu, 'InStock' in g('availability'), g('name'), g('price') or g('lowPrice'), None, d, unisci(dopo(R, 'Materiale principale', 'materiale', 'rivestimento'), dopo(R, 'Colore')), g('sku'), g('image'))

LEGGI = dict(d=s_deghi, m=s_mc, i=s_ikea, j=s_jysk, k=s_sklum, b=s_beliani, t=s_benuta, l=s_lampade, g=s_songmics, o=s_miliboo)
def scheda(u, corta=False):
    """corta: solo prezzo e disponibilita'"""
    v = LEGGI[SITI[u.split('/')[2]]](u, corta)
    if v and v['s'] == 'd' and v['ok'] and not corta and v['kg']: v['sp'] = deghi_sped(v['kg'])
    return v

# ---------- i cataloghi
def indice(s):
    if s in _memo: return _memo[s]
    def mappe(*U): return [x for u in U for x in loc(prendi(u)[2])]
    if s == 'd': L = mappe(*[f'https://www.deghi.it/sitemap-{k}.xml' for k in ('interno', 'illuminazione', 'ufficio', 'bagno')])
    elif s == 'i': L = mappe(*[x for x in mappe('https://www.ikea.com/sitemaps/sitemap.xml') if '/prod-it-IT' in x])
    elif s == 'j': L = [x for x in mappe('https://jysk.it/sitemap.xml') if x.count('/') >= 5 and not re.search(r'/(inspiration|negozi|giardino|natale|b2b)/', x)]
    elif s == 'k': L = [x for x in mappe('https://www.sklum.com/it/img/core/skl/feed/sitemaps/general_sitemap_skl_it.xml') if re.search(r'/\d+-[^/]+\.html', x)]
    elif s == 'b': L = [x for x in mappe('https://www.beliani.it/sitemap_content_1.xml', 'https://www.beliani.it/sitemap_content_2.xml') if re.search(r'-\d{5,}\.html', x)]
    elif s == 't': L = mappe('https://www.benuta.it/images_sitemap.xml')
    elif s == 'l': L = [x for k in (1, 2) for x in mappe(f'https://www.lampade.it/media/sitemap/sitemap_it_it-13-{k}.xml') if '/p/' in x]
    elif s == 'g': L = [x for m in mappe('https://www.songmics.it/sitemap.xml') if 'products' in m for x in mappe(m) if '/products/' in x]
    elif s == 'o': L = mappe('https://www.miliboo.it/sitemap/sitemap_produits_it.xml')
    elif s == 'm':
        R = {}
        for c in MC_CAT:
            k = json.loads(prendi('https://www.mondoconv.it/graphql', {'query': '{categoryList(filters:{url_path:{eq:"%s"}}){id}}' % c})[2])['data']['categoryList']
            for p in range(1, 9) if k else []:
                I = mc('category_id:{eq:"%s"}' % k[0]['id'], p)['items'] or []
                for x in I:
                    if x: v = mc_voce(x); R[v['u']] = dict(v, t=f"{v['n']} {v['a']} {c}".lower())
                if len(I) < 100: break
        _memo['m+'] = R; _memo[s] = [(u, v['t']) for u, v in R.items()]; return _memo[s]
    _memo[s] = [(u, parole(u)) for u in dict.fromkeys(L)]; return _memo[s]

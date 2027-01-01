"""Scrive ../../mobili.json: mobili, prodotti veri e, per ogni punto di vista, dove mettere i pallini.
I pallini si trovano lanciando raggi dal punto di vista sulla stessa geometria che usa l'app (CASA_LAVORO/foto: geo*.npz).
Uso: CASA_LAVORO=... python genera.py   (serve bpy, per mathutils)"""
import json, math, multiprocessing, os, re, sys
import numpy as np
import bpy; from mathutils import Vector
from mathutils.bvhtree import BVHTree
import casa
Q = os.path.dirname(os.path.abspath(__file__)); APP = os.path.join(Q, '..', '..')
sys.path.insert(0, os.path.join(Q, '..')); from percorsi import S as LAV
P = json.load(open(os.path.join(Q, 'prodotti.json'))); VISTO = '2027-01-01'
js = open(os.path.join(APP, 'app.js')).read(); nodi = {m[0]: (float(m[1]), float(m[2]), m[3]) for m in re.findall(r"(\w\w\d): \[([\d.]+), ([\d.]+), '(\w+)'\]", js)}
G = {a: np.load(f'{LAV}geo{"-%d" % a if a else ""}.npz') for a in (0, 3, 6)}; NB = int(G[0]['NB'])
def albero(a):
    V, I = G[0]['V'], G[0]['I']
    if a: I = I[:NB]; I = np.concatenate([I, G[a]['I'] + len(V)]); V = np.concatenate([V, G[a]['V']])
    return BVHTree.FromPolygons(V.tolist(), I.tolist())
def dentro(b, p):
    x, y, z = p[0] - b[0], p[1] - b[1], p[2] - b[2]; a = math.radians(b[6]); c, s = math.cos(a), math.sin(a); x, y = c * x + s * y, c * y - s * x; f = b[7] if len(b) > 7 else 0
    if f == 1: return math.hypot(x / b[3], y / b[4]) <= 1 and abs(z) <= b[5]
    if f == 2: return math.hypot(x / b[3], z / b[5]) <= 1 and abs(y) <= b[4]
    return abs(x) <= b[3] and abs(y) <= b[4] and abs(z) <= b[5]
MURI = [p for _, p in json.load(open(LAV + 'walls.json'))]
def stacca(b):
    """toglie dalla scatola il muro a cui il mobile e' appoggiato, cosi' non si illumina"""
    a = math.radians(b[6]); c, s = math.cos(a), math.sin(a); f = [-b[3], b[3], -b[4], b[4]]
    for P_ in MURI:
        L = [(c * (x - b[0]) + s * (y - b[1]), c * (y - b[1]) - s * (x - b[0])) for x, y in P_]
        for (x0, y0), (x1, y1) in zip(L, L[1:] + L[:1]):
            for k, (u0, u1, t0, t1, h) in enumerate(((x0, x1, y0, y1, b[4]), (y0, y1, x0, x1, b[3]))):
                if abs(u0 - u1) > .004 or min(max(t0, t1), h) - max(min(t0, t1), -h) < .05: continue
                lo, hi = -[b[3], b[4]][k], [b[3], b[4]][k]
                if lo - .018 < u0 < lo + .14: f[2 * k] = max(f[2 * k], u0 + .018)
                if hi - .14 < u0 < hi + .018: f[2 * k + 1] = min(f[2 * k + 1], u0 - .018)
    mx, my = (f[0] + f[1]) / 2, (f[2] + f[3]) / 2; return [b[0] + c * mx - s * my, b[1] + s * mx + c * my, b[2], (f[1] - f[0]) / 2, (f[3] - f[2]) / 2, *b[5:]]
MOB = casa.ALL
for m in MOB:
    if m['i'] not in casa.FERMI: m['b'] = [b if len(b) > 7 else stacca(b) for b in m['b']]
SC = [(k, j, b) for k, m in enumerate(MOB) for j, b in enumerate(m['b'])]; SC.sort(key=lambda t: t[2][3] * t[2][4] * t[2][5])
def quale(p, a):
    for k, j, b in SC:
        if MOB[k]['e'] in (None, a) and dentro(b, p): return k, j
N = 60000; gold = math.pi * (3 - math.sqrt(5)); DIR = [Vector((math.cos(i * gold) * math.sqrt(1 - z * z), math.sin(i * gold) * math.sqrt(1 - z * z), z)) for i in range(N) for z in (1 - 2 * (i + .5) / N,)]
def ancore(v, d0, h0):
    """fino a 6 punti ben dentro il mobile e lontani fra loro: nell'app il pallino sta sul primo che e' inquadrato"""
    A = np.array([d for d, _ in v]); C = A @ A.T; n = (C > math.cos(math.radians(3))).sum(1); ok = np.flatnonzero(n >= .8 * n.max()); P_, D_ = [h0], [np.array(d0)]
    while len(P_) < 6 and len(ok):
        m = (A[ok] @ np.array(D_).T).max(1); i = int(m.argmin())
        if m[i] > math.cos(math.radians(14)): break
        P_.append(v[ok[i]][1]); D_.append(A[ok[i]])
    return P_
GROWS = ('bi1', 'di1', 'co1', 'co2', 'co3'); alberi = {a: albero(a) for a in (0, 3, 6)}
def vista(w):                       # cosa si vede da un punto, a una certa eta' della cameretta
    a, n = w; x, y, r = nodi[n]; T = alberi[a]; o = Vector((x, y, 1.5)); H = {}; L = []; V = {}
    for d in DIR:
        h = T.ray_cast(o, d, 12)[0]; q = h and quale(h, a)
        if q: H.setdefault(q, []).append((d, h))
    for (k, j), v in H.items():
        sr = len(v) * 4 * math.pi / N; mia = MOB[k]['r'] == r
        c = sum((d for d, _ in v), Vector()).normalized(); d, h = max(v, key=lambda t: t[0].dot(c))
        if sr < (.0025 if mia else .006) or (not mia and (h - o).length > 6.5): continue
        L.append([k, j, *(round(t, 2) for q in ancore(v, d, h) for t in q)]); V[k] = max(V.get(k, 0), sr)
    return n + (str(a) if a else ''), sorted(L), V
lavori = [(0, n) for n in nodi] + [(a, n) for a in (3, 6) for n in GROWS]
with multiprocessing.get_context('fork').Pool(4) as pool: ris = pool.map(vista, lavori, 1)
punti = {k: l for k, l, _ in ris}; conta = {}
for _, _, v in ris:
    for k, s in v.items(): conta[k] = max(conta.get(k, 0), s)
usati = {s for m in MOB for s in (m['p'][0], *(m['alt'] or ())[:1])}
for s in usati: assert s in P, s
print('prodotti usati', len(usati), 'non usati', sorted(set(P) - usati)); print('mai visti', [(MOB[k]['r'], MOB[k]['i'], MOB[k]['e']) for k in range(len(MOB)) if k not in conta]); print({n: len(v) for n, v in punti.items()})
out = dict(visto=VISTO, prodotti={k: P[k] for k in P if k in usati}, mobili=[{k: v for k, v in dict(r=m['r'], i=m['i'], n=m['n'], d=m['d'], p=[list(m['p'])] + ([list(m['alt'])] if m['alt'] else []), b=[[round(t, 3) for t in b] for b in m['b']], e=m['e'], w=m['w']).items() if v not in (None, '')} for m in MOB], punti=punti)
open(os.path.join(APP, 'mobili.json'), 'w').write(json.dumps(out, ensure_ascii=False, separators=(',', ':'))); print(os.path.getsize(os.path.join(APP, 'mobili.json')))

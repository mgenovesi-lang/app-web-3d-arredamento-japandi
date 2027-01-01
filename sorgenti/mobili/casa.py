"""I mobili della casa: dove stanno (scatole orientate, in metri) e che cosa si cerca nei negozi al loro posto.

Ogni mobile: M(stanza, id, nome, misure nostre in cm, ruolo, quanti, scatole, eta', nota).
Il ruolo e la regola per quanti ne servono stanno in cerca.py; i prodotti scelti stanno in listino.json.
Le scatole si scrivono nel sistema del muro a cui il mobile e' appoggiato, come in ../house/rooms.py."""
import math
SORG, SROT = (13.31, -.95), -22.2
ALL = []
def rot(x, y, r):
    a = math.radians(r); c, s = math.cos(a), math.sin(a); return c * x - s * y, s * x + c * y
def B(ox, oy, r, x0, x1, y0, y1, z0, z1, S=False):
    """scatola [x0,x1]x[y0,y1]x[z0,z1] in un sistema con origine (ox,oy) ruotato di r gradi; S: dentro il sistema obliquo"""
    cx, cy = rot((x0 + x1) / 2, (y0 + y1) / 2, r); cx += ox; cy += oy
    if S: cx, cy = rot(cx, cy, SROT); cx += SORG[0]; cy += SORG[1]; r += SROT
    return [cx, cy, (z0 + z1) / 2, abs(x1 - x0) / 2, abs(y1 - y0) / 2, (z1 - z0) / 2, r]
W = lambda x0, x1, y0, y1, z0, z1, S=False: B(0, 0, 0, x0, x1, y0, y1, z0, z1, S)     # scatola dritta
C = lambda x, y, r, z0, z1, S=False: B(0, 0, 0, x - r, x + r, y - r, y + r, z0, z1, S) + [1]     # tonda, attorno a un punto
T = lambda b: b + [2]                                                                   # tonda e appesa al muro (specchi)
FERMI = {'listelli', 'listelli2', 'testata', 'doccia', 'cucina', 'lavagna'}                     # qui va illuminato anche il muro
def M(r, i, n, d, k, q, box, e=None, w=''):
    ALL.append(dict(r=r, i=i, n=n, d=d, k=k, q=q, b=box if isinstance(box[0], list) else [box], e=e, w=w))

# ---------- salotto
M('salotto', 'divano', 'Divano', '250 × 98 × 77', 'divano', None, W(7.64, 8.67, .76, 3.30, 0, .97))
M('salotto', 'orso', 'Poltrona orsetto', '84 × 80 × 96', 'orsetto', None, C(8.89, 3.80, .50, 0, .98))
M('salotto', 'tavolini', 'Tavolini', 'Ø 92 × 36 e Ø 46 × 44', 'tavolini', None, [C(9.18, 1.98, .47, 0, .62), C(9.72, 2.62, .25, 0, .72)])
M('salotto', 'tv', 'Mobile TV', '240 × 50 × 67', 'tv', None, W(10.18, 10.71, .10, 2.54, 0, .70))
M('salotto', 'listelli', 'Parete a listelli', '247 × 320', 'listelli', 'l247', W(10.62, 10.80, .02, 2.52, 0, 3.2))
M('salotto', 'tappeto', 'Tappeto', '260 × 210', 'tappetoL', None, W(7.98, 10.12, .53, 3.17, -.03, .06))
M('salotto', 'piantana', 'Lampada da terra', 'Ø 42 × 190', 'piantana', None, C(7.98, 3.80, .24, 0, 1.95))
M('salotto', 'lampada', 'Lampada di carta', 'Ø 76', 'cartaG', None, C(9.2, 2.0, .40, 1.98, 2.78))
M('salotto', 'mensole', 'Mensole', '165 × 22', 'mensola', 'l200', W(7.78, 9.47, 4.08, 4.36, 1.50, 2.36))
M('salotto', 'tenda', 'Tende', '198 × 310', 'tenda', None, W(8.40, 10.42, .03, .24, 0, 3.16))
# ---------- cucina
M('cucina', 'cucina', 'Cucina', '186 × 60 × 90', 'cucina', None, W(11.30, 13.13, 3.50, 4.18, 0, 2.3), w='Le misure vanno verificate sul posto.')
M('cucina', 'colonne', 'Colonne dispensa', '162 × 62 × 262', 'colonna', 'l165', W(13.08, 13.80, 2.50, 4.16, 0, 2.66), w='Il frigo è da scegliere a parte.')
M('cucina', 'panca', 'Panca', '255 × 46 × 49', 'panca', 'l255', W(-.50, .03, .52, 3.13, 0, .78, True))
M('cucina', 'tavolo', 'Tavolo tondo', 'Ø 118 × 74', 'tavoloT', None, C(-1.02, 1.78, .61, .05, 1.12, S=True))
M('cucina', 'sedie', 'Sedie', '50 × 50 × 78', 'sedie', None, [C(-1.748, 2.188, .37, 0, .80, True), C(-1.66, 1.28, .37, 0, .80, True), C(-.97, .92, .37, 0, .80, True)])
M('cucina', 'lampada', 'Lampadario a dado', 'Ø 60', 'bambu', None, C(-1.02, 1.78, .36, 1.40, 2.40, S=True), w='Il dado da venti facce è una nostra idea: in negozio c’è il bambù, che sta bene con lo stile japandi.')
M('cucina', 'caffe', 'Mobile del caffè', '144 × 36 × 89', 'credenza', None, W(10.915, 11.27, .13, 1.66, 0, 1.85))
M('cucina', 'tenda', 'Tende', '132 × 208', 'tendaC', None, W(-1.62, -.22, .0, .30, 1.0, 3.14, True))
# ---------- camera
M('camera', 'letto', 'Letto basso', '215 × 184 × 50', 'letto', None, W(5.32, 7.455, 1.03, 2.91, 0, 1.0))
M('camera', 'testata', 'Testata a listelli', '405 × 118', 'testata', None, W(7.44, 7.58, .03, 4.12, 0, 1.22))
M('camera', 'comodini', 'Comodini', '46 × 40 × 33', 'comodino', None, [W(7.06, 7.455, .47, .97, 0, .62), W(7.06, 7.455, 2.97, 3.47, 0, .62)])
M('camera', 'armadio', 'Armadio', '380 × 60 × 262', 'armadio', None, W(3.85, 4.53, .40, 4.24, 0, 2.80))
M('camera', 'lampade', 'Lampade sui comodini', 'Ø 27', 'lampadina', None, [C(7.27, .72, .19, .80, 1.24), C(7.27, 3.22, .19, .80, 1.24)], w='Le nostre scendono dal soffitto, queste si appoggiano sul comodino.')
M('camera', 'tappeto', 'Tappeto', '290 × 205', 'tappetoL', None, W(4.83, 6.92, .53, 3.47, -.03, .06))
M('camera', 'lampada', 'Lampada di carta', 'Ø 72', 'cartaG', None, C(5.75, 2.2, .38, 2.02, 2.80))
M('camera', 'tenda', 'Tende', '250 × 310', 'tenda', None, W(4.00, 6.58, .03, .25, 0, 3.16))
# ---------- studio
M('studio', 'libreria', 'Libreria a parete', '258 × 32 × 275', 'libreria', None, W(.01, 2.63, 2.79, 3.17, 0, 2.80))
M('studio', 'gaming', 'Scrivania da gaming', '220 × 74 × 75', 'scrivaniaL', None, W(.085, .84, .20, 2.46, 0, 1.42))
M('studio', 'listelli', 'Parete a listelli', '276 × 320', 'listelli', 'l276', W(-.04, .13, .0, 2.80, 0, 3.2))
M('studio', 'sedia', 'Sedia da gaming', 'altezza 111', 'girevole', None, C(1.05, 1.30, .45, 0, 1.25), w='Le orecchie da gatto si comprano a parte e si agganciano allo schienale.')
M('studio', 'ricamo', 'Scrivania da ricamo', '214 × 73 × 75', 'scrivaniaL', None, W(3.00, 3.70, .14, 2.32, 0, 1.34))
M('studio', 'sedia2', 'Seconda sedia', 'altezza 109', 'girevole', None, C(2.66, 1.16, .39, 0, 1.12), w='')
M('studio', 'cassettiera', 'Cassettiera dei fili', '40 × 50 × 60', 'cassettiera', None, W(3.12, 3.70, .26, .70, .02, .66))
M('studio', 'mensola', 'Mensola', '109 × 24', 'mensola', None, W(3.50, 3.80, .15, 1.30, 1.48, 1.86))
M('studio', 'retro', 'Angolo retrogaming', '82 × 44 × 50', 'cuboB', None, W(2.18, 3.04, .0, .47, 0, .95))
M('studio', 'tappeto', 'Tappeto tondo', 'Ø 180', 'tondoG', None, C(2.26, 1.42, .92, -.03, .05))
M('studio', 'lampada', 'Lampada di carta', 'Ø 58', 'cartaG', None, C(1.95, 1.55, .31, 2.16, 2.80))
M('studio', 'tenda', 'Tende', '168 × 310', 'tenda', None, W(.44, 2.17, .03, .22, 0, 3.14))
# ---------- corridoio
M('corridoio', 'mensola', 'Mensola lunga', '475 × 15', 'quadri', None, W(4.08, 8.87, 5.40, 5.64, .96, 1.42))
M('corridoio', 'passatoia', 'Passatoia', '550 × 64', 'passatoia', None, W(4.03, 9.57, 4.70, 5.38, -.03, .05))
M('corridoio', 'forziere', 'Forziere', '78 × 42 × 51', 'forziere', None, W(2.70, 3.54, 5.06, 5.54, 0, .56))
# ---------- bagno
M('bagno', 'lavabo', 'Mobile con lavabo', '118 × 50 × 62', 'lavabo', None, W(10.26, 10.84, 5.92, 7.14, .12, 1.14))
M('bagno', 'specchio', 'Specchio tondo con luce', 'Ø 84', 'specchioT', None, T(B(10.80, 7.12, -90, .11, 1.09, -.18, .06, 1.14, 2.20)))
M('bagno', 'doccia', 'Doccia', '105 × 110 × 211', 'doccia', None, W(8.90, 10.05, 7.24, 8.60, -.02, 3.2), w='È la parete in vetro; piatto, piastrelle e rubinetti sono da scegliere con l’idraulico.')
M('bagno', 'sgabello', 'Sgabello', '40 × 30 × 25', 'sgabello', None, W(9.07, 9.53, 7.44, 7.80, .005, .45))
M('bagno', 'termo', 'Scaldasalviette', '46 × 105', 'termo', None, W(9.08, 9.62, 5.66, 5.88, .85, 2.0))
M('bagno', 'tappeto', 'Tappeto a fiore', '80 × 54', 'tappBagno', None, W(9.71, 10.31, 6.08, 6.96, -.03, .06) + [1])
M('bagno', 'sanitari', 'WC e bidet', '54 × 36 × 40', 'sanitari', None, [W(8.96, 9.60, 5.82, 6.28, 0, .62), W(8.96, 9.60, 6.43, 6.89, 0, .62)])
# ---------- antibagno e WC
M('wc', 'lavabo', 'Lavabo con mensola', '76 × 36', 'lavabino', None, W(11.28, 12.08, 7.24, 7.68, .64, 1.20))
M('wc', 'specchio', 'Specchio ovale', '47 × 73', 'ovale', None, T(W(11.42, 11.94, 7.54, 7.70, 1.21, 1.99)))
M('wc', 'vaso', 'WC', '54 × 36 × 40', 'wc', None, W(12.66, 13.27, 6.78, 7.22, 0, .62))
# ---------- cameretta, da neonata
M('neonata', 'lettino', 'Lettino', '124 × 66', 'lettino', None, W(1.15, 2.44, 4.89, 5.60, 0, 1.0), 0)
M('neonata', 'poltrona', 'Poltrona per allattare', '80 × 78 × 97', 'dondolo', None, C(.55, 4.92, .55, 0, 1.0), 0)
M('neonata', 'tavolino', 'Tavolino', 'Ø 34 × 50', 'tavolinoP', None, C(.245, 4.17, .20, 0, .90), 0)
M('neonata', 'tappeto', 'Tappeto tondo', 'Ø 110', 'tondoP', None, C(1.17, 4.27, .57, -.03, .06), 0)
M('neonata', 'fasciatoio', 'Fasciatoio', '98 × 50 × 86', 'fasciatoio', None, W(.40, 1.43, 3.23, 3.79, 0, 1.15), 0)
M('neonata', 'mensola', 'Mensola', '98 × 19', 'libriK', None, W(.38, 1.45, 3.29, 3.48, 1.37, 1.80), 0)
M('neonata', 'pioli', 'Appendiabiti', '79', 'pioli', None, W(-.02, .18, 3.25, 4.08, .95, 1.80), 0)
# ---------- cameretta, 3 anni
M('neonata', 'casetta', 'Letto a casetta', '168 × 80', 'casetta', None, W(.71, 2.45, 4.74, 5.60, 0, 2.09), 3)
M('neonata', 'tavolino3', 'Tavolino', 'Ø 52 × 42', 'tavoloK', None, C(.36, 4.36, .28, 0, .72), 3)
M('neonata', 'funghi3', 'Sgabelli a fungo', 'Ø 30 × 25', 'fungo', None, [C(.70, 4.56, .18, 0, .30), C(.36, 3.88, .18, 0, .30)], 3)
M('neonata', 'giochi3', 'Mobile dei giochi', '106 × 30 × 62', 'giochi', None, W(.42, 1.53, 3.23, 3.58, 0, 1.05), 3)
M('neonata', 'libri3', 'Mensola per i libri', '98 × 12', 'libriK', None, W(.42, 1.53, 3.28, 3.45, 1.07, 1.54), 3)
M('neonata', 'tappeto3', 'Tappeto tondo', 'Ø 100', 'tondoP', None, C(1.20, 4.06, .53, -.03, .06), 3)
M('neonata', 'pioli3', 'Appendiabiti', '74', 'pioli', None, W(-.02, .18, 3.25, 4.03, .55, 1.32), 3)
# ---------- cameretta, 6 anni
M('neonata', 'letto6', 'Letto con cassettoni', '190 × 88', 'singolo', None, W(.50, 2.46, 4.66, 5.60, 0, 1.25), 6)
M('neonata', 'scrivania6', 'Scrivania', '114 × 52 × 60', 'scrivaniaK', None, W(-.02, .56, 3.44, 4.62, 0, 1.0), 6)
M('neonata', 'sedia6', 'Sedia', '40 × 42 × 60', 'girevoleK', None, C(.90, 4.02, .25, 0, .66), 6)
M('neonata', 'libreria6', 'Libreria da gatto', '88 × 28 × 116', 'libreriaB', None, W(.62, 1.55, 3.23, 3.57, 0, 1.40), 6)
M('neonata', 'tappeto6', 'Tappeto tondo', 'Ø 88', 'tondoP', None, C(1.54, 4.22, .48, -.03, .06), 6)
M('neonata', 'pioli6', 'Appendiabiti', '58', 'pioli', None, W(2.28, 2.50, 3.30, 3.92, .70, 1.50), 6)
for e in (0, 3, 6):
    M('neonata', 'tenda', 'Tende', '125 × 212', 'tendaC', None, W(-.16, .02, 4.02, 5.33, .9, 3.10), e)
    M('neonata', 'nuvola', 'Lampada a nuvola', 'Ø 60', 'nuvola', None, C(1.10, 4.20, .36, 2.20, 2.80), e)
# ---------- sala d'attesa
M('attesa', 'poltrone', 'Poltrone', '75 × 80 × 100', 'poltrona', None, [C(12.215, 4.88, .53, 0, 1.03), C(13.33, 4.90, .49, 0, 1.03)])
M('attesa', 'tavolino', 'Tavolino', 'Ø 36 × 52', 'tavolinoP', None, C(12.79, 4.64, .20, 0, .85))
M('attesa', 'funghi', 'Sgabelli a fungo', 'Ø 32 × 29', 'fungo', None, [C(13.56, 6.62, .20, 0, .34), C(13.56, 7.03, .20, 0, .34)])
M('attesa', 'scaffale', 'Scaffale dei giochi', '108 × 38 × 156', 'scaffaleG', None, W(12.14, 13.26, 6.00, 6.44, 0, 1.80))
M('attesa', 'panca', 'Panca d’ingresso', '106 × 36 × 50', 'pancaI', None, W(13.35, 14.45, 7.26, 7.565, 0, .62))
M('attesa', 'ganci', 'Appendiabiti', '110', 'pioli', 'l110', W(13.35, 14.45, 7.40, 7.565, .95, 1.80))
M('attesa', 'listelli2', 'Listelli all’ingresso', '110 × 210', 'listelli', 'l120', W(13.33, 14.47, 7.57, 7.70, 0, 2.15))
M('attesa', 'listelli', 'Parete a listelli', '186 × 320', 'listelli', 'l186', W(11.82, 13.72, 4.20, 4.36, 0, 3.2))
M('attesa', 'tisane', 'Angolo tisane', '74 × 31 × 82', 'credenzina', None, W(10.98, 11.37, 5.59, 6.39, 0, 1.30))
M('attesa', 'lampade', 'Lampade di carta', 'Ø 72 e Ø 44', 'cartaG', 'n2', [C(12.75, 5.15, .38, 1.96, 2.74), C(13.35, 5.75, .24, 2.42, 2.94)])
M('attesa', 'tappeto', 'Tappeto', '198 × 133', 'tappetoM', None, W(11.78, 13.80, 4.40, 5.77, -.03, .06))
# ---------- sala sedute (sistema obliquo)
M('sedute', 'tenda_gioco', 'Tenda da gioco', '100 × 100 × 150', 'tenda_gioco', None, W(.10, 1.22, .24, 1.22, 0, 1.58, True))
M('sedute', 'tappeto', 'Tappeto tondo', 'Ø 172', 'tondoG', None, C(1.10, 2.10, .88, -.03, .06, S=True))
M('sedute', 'sabbia', 'Tavolo della sabbia', '80 × 54 × 42', 'sabbia', None, W(1.92, 2.52, .55, 1.41, 0, .72, True))
M('sedute', 'lavagna', 'Lavagna', '106 × 82', 'lavagna', None, W(2.38, 2.54, .45, 1.53, .46, 1.305, True))
M('sedute', 'tavolino', 'Tavolino da disegno', 'Ø 66 × 47', 'tavoloK', None, C(2.02, 2.92, .35, 0, .78, S=True))
M('sedute', 'funghi', 'Sgabelli a fungo', 'Ø 32 × 29', 'fungo', None, [C(1.60, 2.96, .19, 0, .34, S=True), C(2.12, 2.34, .19, 0, .34, S=True)])
M('sedute', 'libri', 'Librerie per i piccoli', '98 × 12, due file', 'libriK', 'l120', W(.04, .32, 1.69, 2.73, .28, 1.20, True))
M('sedute', 'basso', 'Mobile dei giochi', '133 × 33 × 80', 'basso', None, W(1.13, 2.52, 3.38, 3.80, 0, 1.25, True))
M('sedute', 'tappeto2', 'Tappeto dei colloqui', '196 × 142', 'tappetoM', None, W(1.00, 2.46, 4.00, 6.00, -.03, .05, True))
M('sedute', 'scrivania', 'Scrivania dei colloqui', '134 × 66 × 75', 'scrivaniaM', None, W(1.10, 2.49, 4.74, 5.44, 0, 1.25, True))
M('sedute', 'sedie', 'Sedie dei colloqui', '50 × 52 × 75', 'sedie', None, [C(1.80, 5.78, .34, 0, .80, True), C(1.44, 4.39, .34, 0, .80, True), C(2.10, 4.40, .34, 0, .80, True)], w='Una per te e due per i genitori.')
M('sedute', 'mensola', 'Mensola', '118 × 25', 'mensola', None, W(1.23, 2.49, 5.79, 6.03, 1.55, 2.0, True))
M('sedute', 'listelli', 'Parete a listelli', '130 × 320', 'listelli', 'l130', W(1.17, 2.53, 6.00, 6.14, 0, 3.2, True))
M('sedute', 'libreria', 'Libreria', '88 × 30 × 235', 'libreriaA', None, W(-.85, .09, 3.42, 3.80, 0, 2.45, True))
M('sedute', 'lampade', 'Lampade di carta', 'Ø 68 e Ø 54', 'cartaG', 'n2', [C(1.24, 2.02, .36, 2.04, 2.80, S=True), C(1.80, 4.90, .29, 2.10, 2.74, S=True)])
M('sedute', 'tenda', 'Tende', '142 × 310', 'tenda', None, W(1.04, 2.52, .02, .28, 0, 3.14, True))

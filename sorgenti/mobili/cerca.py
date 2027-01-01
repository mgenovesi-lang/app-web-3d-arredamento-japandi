"""Che cosa si cerca per ogni mobile della casa, e come si sceglie fra quello che i negozi vendono.

Ogni ruolo: si (parole che ci devono essere), no (parole vietate, oltre a quelle di tutti), pz (prezzo minimo e massimo, per pezzo),
L P H (misure ammesse in cm, lato lungo per primo), bene (parole che piacciono), neg (dove cercare)."""
import math, re
import negozi as N

NO = r'giardin|estern|outdoor|balcon|terrazz|ricambi|fodera|copri|ner[oa]\b|\bnere\b|\bneri\b|black|antracit|grigio scuro|\brosso|\bviola|\bblu\b|lucid|industrial|cemento|marmo|barocc|natal|\bcan[ei]\b|gatt|cucci|animali|campeggio|gonfiabil|lilla|fucsia|oro\b|dorat|argent|cromat|petrolio|turches|senape|bordeaux|ottone|leopard|zebr|velluto|ecopelle|similpelle|pelle\b|plastica|polipropilene|metallo nero|outlet|usato|kit di|accessori per'
BENE = {r'rover|legno natural|natural|chiaro|frassin|betull|pino\b|bambu|hevea|acacia|mango|paulownia|faggio|olmo|noce': 3, r'beige|crema|avorio|sabbia|lino|teddy|boucl|panna|tortora|greige|cotone|juta|iuta|corda|carta|rattan|vimini|cannett|listell': 2, r'bianc|verde salvia|terracotta|salvia|color legno': 1}
R = {}
def ruolo(k, si, pz, L=None, P=None, H=None, no='', bene='', neg='dmijkbgo', q=None, libero='', tondo=False, ritto=False, giri=1):
    vieta = NO
    for x in libero.split('|') if libero else []: vieta = vieta.replace(x + '|', '').replace('|' + x, '')
    R[k] = dict(si=re.compile(si), no=re.compile(vieta + ('|' + no if no else '')), pz=pz, L=L, P=P, H=H, bene=bene, neg=neg, q=q, tondo=tondo, ritto=ritto, giri=giri)
"""tondo: dev'essere rotondo; ritto: il lato piu' lungo e' l'altezza (pannelli); giri: quante volte di piu' si cerca dove c'e' poco da scegliere
q: 'n3' ne servono tre, 'l475' si affiancano fino a 475 cm, 't2' due teli"""
ruolo('divano', r'\bdivan[oi]\b', (150, 540), (175, 256), (70, 110), no=r'letto|angolar|chaise|penisola|componibil|modular|bambin|2 pezzi|tre pezzi|\bset\b|e poltron|pouf|cuscin|tavolin|lato divano|da divano|dietro|posto\b|relax|reclin|gamb|plaid|schienale')
ruolo('orsetto', r'poltron.*(teddy|boucl|peluche|sherpa|montone|pelliccia|ciniglia|agnell)|(teddy|boucl|peluche|sherpa).*poltron', (70, 270), (55, 100), (55, 100), (60, 110), no=r'divano|letto|ufficio|girevole con ruote|scrivania|dondol|sgabell|\bset\b|reclin')
ruolo('tavolini', r'tavolin', (35, 230), (60, 105), None, (25, 55), no=r'bambin|scrivani|trucco|comodin|regolabil|ruote|vassoi|sedi|computer|quadrat|gaming|notte')
ruolo('tv', r'(mobile|porta|supporto|credenza|madia).{0,25}\btv\b|\btv\b.*(mobile|banco)|mobili? tv', (70, 330), (150, 245), (28, 52), (30, 70), no=r'staffa|pensile|parete attrezzata|libreria|angolar|camino|a muro|sospes|girevol')
ruolo('listelli', r'pannell.*(listell|dogh|acustic|cannett)|listelli.*parete', (15, 75), (30, 125), None, (115, 290), no=r'libreria|lett[oi]|ufficio|scrivani|divisori|separe|paravent|tv|scorrevol|porta |mobile|comodin|reti|magnetic|armadi|sedia|cucina', neg='dkbgoi', libero='ner[oa]\\b', ritto=True, giri=2)
ruolo('testata', r'testat|testier', (40, 240), (140, 215), None, (60, 145), no=r'lett[oi] (?:con|contenitor|sommier|matrimonial|imbott)|singol|90 cm|bambin|sponda|cuscin|materass|culla|comodin|^lett', neg='kdbojig', bene=r'legno|rattan|listell|cannett')
ruolo('tappetoL', r'tappet', (40, 290), (230, 305), (160, 215), no=r'bagno|passato|doccia|bambin|tond|rotond|antiscivolo|sottotappet|cucina|zerbin|fitness|yoga|auto|scala|gioco|pelle', neg='tijbkdm')
ruolo('tappetoM', r'tappet', (20, 170), (165, 235), (110, 165), no=r'bagno|passato|doccia|bambin|tond|rotond|antiscivolo|sottotappet|cucina|zerbin|fitness|yoga|auto|scala|gioco|pelle', neg='tijbkdm')
ruolo('tondoG', r'tappet.*(tond|rotond|\bo ?\d)', (20, 190), (130, 205), None, no=r'bagno|doccia|antiscivolo|zerbin|sottotappet|rettang|ovale|gioco', neg='tijbkdm', tondo=True)
ruolo('tondoP', r'tappet.*(tond|rotond|nuvol|fiore|\bo ?\d)', (9, 95), (78, 145), None, no=r'bagno|doccia|antiscivolo|zerbin|sottotappet|ovale|gioco|puzzle|letter|strad|giochi', neg='tijbkdm', bene=r'rosa|fiore|nuvola|stelle|arcobaleno', tondo=True)
ruolo('passatoia', r'passatoi|corsia|tappet.*(\b(60|70|80) ?x ?(2[0-9]0|3[0-9]0))', (12, 130), (195, 320), (55, 90), no=r'bagno|cucina|tavol|runner|antiscivolo|scala', neg='tijbkdmo', q='l550')
ruolo('piantana', r'piantana|lampada (?:da|a) (?:terra|piantana|stelo)', (9, 130), None, None, (105, 195), no=r'led lettura|con ripian|con mensol|ufficio|arco|faretto|flessibil|bambin|solare|globo|cristall|tiffany', neg='ijbkldgo', bene=r'carta|bambu|tessuto|lino|rattan', libero='ner[oa]\\b|ottone')
ruolo('cartaG', r'(lampad.*sospension|lampadari|paralum|sospensione|lampada a? ?soffitto).*(carta|bambu|rattan|lino|corda|tessuto|vimini|riso)|(carta|bambu|rattan|lino).*(lampad.*sospension|paralum)|risbyn|gullsudare|regolit', (4, 95), (38, 90), None, no=r'da tavolo|da terra|parete|stella|bambin|ricambio|natale|plafonier', neg='ilkbjdo', bene=r'carta|riso|tond', libero='ner[oa]\\b')
ruolo('bambu', r'(lampad.*sospension|lampadari|paralum|sospensione|lampada a? ?soffitto).*(carta|bambu|rattan|lino|corda|vimini|legno|riso)|risbyn|taggtofs', (15, 130), (33, 75), None, no=r'da tavolo|da terra|parete|stella|bambin|natale|plafonier', neg='ilkbjdo', bene=r'bambu|rattan|legno', libero='ner[oa]\\b')
ruolo('mensola', r'mensol', (8, 75), (85, 195), (12, 32), None, no=r'angol|bagno|con ganci|staffe?\b|bambin|doccia|libri per|quadri|tv|scrivani|vetro|cubo|spezie|cucina|specchi|scaffal|libreria|portabott|ripiani|piedistall|reggimensol|interna', neg='dijkbgom')
ruolo('tenda', r'\btend[ae]\b', (8, 80), (100, 320), None, (290, 320), no=r'doccia|veneziana|rullo|plissett|alveol|bastone|binario|zanzar|gioco|porta|cucina|luminos|led|laterale|sole|campegg|pacchetto|pannello|vela|festonat|mantovan|stampa', neg='ijkdb', bene=r'lino|velo|filtrant|semitrasparent', q='t2')
ruolo('tendaC', r'\btend[ae]\b', (8, 80), (100, 320), None, (205, 315), no=r'doccia|veneziana|rullo|plissett|alveol|bastone|binario|zanzar|gioco|porta|cucina|luminos|led|laterale|sole|campegg|pacchetto|pannello|vela|festonat|mantovan|stampa', neg='ijkdb', bene=r'lino|velo|filtrant|semitrasparent', q='t2')
ruolo('cucina', r'cucina', (200, 1250), (150, 250), None, None, no=r'mobile|pensil|base|colonna|angolo|ad angolo|isola|carrello|penisola|bambin|giocattol|piano|elettrodom|sgabell|mensol|rubinett|lavell', neg='mi', libero='ner[oa]\\b|lucid|cemento')
ruolo('colonna', r'dispensa|armadi[eo].*(multiuso|cucina|contenitore)|colonna|mobile.*(alto|dispensa)|credenza alta|vetrina', (70, 290), (55, 110), (28, 62), (165, 262), no=r'bagno|doccia|lavand|scarpier|pensil|forno|vetro|ufficio|scorrevol|metallo', neg='dmbgoikj', q='n2')
ruolo('panca', r'\bpanc(?:a|he|hetta)\b', (30, 190), (95, 205), (25, 50), (38, 60), no=r'addomin|pesi|scarpier|letto|tavolo|appendiab|bambin|cassapanc|schienale|angolar|picnic', neg='dijkbgom')
ruolo('tavoloT', r'tavol[oi]?\b.*(tond|rotond|\bo ?\d)|(tond|rotond).*tavol[oi]\b', (70, 290), (85, 125), None, (70, 79), no=r'tavolin|salotto|bambin|bar\b|allungabil|sedie|\bset\b|pieghevol|vetro|caff|basso|lampad|base per|gambe', neg='dijkbmgo', tondo=True)
ruolo('sedie', r'\bsedi[ae]\b', (25, 105), (38, 62), (38, 64), (68, 95), no=r'ufficio|girevol|scrivania|gaming|bambin|pieghevol|dondol|sgabell|bar\b|bagno|alta|tavolo|cuscin|ruote|regolabil|impilabil.*metall|trucco|da scrivania|ergonomic', neg='dijkbmgo', q='n3', bene=r'legno|corda|paglia|vienna|cannet')
ruolo('credenza', r'credenz|\bmadi[ae]\b|sideboard|cassettier.*(6|sei) cassett|buffet', (70, 270), (95, 150), (28, 45), (65, 105), no=r'alta|cucina completa|bagno|scarpier|bambin|\btv\b|pensil|angolar|vetrin|fasciat', neg='dmijkbgo')
ruolo('credenzina', r'credenz|\bmadi[ae]\b|mobile.*(ante|multiuso|contenitore|ingresso)|armadietto|mobiletto', (35, 160), (55, 95), (28, 45), (70, 110), no=r'alta|bagno|scarpier|bambin|\btv\b|pensil|angolar|lavabo|lavand|doccia|ufficio|sospes|parete|wc|toilette', neg='dmijkbgo')
ruolo('letto', r'\blett[oi]\b.*(160|matrimonial|king)|matrimonial.*lett', (110, 430), (165, 225), (150, 218), None, no=r'materass|rete\b|singol|bambin|contenitore ecop|castello|lenzuol|piumin|divano|coperta|copriletto|testata per|testiera per|set letto|parure|cassettiera|comodin|cuscin|fodera|trapunt|piazza e mezz|armadi|camera complet|140|180|cassett.*sotto', neg='dmijkbgo')
ruolo('comodino', r'comodin', (15, 95), (30, 55), (25, 50), (30, 62), no=r'lampad|bambin|ruote|set di 2.*metall|ricarica|sospes|letto con|a parete|trucco', neg='dmijkbgo', q='n2')
ruolo('armadio', r'\barmadi[oi]?\b|guardaroba', (150, 640), (140, 305), (48, 68), (185, 262), no=r'bambin|ufficio|metall|tessuto|aperto|cucina|bagno|scarpe|multiuso|interno|anta per|cassettiera per|ripian|portabiti|appendiab|angolar|ponte|lenzuol', neg='dmijkbgo')
ruolo('lampadina', r'lampada (?:da|a) (?:tavolo|comodino|notte)|abat', (4, 55), None, None, (12, 48), no=r'scrivania|ufficio|led lettura|bambin|ricaricabil|touch|pinza|esterno|cristall|vetro colorat|tiffany|cordless|solare|sale|unicorn', neg='ijkbldgo', q='n2', bene=r'carta|legno|lino|ceramica|tessuto|rattan', libero='ottone')
ruolo('libreria', r'libreri|scaffal', (45, 360), (60, 260), (22, 42), (175, 262), no=r'bambin|metall|angol|scala|ufficio|a muro|ferro|acciaio|cameretta|garage|cantina|bagno|cucina|divisori|scrivania|ganci|pensil', neg='dmijkbgo', q='l258')
ruolo('libreriaA', r'libreri|scaffal', (40, 240), (60, 125), (22, 42), (175, 262), no=r'bambin|metall|angol|scala|ufficio|a muro|ferro|acciaio|cameretta|garage|cantina|bagno|cucina|divisori|scrivania|ganci|pensil', neg='dmijkbgo')
ruolo('scrivaniaL', r'scrivani', (50, 290), (138, 222), (50, 82), (70, 80), no=r'bambin|angol|sedia|lampad|regolabil|elettric|libreri|parete|ribaltabil|trucco|organiz|cassettiera per|sgabell|tappet|ad l\b|a l\b|gambe|piano per|forma di l|supporto|gaming', neg='dmijkbgo')
ruolo('scrivaniaM', r'scrivani', (45, 230), (115, 165), (45, 76), (70, 80), no=r'bambin|angol|sedia|lampad|regolabil|elettric|libreri|parete|ribaltabil|trucco|organiz|cassettiera per|sgabell|tappet|ad l\b|a l\b|gambe|piano per|forma di l|supporto|gaming', neg='dmijkbgo')
ruolo('scrivaniaK', r'scrivani|banco', (30, 130), (75, 118), (38, 66), (50, 80), no=r'angol|sedia|lampad|elettric|libreri|parete|ribaltabil|trucco|organiz|cassettiera per|sgabell|tappet|gambe|piano per|forma di l|supporto|gaming|consolle', neg='dmijkbgo', bene=r'bambin|kids|cameretta')
ruolo('girevole', r'(sedi[ae]|poltron[ae]).*(ufficio|girevol|scrivania|ergonomic|ruote|gaming)', (35, 190), (45, 75), (45, 78), (78, 135), no=r'bambin|sgabell|tappet|pelle|salotto|senza ruote|sala da pranzo|cuscin|poggiapied', neg='dmijkbgo', bene=r'beige|crema|bianc|teddy|boucl|tortora')
ruolo('girevoleK', r'(sedi[ae]|poltron[ae]).*(ufficio|girevol|scrivania|cameretta|bambin|ragazz)|(orfjall|ragazz)', (25, 110), (38, 68), (38, 68), (60, 108), no=r'sgabell|tappet|pelle|salotto|sala da pranzo|cuscin|poggiapied|\bset\b|tavol|gaming|dondol|auto|alta', neg='dmijkbgo', bene=r'rosa|bianc|bambin|verde')
ruolo('cassettiera', r'cassettier|cassetti(?!er)', (25, 150), (28, 65), (28, 52), (45, 85), no=r'bambin|tessuto|plastic|trucco|letto|scrivania con|tavol|gioie|da tavol|armadi|interna|divisor|scatol|guanciale|comodino|fasciat|bagno|lavabo|cucina', neg='dmijkbgo', giri=2)
ruolo('cuboB', r'scaffal|libreri|cub[oi]|mobile basso|comodin.*doppi|kallax', (18, 130), (55, 100), (26, 46), (30, 80), no=r'bambin|metall|angol|ufficio|scarp|ferro|a muro|parete|pensil|cestin|inserto|giocattol|interna', neg='dmijkbgo', giri=2)
ruolo('quadri', r'mensol.*(quadr|cornic|foto)|mosslanda|mensol', (5, 45), (50, 200), (7, 24), None, no=r'angol|bagno|con ganci|staffe?\b|doccia|tv|scrivani|vetro|cubo|spezie|specchi|scaffal|libreria|portabott', neg='dijkbgom', q='l475')
ruolo('forziere', r'cassapanc|baul[ei]|panca.*contenitor|contenitor.*panca|ottoman.*contenitor|cassa\b.*legno', (35, 210), (60, 125), (28, 55), (36, 62), no=r'bambin|scarpier|letto|cuscin|esterno|tessuto|sedia', neg='dijkbgom', libero='lucid', bene=r'legno|mango|teak|acacia|rattan')
ruolo('lavabo', r'(mobile|base|arredo).*(bagno|lavabo)', (130, 460), (78, 122), (38, 52), None, no=r'sottolavabo|sopra|colonna|lavand|doppi|senza lavabo|specchio contenitore|angolar|lavatric|pensil|solo|60 cm|50 cm|40 cm|asciug|scarpier|multiuso|trucco', neg='dmbi', bene=r'sospes|rover|cannett')
ruolo('lavabino', r'(mobile|base|arredo).*lavabo|lavabo.*(mobile|mensol)|lavamani', (40, 230), (36, 78), (18, 46), None, no=r'sottolavabo|colonna|lavand|doppi|senza lavabo|angolar|lavatric|pensil|solo|100 cm|90 cm|80 cm|120 cm|scarpier|multiuso|resina nera', neg='dmbig', bene=r'salvaspaz|rover|sospes')
ruolo('specchioT', r'specchi.*(tond|rotond|\bo ?\d)|(tond|rotond).*specchi', (22, 190), (68, 92), None, no=r'trucco|tavolo|ingranditor|borsetta|ovale|contenitor|mobile|armadiett|consolle|da terra|bambin|vassoio', neg='dmikbjlgo', bene=r'led|luce|retroillumin', libero='ottone', tondo=True, giri=3)
ruolo('doccia', r'(parete|box|cabina).*doccia|doccia.*walk|walk.?in', (110, 420), (88, 122), None, (180, 212), no=r'colonna|piatto|vasca|angolo|semicircol|tenda|rubinett|scopa|guarnizion|mensol|profil[oi] (?:di|per)|barra|sgabell|tre lati|pieghevol|saloon|braccetto|laterale', neg='db', libero='ner[oa]\\b|cromat', giri=3)
ruolo('sgabello', r'sgabell|poggiapied|panchetta', (8, 70), (26, 55), (20, 42), (18, 48), no=r'bar\b|alt[oi]|regolabil|girevol|trucco|pouf|tavol|batteria|pianoforte|piegh|scaletta|ufficio|metall|schienale|cucina|portaspazz|giocattol|plastic', neg='ijkbgdom', bene=r'legno|bambu|bagno|teak|acacia')
ruolo('termo', r'^(termoarred|scaldasalviett|lazzarini|radiatore)', (55, 300), (38, 62), None, (75, 142), no=r'appendin|accappatoi|porta o|elettric|kit|valvol|ricambi|barra|stufa|resistenz|ventilat|cappuccio', neg='db', libero='ner[oa]\\b|cromat|lucid', giri=4)
ruolo('tappBagno', r'(tappet|tappetin).*(bagno|doccia)|bagno.*tappet', (5, 45), (58, 125), (40, 85), no=r'antiscivolo per vasca|ventose|\bset\b|passatoi|interno doccia|piatto|legno|bambu', neg='ijkbtdgo', bene=r'cotone|nuvol|fiore|ciuff')
ruolo('sanitari', r'(sanitari|vaso.*bidet|wc.*bidet|bidet.*(vaso|wc))', (110, 430), None, None, None, no=r'scopin|placca|cassetta|idroscop|tavolett|porta ?rotol|mobile|scarico|per wc|monoblocc|disabil|ricamb|sedile wc|copri ?wc(?! soft)|staff|fissagg|nera|nero', neg='db', libero='copri|lucid', giri=3)
ruolo('ovale', r'specchi.*(ovale|ovali|irregolar|organic|asimmetric)|specchi.*(tond|rotond)|(tond|rotond).*specchi', (14, 110), (35, 75), None, None, no=r'trucco|tavolo|ingranditor|borsetta|contenitor|mobile|armadiett|consolle|da terra|bambin|vassoio|led|luce', neg='dmikbjgo', bene=r'ovale|legno|rattan', libero='ottone', giri=3)
ruolo('wc', r'(vaso|\bwc\b|water).*(sospes|terra|filo)|(sospes|filo muro).*(vaso|\bwc\b)', (70, 290), (44, 62), (32, 42), None, no=r'scopin|placca|cassetta|idroscop|tavolett|porta ?rotol|mobile|scarico|bidet|disabil|ricamb|sedile wc|monoblocc|staff|fissagg|lampad|juta|ceramica vaso|fiori|piant|vetro', neg='db', libero='copri|lucid', giri=3)
ruolo('lettino', r'\blettin[oi]\b|\bculla', (45, 230), (100, 145), (60, 90), None, no=r'materass|coprimater|lenzuol|paracolp|giostrin|viaggio|piumin|spiaggia|prendisol|massaggi|biancheria|trapunt|gonn|set|lampad|corredo|montessor|cuscin|sdraio|sponda|cassettone', neg='ijkbdgom')
ruolo('dondolo', r'(poltron|sedia).*(dondol|allatt)|dondol.*(poltron|sedia)|poang', (70, 300), (52, 100), (60, 110), (70, 118), no=r'bambin|cuscin|poggiapied$|amaca|sospes|ufficio|telaio|sgabell|metallo', neg='ijkbdgom', bene=r'teddy|boucl|legno|beige')
ruolo('tavolinoP', r'tavolin', (10, 85), (26, 48), None, (38, 64), no=r'bambin|scrivani|trucco|ruote|vassoi|sedi|computer|gaming|rettang|\bset\b|metall|vetro|regolabil|a c\b|ricarica|presa|multipres', neg='dijkbgom', bene=r'tond|rotond|contenitor')
ruolo('fasciatoio', r'fasciatoi', (30, 210), (45, 125), (38, 80), (78, 110), no=r'materassin|telo|coprifasc|fodera|cuscin|tappetin|borsa|da viaggio|estensione|ripiano per|cestin|contenitor', neg='ijkbdgom')
ruolo('libriK', r'(librer|mensol|scaffal|portalibr).*(frontal|montessor|bambin|kids|libri)|flisat mensola|libreria.*(nuvol|casett|bit)', (9, 95), (45, 125), (7, 38), None, no=r'scrivani|metall|angol|adulti|scala|ufficio|ruote|portagioch|giocattol|lavagn|letto|cucina', neg='idgkbjmo', bene=r'legno|montessor|frontal')
ruolo('pioli', r'appendiab|attaccapann|\bganci', (4, 45), (28, 125), (2, 30), None, no=r'da terra|stand|ruote|porta\b|scarpier|armadio|ingresso con|panca|grucc|cravatt|bagno|asciugaman|adesiv|acciaio|ferro|metall|per tend|confezione|doccia|albero|da appendere alla|magnetic|cucina|bicicl|specchi|scrivani|uncin|sottopens|quadri|ventosa', neg='dijkbgom', bene=r'legno|bambin|kids|montagn|nuvol|animal', giri=3)
ruolo('casetta', r'lett.*(casett|capann|montessor|bambin|estensibil|allungabil)|casett.*lett|sniglar.*letto', (55, 310), (140, 212), (72, 148), None, no=r'materass|lenzuol|castello|soppalco|biancheria|piumin|lettino|culla|ricamb|sponda|barriera|copri|tenda|parure|auto\b|macchin|contenitore per|cassetto per|divano|lampad|cuscin|armadi|scrivani|ponte|cassettiera', neg='idkbjgom', bene=r'casett|legno|pino')
ruolo('tavoloK', r'tavol[oi].{0,40}(bambin|kids|attivit|infanz|nuvol)|(bambin|kids).*tavol', (18, 90), (45, 85), None, (38, 56), no=r'sedia e|con 2 sed|sedie|sgabell|trucco|da pranzo|sabbia|lavagna|scrivani|calciobal|ping|lampad|lenzuol|tappet|comodin|salotto', neg='idkbjgom', bene=r'legno|tond|nuvol')
ruolo('fungo', r'(sgabell|pouf|seggiolin|sediolin|sedi[ae]|poggiapied).*(bambin|kids|fungo|infanz|mammut|animal)|sgabellin|flisat sgab|(bambin|kids).*(sgabell|pouf|sedi[ae])|pouf.*(tond|o3\d|o4\d)', (7, 55), (22, 48), None, (20, 52), no=r'alta|scrivania|girevol|tavol|\bauto|trucco|contenitore giochi|toeletta|wc|vasin|ufficio|pranzo|lettura|sacco|peluche|consolle|specchio|bagno|contenitor', neg='idkbjgom', q='n2', bene=r'fungo|legno|teddy|fiore|boucl')
ruolo('giochi', r'(mobile|scaffal|contenitor|librer|portagioch|organizz|struttura).*(gioc|giocattol|bambin|kids)|trofast|portagioch', (25, 150), (55, 125), (24, 48), (45, 105), no=r'tavol|sedia|cucina|scrivani|tappet|letto|metall|lavagn|plastic|lampad|sacco|cest[oa]|rete|baule|cassetta|coperchio|inserto|guid|trofast contenitore', neg='idkbjgom')
ruolo('singolo', r'\blett[oi]\b.*(singol|90 ?x ?(190|200)|cassett|contenitor|estraibil)|divano letto.*legno', (80, 290), (186, 216), (84, 110), None, no=r'materass|lenzuol|castello|soppalco|piumin|matrimonial|160|140|180|copri|parure|sponda|comodin|rete\b|ponte|armadio|scrivania|casett|bambin.*auto|angolar|pouf|poltrona', neg='midkbjgo')
ruolo('libreriaB', r'libreri|scaffal', (25, 135), (52, 108), (20, 42), (80, 135), no=r'metall|angol|scala|ufficio|a muro|ferro|acciaio|garage|cantina|bagno|cucina|divisori|scrivania|ganci|pensil|ruote|scarp', neg='dmijkbgo', bene=r'bambin|bianc|legno')
ruolo('nuvola', r'(lampad|plafonier|sospension|paralum).*(nuvol|bambin|mongolfier|stell[ae]|luna|palloncin|conigli|arcobalen)|gullsudare|regolit|(nuvol|luna).*lampad', (6, 90), (28, 78), None, no=r'da tavolo|da terra|notturna|proiettor|parete|applique|comodino|natale|lava|ricarica|catena|esterno|luci|adesiv|ricamb|ventilator', neg='iljkbdo', bene=r'nuvol|carta|legno', giri=2)
ruolo('poltrona', r'poltron|poltroncin', (65, 195), (55, 88), (55, 92), (66, 108), no=r'ufficio|girevol|letto|dondol|bambin|gaming|scrivania|relax|reclin|massag|divano|\bset\b|ruote|sacco|cuscin|pouf$|da pranzo|sospes|fodera|regolabil|2 sedie', neg='dmijkbgo', q='n2')
ruolo('scaffaleG', r'libreri|scaffal|kallax|cub[oi]', (45, 190), (60, 125), (23, 46), (112, 176), no=r'metall|angol|scala|ufficio|a muro|ferro|acciaio|garage|cantina|bagno|cucina|scrivania|ganci|pensil|ruote|scarp|interna|inserto', neg='dmijkbgo', giri=2)
ruolo('pancaI', r'\bpanc(?:a|hetta)\b.*(contenitor|ingress|scarp|cuscin|ripian|ceste)|(contenitor|scarpier).*panc|panca', (28, 140), (75, 112), (26, 46), (38, 62), no=r'addomin|pesi|letto|tavolo|appendiab|bambin|angolar|picnic|schienale|metall', neg='dijkbgom')
ruolo('tenda_gioco', r'(teepee|tepee|\btipi\b|tend[ae].*(gioc|indian|bambin)|casetta.*(gioc|bambin))', (12, 110), (55, 150), None, None, no=r'campegg|oscurant|filtrant|finestra|lampad|calza|gatto|velo|pop|luci', libero='blu\\b', giri=2, neg='idkbjgo')
ruolo('sabbia', r'tavol.*(multiattiv|sabbia|attivit|sensorial|montessor|bambin|gioco|infanz)|flisat tavolo|vasca.*sensorial', (25, 130), (55, 125), None, (38, 62), no=r'trucco|da pranzo|calciobal|ping|lampad|salotto|biliard|sgabell|comodin', neg='idkbjgo', bene=r'legno|contenitor|vasch')
ruolo('lavagna', r'lavagn|cavallett', (9, 110), (30, 125), None, None, no=r'pennarell|gess[oi]\b|lettere|cancellin|magnet[ie] |sughero|adesiv|ufficio|vernice|inserto|con anta|decorazion|piatt|marker|kallax|trofast|specchio|mittback|mittzon|pittore|arazzo|quadri (?!.*lavagna)|accessori per|macchin|foto', neg='idkbgo', libero='ner[oa]\\b|metallo nero')
ruolo('basso', r'(scaffal|librer|madi[ae]|credenz|mobile basso|sideboard|contenitor).*|kallax', (50, 260), (100, 165), (28, 45), (55, 90), no=r'alta|cucina|bagno|scarpier|\btv\b|pensil|angolar|vetrin|metall|ferro|letto|scrivani|panca|ufficio|lavabo|sospes|interna|inserto|scatol', neg='dmijkbgo')

def q_per(r, v, serve=None):
    """quanti pezzi ne servono"""
    k = serve or r.get('q')
    if not k: return 1
    if k == 't2': return 1 if re.search(r'2 (?:teli|tende|pezzi)|coppia|paio|set di 2', v['n'].lower()) else 2
    n = int(k[1:])
    if k[0] == 'n':
        m = re.search(r'\b(?:set|coppia|pack|pacco|confezione)?\s*(?:di|da)?\s*(\d)\s+(?:sedi|poltron|comodin|lampad|abat|sgabell|pouf|sediol|piantan|pezzi)', v['n'].lower()) or re.search(r'set (?:di|da)? ?(\d)\b', v['n'].lower()); z = 2 if 'coppia' in v['n'].lower() else int(m[1]) if m else 1
        return max(1, math.ceil(n / z))
    L = lati(v, r)[0] or n; return max(1, int(n / L + .12))
def lati(v, r=None):
    """misure con il lato lungo per primo"""
    a, b, h = v['d']
    if r and r['ritto'] and not (h and a and h > a and (not b or h > b)):
        x = sorted((x for x in v['d'] if x), reverse=True) + [None] * 3; return [x[1], x[2], x[0]]
    return [max(a, b), min(a, b), h] if a and b else [a or b, None, h]
def va(r, v, testo=''):
    """il prodotto rispetta tutto? None se si', altrimenti il perche'"""
    if not v: return 'sparito'
    if not v['ok']: return 'non disponibile'
    t = semplice(v['n'] + ' ' + testo)
    if not r['si'].search(t): return 'non e\' la cosa giusta'
    m = r['no'].search(t + ' ' + v['a'])
    if m: return 'parola ' + m.group()
    z = 1; k = re.search(r'set (?:di|da)? ?(\d)\b|\b(\d) (?:sedi|poltron|comodin|sgabell|pouf)', t)
    if r.get('q') and r['q'][0] == 'n' and k: z = int(k[1] or k[2])
    if not r['pz'][0] <= v['p'] / z <= r['pz'][1]: return f"prezzo {v['p']:g}"
    if r['tondo'] and v['d'][0] and v['d'][1] and min(abs(v['d'][0] - x) for x in v['d'][1:] if x) > 3: return 'non e\' tondo'
    for k, x in zip('LPH', lati(v, r)):
        if r[k] and x is None and k != 'P': return 'manca ' + k
        if r[k] and x and not r[k][0] <= x <= r[k][1]: return f'{k} {x:g}'
    return None
def voto(r, t, d=None, nostre=None, p=None):
    """quanto piace: parole giuste, misure vicine alle nostre, prezzo"""
    s = sum(w for k, w in BENE.items() if re.search(k, t)) + (3 if r['bene'] and re.search(r['bene'], t) else 0)
    if d and nostre:
        for a, b in zip(d, nostre):
            if a and b: s += 2.5 * max(0, 1 - abs(math.log(a / b)) / .5)
    if p: s += 2 * (r['pz'][1] - p) / (r['pz'][1] - r['pz'][0])
    return round(s, 2)
IK = dict(divano='divano 3 posti|divano 2 posti', orsetto='poltrona', tavolini='tavolino rotondo|set tavolini', tv='mobile tv', tappetoL='tappeto 200x300|tappeto 160x230', tappetoM='tappeto 133x195|tappeto 120x180',
    tondoG='tappeto rotondo', tondoP='tappeto rotondo bambini|tappeto rotondo', passatoia='passatoia', piantana='lampada da terra', cartaG='paralume carta|lampada a sospensione bambù', bambu='lampada a sospensione bambù|paralume rattan', mensola='mensola',
    tenda='tende 2 teli|tenda 145x300|tende sottili', tendaC='tende 2 teli|tende sottili', cucina='cucina completa', colonna='mobile alto con ante|armadio multiuso', panca='panca', tavoloT='tavolo rotondo', sedie='sedia legno|sedia', credenza='credenza|buffet', credenzina='mobile con ante|credenza', letto='struttura letto matrimoniale 160x200',
    comodino='comodino', armadio='guardaroba', lampadina='lampada da tavolo', libreria='libreria', libreriaA='libreria', scrivaniaL='scrivania 160|scrivania 140', scrivaniaM='scrivania 140|scrivania 120', scrivaniaK='scrivania bambini|scrivania', girevole='sedia da ufficio', girevoleK='sedia scrivania bambini|sedia girevole',
    cassettiera='cassettiera|cassettiera con rotelle', cuboB='kallax|libreria bassa', quadri='mensola per quadri', forziere='panca contenitore|baule', lavabo='mobile per lavabo 100|mobile lavabo', lavabino='mobile lavabo piccolo', specchioT='specchio rotondo', sgabello='sgabello legno|sgabello bagno', tappBagno='tappeto per bagno',
    ovale='specchio ovale|specchio', lettino='lettino', dondolo='poltrona a dondolo', tavolinoP='tavolino', fasciatoio='fasciatoio', libriK='mensola libri bambini|mensola per quadri', pioli='attaccapanni da parete|ganci bambini', casetta='letto bambini allungabile|letto bambini', tavoloK='tavolo per bambini', fungo='sgabello bambini|sedia bambini',
    giochi='trofast|mobile giocattoli', singolo='letto con cassetti singolo|divano letto singolo', libreriaB='libreria bassa|kallax', nuvola='lampada a sospensione bambini|paralume', poltrona='poltrona', scaffaleG='kallax|scaffale', pancaI='panca contenitore|panca ingresso', tenda_gioco='tenda gioco', sabbia='tavolo per bambini|tavolo con sedie bambini', lavagna='lavagna bambini|lavagna bianca', basso='kallax|scaffale basso', testata='testiera')
def semplice(t): return ' '.join(re.sub(r"[-_/,()\"'.]", ' ', N.html.unescape(t).lower()).replace('à', 'a').replace('ù', 'u').replace('é', 'e').replace('è', 'e').replace('ø', 'o').replace('ö', 'o').replace('ä', 'a').replace('å', 'a').split())
def rosa(k, s, per=6):
    """i prodotti di un negozio che dal nome sembrano adatti, i migliori prima"""
    r = R[k]; T = []; L = []; visti = set()
    if s == 'i' and k in IK:                              # la ricerca di IKEA da' gia' prezzi e misure
        I = []
        for q in IK[k].split('|'): I += N.ikea_cerca(q)
        for u, n, p, d, colore in I:
            t = semplice(n + ' ' + colore)
            if not r['si'].search(t) or r['no'].search(t) or not r['pz'][0] <= p <= r['pz'][1] * (2 if r['q'] and r['q'][0] == 'n' else 1) or u in visti: continue
            if r['L'] and d and not any(r['L'][0] <= x <= r['L'][1] for x in d[:2]): continue
            visti.add(u); T.append((-voto(r, t, None, None, p), u, t + ' ' + colore))
        T.sort(); visti = {}
        for _, u, t in T:                                 # al massimo due colori o misure della stessa serie
            g = t.split()[0]; visti[g] = visti.get(g, 0) + 1
            if visti[g] <= 2: L.append((u, t))
        return L[:per * r['giri']]
    for u, t in N.indice(s):
        if r['si'].search(t) and not r['no'].search(t):
            if s == 'm' and va(r, N._memo['m+'][u], t): continue      # di Mondo Convenienza si sa gia' tutto
            m = re.search(r'\b(\d{2,3}) ?x ?(\d{2,3})\b', t); d = [float(m[1]), float(m[2])] if m else []; o = re.search(r'\bo ?(\d{2,3})\b|\b(\d{2,3}) ?cm\b', t)
            if not d and o: d = [float(o[1] or o[2])]
            fuori = (0 if r['L'][0] * .9 <= max(d) <= r['L'][1] * 1.1 else 1) if d and r['L'] else .3; T.append((-voto(r, t) + 6 * fuori, u, t))
    for _, u, t in sorted(T):
        g = t if r['ritto'] else re.sub(r'\d+', '#', t)[:42]
        if g in visti: continue                           # stesso modello in un altro colore o misura
        visti.add(g); L.append((u, t))
    return L[:per * r['giri']]
def candidati(k, nostre=None, per=6, negozi=None, scheda=N.scheda, taglie=N.taglie, log=None):
    """i prodotti adatti a un ruolo, i migliori prima. scheda e taglie: per usare una memoria"""
    r = R[k]; C = []
    for s in negozi or r['neg']:
        try:
            for u, t in rosa(k, s, per):
                V = taglie(u) if s == 't' else [N._memo['m+'][u]] if s == 'm' else [scheda(u)]
                for v in V:
                    w = va(r, v, t)
                    if w is None: C.append((voto(r, (t + ' ' + v['a']).lower(), lati(v, r), nostre, v['p']), v))
                    elif log: log(f'  no {k} {w}: {u[-70:]}')
        except N.Muto as e: log and log(str(e))
    C.sort(key=lambda x: -x[0]); return C

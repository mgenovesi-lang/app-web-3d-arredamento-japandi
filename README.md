# app-web-3d-arredamento-japandi

Tour 3D di una casa con studio professionale, arredata in stile japandi con dettagli nerd. Si gira trascinando per guardarsi intorno e toccando il pavimento per camminare; dalla pianta si salta da una stanza all'altra, con luce di giorno o di sera.

- **Realistica o kawaii**: un pulsante cambia tutta la casa restando nello stesso punto. La versione kawaii sembra un videogioco accogliente: luce calda, forme cicciotte, legno color miele, tende a quadretti e cuscini a margherita. L'app ricorda la scelta; un link che finisce con `-kawaii` (per esempio `#salotto-kawaii`) si apre direttamente così.
- **Casetta** (solo in kawaii): ogni stanza vista da fuori, come una casetta in miniatura. Si gira scorrendo, si ingrandisce pizzicando, con le frecce si passa alla stanza dopo e con *Entra* ci si ritrova dentro. Il link che finisce con `-casetta` (per esempio `#camera-casetta`) la apre subito.
- **Mobili** (solo in realistica): si tocca un mobile e si apre la scheda di uno vero, simile e a basso costo, con foto, prezzo, misure, materiali, codice, spedizione e link al negozio. Per ogni mobile ci sono **cinque scelte**, da Mondo Convenienza, Deghi, IKEA, SKLUM, Beliani, Miliboo, SONGMICS, Lampade.it e benuta; in basso si legge quanto costa la stanza e si apre la lista completa. **La lista si aggiorna da sola ogni mattina**: prezzi nuovi, e se un mobile è esaurito, fuori produzione o diventato caro entra al suo posto uno simile. Il link che finisce con `-mobili` (per esempio `#salotto-mobili`) la apre subito. Ogni scheda dice quando il prezzo è stato controllato; le foto si caricano dai siti dei negozi.
- **Tour**: la casa si visita da sola, con didascalie, pausa, avanti e indietro. Il link che finisce con `#tour` lo fa partire subito.
- **La cameretta cresce**: nella stanza della neonata un cursore la mostra a 0, 3 e 6 anni. Si può aprire direttamente con `#neonata`, `#neonata-3` o `#neonata-6`.

## Aprire l'app

Online: https://mgenovesi-lang.github.io/app-web-3d-arredamento-japandi/ (GitHub Pages, si aggiorna a ogni push su `main`).

Sul proprio computer: è un sito statico, senza niente da compilare. Serve un piccolo server locale, perché i file non si caricano aprendo `index.html` con un doppio clic:

```
python3 -m http.server 8000
```

Poi si apre http://localhost:8000. Serve un browser con WebGL 2.

- `index.html`, `app.js`: pagina e visualizzatore
- `geo.json`: geometria semplificata della casa, per camminare; `geo-3.json` e `geo-6.json` sono la cameretta a 3 e 6 anni
- `mobili.json`: i mobili veri, dove stanno nella casa e da quali punti si vedono
- `plan.webp`: pianta vista dall'alto, con `plan-3.webp` e `plan-6.webp` per il riquadro della cameretta; `plan-k*.webp` sono le stesse in versione kawaii
- `t/`: le immagini dei 20 punti di vista, di giorno (`d-`) e di sera (`e-`); `d3-`, `e3-`, `d6-` ed `e6-` sono le viste in cui la cameretta è cambiata
- `k/`: le stesse immagini in versione kawaii
- `c/`: le casette, una per stanza e per lato (da 0 a 3), di giorno (`d-`) e di sera (`e-`)

## Rigenerare le immagini

`sorgenti/` contiene gli script che costruiscono la scena in Blender e producono le immagini. Servono Python 3.13 e i pacchetti in `sorgenti/requirements.txt` (`pip install -r requirements.txt --extra-index-url https://download.blender.org/pypi/`). Modelli, texture e cielo vengono da [Poly Haven](https://polyhaven.com) (CC0) e non sono nel repository: li scarica `dl.py`, circa 900 MB.

```
cd sorgenti
python dl.py                                  # modelli e texture
python art.py && python art2.py && python art3.py && python art4.py && python art5.py   # quadri, poster, ricami e disegni kawaii (servono i font Inter e DejaVu)
cd house
python paesaggio.py                           # quello che si vede dalle finestre, dal terzo piano
python scene.py                               # costruisce la scena
python exportgeo.py                           # geometria per camminare
python batch.py se1 se2                       # rendering dei punti indicati (2-3 minuti l'uno su 4 core)
python varianti.py                            # la cameretta a 3 e 6 anni, dopo bi1, di1, co1, co2 e co3
cd ..
python tiles.py watch                         # prepara le immagini, finisce quando ci sono tutti i punti
python gains.py && python pack.py             # allinea le luci e copia tutto nell'app
(cd house && python casetta.py) && python casette.py   # le casette, solo con STILE=kawaii
```

- Lo stile si sceglie con la variabile `STILE`: `kawaii` (predefinito) oppure `foto` per quello realistico. Ogni stile vuole la sua cartella `CASA_LAVORO`; `assets` e `art` possono essere collegamenti alla stessa cartella. I colori e i tessuti della versione kawaii sono in `house/stile.py`, gli oggetti tondi in `house/cozy.py`, le tinte delle pareti e i contorni delle casette in `house/contorni.py`; la luce del giorno e della sera si regola con `GK`, in `tiles.py`. `pack.py` va lanciato per primo con `STILE=foto`, perché la geometria per camminare è una sola.
- Gli arredi sono in `house/rooms.py`, una funzione per stanza (macchina da ricamo, iMac e mobili della neonata in `house/nuovi.py`, personaggi kawaii e mobili per i 3 e 6 anni in `house/kawaii.py`); muri, porte e finestre in `house/shell.py`; i punti di vista in `house/nodes.py` e in cima ad `app.js`. Le tappe del tour sono in `TOUR`, in `app.js`.
- Il volume degli oggetti viene da due cose: gli spessori dei modelli (cornici in `pic`, stoffe imbottite in `imbottito`, tappeti in `rug`, mensole in `shelf`) e le ombre di contatto, che `render.ombre` calcola in alta definizione e `tiles.py` applica; la loro forza è in `OMB`, in `tiles.py`.
- Per provare in fretta: `house/anteprima.py` fa una vista singola, `house/controllo.py` cerca oggetti sospesi o compenetrati.
- I mobili veri sono in `mobili/`. `casa.py` dice dove stanno nella casa e di che tipo sono; `cerca.py` dice, per ogni tipo, che cosa cercare, fra quali misure e fino a che prezzo; `negozi.py` sa leggere i siti dei negozi; `listino.json` tiene i prodotti, le cinque scelte di ogni mobile e le riserve. Dopo una modifica a `casa.py`, `cd mobili && STILE=foto python genera.py` riscrive `mobili.json` (servono `geo*.npz` e `walls.json` in `CASA_LAVORO`).
- L'aggiornamento è `mobili/aggiorna.py` (solo Python, nessun pacchetto) e lo lancia GitHub ogni giorno con `.github/workflows/listino.yml`; si può avviare anche a mano dalla scheda Actions, oppure da qui con `python aggiorna.py --prova`, che non cambia niente. Chi è esaurito lascia il posto alla prima riserva e lo riprende quando torna; chi sparisce esce, e quando le riserve scarseggiano se ne cercano di nuove. Se un negozio non risponde resta tutto com'è. `python test/lista.py` prova tutti questi casi senza rete.
- Per la pianta: `house/planrender.py`, poi `planimg.py` e `planpost.py`.
- Con la variabile `CASA_LAVORO` si sceglie un'altra cartella per i file pesanti.
- Le prove sono in `sorgenti/test/` e usano Playwright, per esempio `node e2e.js st1 '#studio' sedute`, `node stile.js uno` e `node stile.js due` (realistica e kawaii), `node casetta.js uno` e `node casetta.js due` (casette), `node mobili.js uno`, `due`, `tre`, `quattro` e `cinque` (mobili veri), `node eta.js` (cursore) e `node tour.js tutto` (tour completo).

Le misure vengono da una planimetria in scala 1:200: vanno verificate sul posto prima di ordinare gli arredi.

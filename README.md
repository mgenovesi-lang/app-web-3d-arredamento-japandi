# app-web-3d-arredamento-japandi

Tour 3D fotorealistico di una casa con studio professionale, arredata in stile japandi con dettagli nerd. Si gira trascinando per guardarsi intorno e toccando il pavimento per camminare; dalla pianta si salta da una stanza all'altra, con luce di giorno o di sera.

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
- `plan.webp`: pianta vista dall'alto, con `plan-3.webp` e `plan-6.webp` per il riquadro della cameretta
- `t/`: le immagini dei 20 punti di vista, di giorno (`d-`) e di sera (`e-`); `d3-`, `e3-`, `d6-` ed `e6-` sono le viste in cui la cameretta è cambiata

## Rigenerare le immagini

`sorgenti/` contiene gli script che costruiscono la scena in Blender e producono le immagini. Servono Python 3.13 e i pacchetti in `sorgenti/requirements.txt` (`pip install -r requirements.txt --extra-index-url https://download.blender.org/pypi/`). Modelli, texture e panorama vengono da [Poly Haven](https://polyhaven.com) (CC0) e non sono nel repository: li scarica `dl.py`, circa 900 MB.

```
cd sorgenti
python dl.py                                  # modelli e texture
python art.py && python art2.py && python art3.py && python art4.py && python art5.py   # quadri, poster, ricami e disegni kawaii (servono i font Inter e DejaVu)
cd house
python scene.py                               # costruisce la scena
python exportgeo.py                           # geometria per camminare
python batch.py se1 se2                       # rendering dei punti indicati (2-3 minuti l'uno su 4 core)
python varianti.py                            # la cameretta a 3 e 6 anni, dopo bi1, di1, co1, co2 e co3
cd ..
python tiles.py watch                         # prepara le immagini, finisce quando ci sono tutti i punti
python gains.py && python pack.py             # allinea le luci e copia tutto nell'app
```

- Gli arredi sono in `house/rooms.py`, una funzione per stanza (macchina da ricamo, iMac e mobili della neonata in `house/nuovi.py`, personaggi kawaii e mobili per i 3 e 6 anni in `house/kawaii.py`); muri, porte e finestre in `house/shell.py`; i punti di vista in `house/nodes.py` e in cima ad `app.js`. Le tappe del tour sono in `TOUR`, in `app.js`.
- Per la pianta: `house/planrender.py`, poi `planimg.py` e `planpost.py`.
- Con la variabile `CASA_LAVORO` si sceglie un'altra cartella per i file pesanti.
- Le prove sono in `sorgenti/test/` e usano Playwright, per esempio `node e2e.js st1 '#studio' sedute`, `node eta.js` (cursore) e `node tour.js tutto` (tour completo).

Le misure vengono da una planimetria in scala 1:200: vanno verificate sul posto prima di ordinare gli arredi.

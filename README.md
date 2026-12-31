# app-web-3d-arredamento-japandi

Tour 3D fotorealistico di una casa con studio professionale, arredata in stile japandi con dettagli nerd. Si gira trascinando per guardarsi intorno e toccando il pavimento per camminare; dalla pianta si salta da una stanza all'altra, con luce di giorno o di sera.

## Aprire l'app

Online: https://mgenovesi-lang.github.io/app-web-3d-arredamento-japandi/ (GitHub Pages, si aggiorna a ogni push su `main`).

Sul proprio computer: è un sito statico, senza niente da compilare. Serve un piccolo server locale, perché i file non si caricano aprendo `index.html` con un doppio clic:

```
python3 -m http.server 8000
```

Poi si apre http://localhost:8000. Serve un browser con WebGL 2.

- `index.html`, `app.js`: pagina e visualizzatore
- `geo.json`: geometria semplificata della casa, per camminare
- `plan.webp`: pianta vista dall'alto
- `t/`: le immagini dei 20 punti di vista, di giorno (`d-`) e di sera (`e-`)

## Rigenerare le immagini

`sorgenti/` contiene gli script che costruiscono la scena in Blender e producono le immagini. Servono Python 3.13 e i pacchetti in `sorgenti/requirements.txt` (`pip install -r requirements.txt --extra-index-url https://download.blender.org/pypi/`). Modelli, texture e panorama vengono da [Poly Haven](https://polyhaven.com) (CC0) e non sono nel repository: li scarica `dl.py`, circa 900 MB.

```
cd sorgenti
python dl.py                                  # modelli e texture
python art.py && python art2.py && python art3.py && python art4.py   # quadri, poster e ricami (servono i font Inter e DejaVu)
cd house
python scene.py                               # costruisce la scena
python exportgeo.py                           # geometria per camminare
python batch.py se1 se2                       # rendering dei punti indicati (2-3 minuti l'uno su 4 core)
cd ..
python tiles.py watch                         # prepara le immagini, finisce quando ci sono tutti i punti
python gains.py && python pack.py             # allinea le luci e copia tutto nell'app
```

- Gli arredi sono in `house/rooms.py`, una funzione per stanza (macchina da ricamo, iMac e mobili della neonata in `house/nuovi.py`); muri, porte e finestre in `house/shell.py`; i punti di vista in `house/nodes.py` e in cima ad `app.js`.
- Per la pianta: `house/planrender.py`, poi `planimg.py` e `planpost.py`.
- Con la variabile `CASA_LAVORO` si sceglie un'altra cartella per i file pesanti.
- Le prove sono in `sorgenti/test/` e usano Playwright, per esempio `node e2e.js st1 '#studio' sedute`.

Le misure vengono da una planimetria in scala 1:200: vanno verificate sul posto prima di ordinare gli arredi.

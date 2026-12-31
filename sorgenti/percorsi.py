"""cartelle usate dagli script
S: cartella di lavoro (modelli scaricati, scena, rendering); si cambia con la variabile CASA_LAVORO
O: la web app, cioe' la radice del repository
H: gli script della scena 3D
KAW: stile delle immagini, dalla variabile STILE (kawaii, oppure foto per quello realistico); T la cartella delle immagini nell'app, PK l'inizio del nome delle piante
ogni stile vuole la sua cartella di lavoro: assets/ e art/ possono essere collegamenti alla stessa cartella"""
import os
_q=os.path.dirname(os.path.abspath(__file__))
S=os.path.join(os.environ.get('CASA_LAVORO') or _q,''); O=os.path.join(os.path.dirname(_q),''); H=os.path.join(_q,'house')
KAW=os.environ.get('STILE','kawaii')!='foto'; T=O+('k/' if KAW else 't/'); PK='plan-k' if KAW else 'plan'
for _d in ('art','exr','out','tiles'): os.makedirs(S+_d,exist_ok=True)

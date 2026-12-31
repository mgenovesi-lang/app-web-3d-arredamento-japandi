"""copia nell'app le immagini, la pianta la fa planpost.py; geometria una sola (stile realistico), luci di passaggio per ogni stile (g e gk in geo.json)"""
import os,glob,shutil,json; from PIL import Image
from percorsi import S,O,T,KAW; os.makedirs(T,exist_ok=True); F=['px','nx','py','ny','pz','nz']; n=0
for m in ('d','e','d3','e3','d6','e6'):   # 3 e 6: la cameretta fra qualche anno (solo le facce che cambiano)
    for p in glob.glob(S+f'tiles/lo-{m}-*-n?.png'):
        k,f0=os.path.basename(p)[len(f'lo-{m}-'):-4].split('-')
        if f0!='nx' or not os.path.exists(S+f'exr/f{m[1:]}_{k}.tiled'): continue
        o=T+f'lo-{m}-{k}.webp'; ha=[f for f in F if os.path.exists(S+f'tiles/{m}-{k}-{f}.webp')]
        if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(p):
            s=Image.new('RGB',(1536,256)); [s.paste(Image.open(S+f'tiles/lo-{m if f in ha else m[0]}-{k}-{f}.png'),(i*256,0)) for i,f in enumerate(F)]; s.save(o,quality=82,method=6); [shutil.copy(S+f'tiles/{m}-{k}-{f}.webp',T+f'{m}-{k}-{f}.webp') for f in ha]
        n+=1
j=json.load(open(S+'geo.json')); v=json.load(open(O+'geo.json')) if os.path.exists(O+'geo.json') else {}
if KAW: v['gk']=j['g']
else:
    j['gk']=v.get('gk',{}); v=j
    for q in ('geo-3.json','geo-6.json'): shutil.copy(S+q,O+q)
json.dump(v,open(O+'geo.json','w'),separators=(',',':')); print('node-modes',n,'MB',round(sum(os.path.getsize(f) for f in glob.glob(T+'*'))/1e6,1))

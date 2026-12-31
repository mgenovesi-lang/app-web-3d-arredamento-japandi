import os,glob,shutil; from PIL import Image
from percorsi import S,O; F=['px','nx','py','ny','pz','nz']; n=0
for m in ('d','e','d3','e3','d6','e6'):   # 3 e 6: la cameretta fra qualche anno (solo le facce che cambiano)
    for p in glob.glob(S+f'tiles/lo-{m}-*-n?.png'):
        k,f0=os.path.basename(p)[len(f'lo-{m}-'):-4].split('-')
        if f0!='nx' or not os.path.exists(S+f'exr/f{m[1:]}_{k}.tiled'): continue
        o=O+f't/lo-{m}-{k}.webp'; ha=[f for f in F if os.path.exists(S+f'tiles/{m}-{k}-{f}.webp')]
        if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(p):
            s=Image.new('RGB',(1536,256)); [s.paste(Image.open(S+f'tiles/lo-{m if f in ha else m[0]}-{k}-{f}.png'),(i*256,0)) for i,f in enumerate(F)]; s.save(o,quality=82,method=6); [shutil.copy(S+f'tiles/{m}-{k}-{f}.webp',O+f't/{m}-{k}-{f}.webp') for f in ha]
        n+=1
for q in ('geo-3.json','geo-6.json'): shutil.copy(S+q,O+q)
shutil.copy(S+'geo.json',O+'geo.json'); print('node-modes',n,'MB',round(sum(os.path.getsize(f) for f in glob.glob(O+'t/*'))/1e6,1))

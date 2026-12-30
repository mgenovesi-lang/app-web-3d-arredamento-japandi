import os,glob,shutil; from PIL import Image
from percorsi import S,O; F=['px','nx','py','ny','pz','nz']; n=0
for m in 'de':
    for p in glob.glob(S+f'tiles/lo-{m}-*-nz.png'):
        k=os.path.basename(p)[5:-7]; o=O+f't/lo-{m}-{k}.webp'
        if not os.path.exists(S+f'exr/f_{k}.tiled'): continue
        if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(p):
            s=Image.new('RGB',(1536,256)); [s.paste(Image.open(S+f'tiles/lo-{m}-{k}-{f}.png'),(i*256,0)) for i,f in enumerate(F)]; s.save(o,quality=82,method=6); [shutil.copy(S+f'tiles/{m}-{k}-{f}.webp',O+f't/{m}-{k}-{f}.webp') for f in F]
        n+=1
shutil.copy(S+'geo.json',O+'geo.json'); print('node-modes',n,'MB',round(sum(os.path.getsize(f) for f in glob.glob(O+'t/*'))/1e6,1))

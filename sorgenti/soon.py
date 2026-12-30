import re,os,sys; import percorsi; sys.path.insert(0,percorsi.H)
O=percorsi.O; s=open(O+'app.js').read(); import nodes
m=[n for n in nodes.N if not all(os.path.exists(O+f't/{k}-{n}.webp') for k in ('lo-d','lo-e','d-%s-nz'%n)) ] if 0 else [n for n in nodes.N if not os.path.exists(O+f't/lo-e-{n}.webp')]
s=re.sub(r"const SOON = new Set\(\[.*?\]\)","const SOON = new Set(%s)"%m,s); open(O+'app.js','w').write(s); print('mancano',m)

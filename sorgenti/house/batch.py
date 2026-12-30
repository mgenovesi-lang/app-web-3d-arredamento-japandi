"""rendering definitivo dei punti di vista: python batch.py se1 se2 ... (senza nomi: tutti quelli mancanti)"""
import sys; sys.path.insert(0,'.')
import render,pano,time,os; from lib import *; import nodes
bpy.ops.wm.open_mainfile(filepath=B+'house.blend')
import fixglass; fixglass.fix()
HERO='st1 bi1 ca2 sa1 cu2 ba1 at1 se2 se4 co3'.split()   # le viste principali, a definizione piu' alta
for n in sys.argv[1:] or list(nodes.N):
    if os.path.exists(B+f'exr/f_{n}.done') or os.path.exists(B+f'exr/f_{n}.tiled'): continue
    x,y,r,_=nodes.N[n]; h=n in HERO; pano.go('f_'+n,x,y,r,WA=1536,SA=12 if h else 10,N=2048 if h else 1536,SB=3 if h else 2); open(B+f'exr/f_{n}.done','w').write('1')

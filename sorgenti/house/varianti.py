"""la cameretta a 3 e 6 anni vista dai vari punti: bi1 per intero, dal corridoio solo cio' che si vede attraverso la porta"""
import math,numpy as np
ETA=(3,6); PORTA=(2.54,3.95,4.70,0.0,2.12)   # x, y0, y1, z0, z1 dell'apertura
VEDE=('di1','co1','co2','co3')   # calcolato con: python varianti.py prova
FACES=dict(px=((1,0,0),(0,0,-1),(0,1,0)),nx=((-1,0,0),(0,0,1),(0,1,0)),py=((0,1,0),(1,0,0),(0,0,-1)),ny=((0,-1,0),(1,0,0),(0,0,1)),pz=((0,0,1),(1,0,0),(0,1,0)),nz=((0,0,-1),(-1,0,0),(0,1,0)))
def dentro(d,e,m=0.):
    """la direzione d dal punto e passa per la porta (allargata di m)?"""
    x,y0,y1,z0,z1=PORTA; t=(x-e[0])/np.where(np.abs(d[...,0])<1e-9,1e-9,d[...,0]); y=e[1]+t*d[...,1]; z=e[2]+t*d[...,2]; return (t>0)&(y>y0-m)&(y<y1+m)&(z>z0-m)&(z<z1+m)
def dirs(k,N,OV=0):
    f,r,u=[np.array(v,np.float64) for v in FACES[k]]; a=((np.arange(N)+.5)/N*2-1)*N/(N-2*OV); U,V=np.meshgrid(a,a); return f+U[...,None]*r-V[...,None]*u
def maschera(n,k,N):
    import nodes; return dentro(dirs(k,N),(*nodes.N[n][:2],1.5))
def riquadri(n):
    """(riquadro per la A, {faccia: riquadro}) in frazioni, con margine per il filtro"""
    import nodes; e=(*nodes.N[n][:2],1.5); W,H=768,384; th=-((np.arange(W)+.5)/W-.5)*2*math.pi+math.pi/2; ph=(.5-(np.arange(H)+.5)/H)*math.pi; T,Q=np.meshgrid(th,ph)
    def bb(M,p): 
        if not M.any(): return None
        r,c=np.where(M.any(1))[0],np.where(M.any(0))[0]; h,w=M.shape; return (max(0,c[0]/w-p),min(1,(c[-1]+1)/w+p),max(0,r[0]/h-p*(w/h if w>h else 1)),min(1,(r[-1]+1)/h+p*(w/h if w>h else 1)))
    qa=bb(dentro(np.stack([np.cos(Q)*np.cos(T),np.cos(Q)*np.sin(T),np.sin(Q)],-1),e),.012); qf={}
    for k in FACES:
        M=dentro(dirs(k,256,4),e)
        if M.any(): qf[k]=bb(M,.03)
    return qa,qf
if __name__=='__main__':
    import sys,os; sys.path.insert(0,'.')
    if sys.argv[1:]==['prova']:
        import bpy,nodes; from mathutils import Vector; from mathutils.bvhtree import BVHTree; from lib import B; g=np.load(B+'geo.npz'); T=BVHTree.FromPolygons(g['V'].tolist(),g['I'].tolist())
        for n,v in nodes.N.items():
            c=0; e=Vector((*v[:2],1.5))
            for y in np.linspace(3.97,4.68,15):
                for z in np.linspace(.05,2.05,15): d=Vector((2.47,y,z))-e; h=T.ray_cast(e,d.normalized(),d.length-.01); c+=h[0] is None
            if c and n!='bi1': print(n,c,riquadri(n))
        sys.exit()
    import render,pano,time; from lib import *; import nodes
    bpy.ops.wm.open_mainfile(filepath=B+'house.blend'); import fixglass; fixglass.fix()
    for e in ETA:
        for n in ('bi1',*VEDE):
            q=f'f{e}_{n}'
            if os.path.exists(B+f'exr/{q}.done') or os.path.exists(B+f'exr/{q}.tiled'): continue
            x,y,r,_=nodes.N[n]; r=[f'neo{e}' if k=='neonata' else k for k in r]; h=n in ('bi1','co3'); qa,qf=(None,{}) if n=='bi1' else riquadri(n)
            pano.go(q,x,y,r,WA=1536,SA=12,N=2048 if h else 1536,SB=3 if h else 2,faces=list(qf) or None,qa=qa,qf=qf); open(B+f'exr/{q}.done','w').write('1')

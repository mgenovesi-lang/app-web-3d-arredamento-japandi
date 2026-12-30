"""rapporto di esposizione/colore fra punti di vista collegati, misurato su superfici viste da entrambi"""
import json,re,sys,os,numpy as np,cv2; import percorsi; sys.path.insert(0,percorsi.H)
import bpy; from mathutils import Vector; from mathutils.bvhtree import BVHTree; import nodes
B=percorsi.S; g=np.load(B+'geo.npz'); V,I=g['V'],g['I']; T=BVHTree.FromPolygons(V.tolist(),I.tolist())
rg=np.random.default_rng(1); a,b,c=V[I[:,0]],V[I[:,1]],V[I[:,2]]; n=np.cross(b-a,c-a); ar=np.linalg.norm(n,axis=1)/2
FACES=dict(px=((1,0,0),(0,0,-1),(0,1,0)),nx=((-1,0,0),(0,0,1),(0,1,0)),py=((0,1,0),(1,0,0),(0,0,-1)),ny=((0,-1,0),(1,0,0),(0,0,1)),pz=((0,0,1),(1,0,0),(0,1,0)),nz=((0,0,-1),(-1,0,0),(0,1,0)))
L={}
def lo(m,k):
    if (m,k) not in L: L[m,k]={f:cv2.imread(B+f'tiles/lo-{m}-{k}-{f}.png')[...,::-1]/255. for f in FACES}
    return L[m,k]
def col(m,k,d):
    C=lo(m,k); o=np.zeros((len(d),3))
    for f,(ff,r,u) in FACES.items():
        z=d@np.array(ff,float); x=d@np.array(r,float)/np.maximum(z,1e-9); y=-(d@np.array(u,float))/np.maximum(z,1e-9); M=(z>0)&(abs(x)<=1)&(abs(y)<=1); o[M]=C[f][np.clip(((y[M]+1)*128).astype(int),0,255),np.clip(((x[M]+1)*128).astype(int),0,255)]
    return o
src=open(percorsi.O+'app.js').read(); ed=eval(re.search(r"const EDGES = (\[.*?\n\]);",src,re.S)[1]); R=json.load(open(B+'geo.json')).get('g',{})
for p,q,*_ in ed:
    if not all(os.path.exists(B+f'exr/f_{k}.tiled') for k in (p,q)): continue
    P,Q=[np.array([*nodes.N[k][:2],1.5]) for k in (p,q)]; cen=(a+b+c)/3; mid=(P+Q)/2; w=ar*(np.linalg.norm(cen-mid,axis=1)<4); w/=w.sum(); i=rg.choice(len(I),6000,p=w); u,v=rg.random((2,6000)); f=u+v>1; u[f],v[f]=1-u[f],1-v[f]; X=a[i]+(b[i]-a[i])*u[:,None]+(c[i]-a[i])*v[:,None]
    ok=[]
    for x in X:
        s=1
        for e in (P,Q):
            d=x-e; l=np.linalg.norm(d); h=T.ray_cast(Vector(e),Vector(d/l),l-.04); 
            if h[0] is not None: s=0; break
        ok.append(s)
    X=X[np.array(ok,bool)]
    if len(X)<60: print(p,q,'few',len(X)); continue
    r={}
    for m in 'de':
        A,C=col(m,p,X-P),col(m,q,X-Q); k=(A.max(1)<.97)&(C.max(1)<.97)&(A.min(1)>.04)&(C.min(1)>.04); r[m]=[round(float(t),3) for t in np.clip(np.exp(np.median(np.log(C[k]/A[k]),axis=0)),.45,2.2)]
    R[p+q]=r; print(p,q,len(X),r,flush=True)
j=json.load(open(B+'geo.json')); j['g']=R; json.dump(j,open(B+'geo.json','w'),separators=(',',':'))

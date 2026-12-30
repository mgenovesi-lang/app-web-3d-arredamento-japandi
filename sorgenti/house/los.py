import sys; sys.path.insert(0,'.')
import bpy,numpy as np,json,math; from mathutils import Vector; from mathutils.bvhtree import BVHTree; import nodes
from pathlib import Path
import os; sys.path.insert(1,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); from percorsi import S as B,O as APP; g=np.load(B+'geo.npz'); T=BVHTree.FromPolygons(g['V'].tolist(),g['I'].tolist())
def see(a,b):
    d=b-a; L=d.length; h=T.ray_cast(a,d.normalized(),L-.06); return h[0] is None
R={}
for n,v in nodes.N.items():
    e=Vector((v[0],v[1],1.5)); r=[]
    for m,w in nodes.N.items():
        if m==n: continue
        c=[Vector((w[0]+dx,w[1]+dy,.06)) for dx,dy in((0,0),(.12,0),(-.12,0),(0,.12),(0,-.12))]; k=sum(see(e,p) for p in c); D=(Vector(w[:2])-Vector(v[:2])).length
        if k>=3 and D<5.2: r.append(m)
    R[n]=r
print(json.dumps(R)); 
# clearance check at eye height along connections
import re
src=open(APP+'app.js').read(); ed=eval(re.search(r"const EDGES = (\[.*?\n\]);",src,re.S)[1])
def near(p): h=T.find_nearest(Vector((p[0],p[1],1.5))); return h[3]
for a,b,*w in ed:
    P=[nodes.N[a][:2],*w,nodes.N[b][:2]]
    for _ in range(3):
        if len(P)<3: break
        o=[P[0]]
        for i in range(len(P)-1):
            p,q=P[i],P[i+1]
            if i: o.append((p[0]*.75+q[0]*.25,p[1]*.75+q[1]*.25))
            if i<len(P)-2: o.append((p[0]*.25+q[0]*.75,p[1]*.25+q[1]*.75))
        P=o+[P[-1]]
    m=9; blk=False
    for p,q in zip(P,P[1:]):
        for t in np.linspace(0,1,25): m=min(m,near((p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)))
        for z in (.45,.9,1.5):
            d=Vector((q[0]-p[0],q[1]-p[1],0)); h=T.ray_cast(Vector((*p,z)),d.normalized(),d.length); blk=blk or (h[0] is not None and (z,[round(c,2) for c in h[0]]))
    print(a,b,'clear',round(m,2),'hit',blk)

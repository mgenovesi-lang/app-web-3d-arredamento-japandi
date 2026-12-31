import os; os.environ['GEO']='1'
import sys; sys.path.insert(0,'.')
import scene,math; from lib import *; import numpy as np, json, gzip, fast_simplification as fs
import shell
WL=[]; _w=shell.wall
def wall2(p0,p1,th,m,z1=3.2,ops=(),z0=0,name='wall'):
    L=math.hypot(p1[0]-p0[0],p1[1]-p0[1]); a=math.atan2(p1[1]-p0[1],p1[0]-p0[0]); M=STACK[-1]@Matrix.Translation((p0[0],p0[1],0))@Matrix.Rotation(a,4,'Z')
    def pl(t0,t1,y0=0,y1=th): return [[round(c,3) for c in (M@Vector((x,y,0)))[:2]] for x,y in ((t0,y0),(t1,y0),(t1,y1),(t0,y1))]
    t=0
    for (a0,a1,zb,zt) in sorted(ops):
        if a0>t: WL.append(('w',pl(t,a0)))
        if zb>0 or name=='w_south': WL.append(('f',pl(a0,a1)))
        t=a1
    if t<L: WL.append(('w',pl(t,L)))
    return _w(p0,p1,th,m,z1,ops,z0,name)
shell.wall=wall2
scene.make(); dg=bpy.context.evaluated_depsgraph_get()
SKIP=('pane','portal','i_','led')
V=[];I=[];K=[];log=[]
for o in bpy.context.scene.objects:
    if o.type!='MESH' or o.hide_render: continue
    mats=[m.name for m in o.data.materials if m]
    if any(m.startswith('gl') for m in mats) and len(mats)==1: continue
    me=o.evaluated_get(dg).data; me.calc_loop_triangles(); nt=len(me.loop_triangles)
    if not nt: continue
    M=np.array(o.matrix_world); v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]
    t=np.empty(nt*3,np.int32); me.loop_triangles.foreach_get('vertices',t); t=t.reshape(-1,3)
    if o.name.split('.')[0]=='bk':
        L=np.array(o.bound_box,np.float32); v=(L@M[:3,:3].T+M[:3,3]).astype(np.float32); t=np.array([[0,1,2],[0,2,3],[4,6,5],[4,7,6],[0,4,5],[0,5,1],[1,5,6],[1,6,2],[2,6,7],[2,7,3],[3,7,4],[3,4,0]],np.int32)
    if o.get('room')=='cucina' and abs(v[:,0].max()-13.78)<.003 and abs(v[:,1].min()-2.52)<.01: v[:,0]=np.minimum(v[:,0],13.70)  # colonna cucina: resta dentro il muro
    d=v.max(0)-v.min(0); dm=d.max(); mid=np.sort(d)[1]
    if dm<.075 or (mid<.012) or (np.sort(d)[0]<.003 and dm<.12): continue
    if v[:,2].max()<-.5 or v[:,2].min()>3.21: continue
    q=np.round(v/.0008).astype(np.int64); u,ix,inv=np.unique(q,axis=0,return_index=True,return_inverse=True); v=v[ix]; t=inv.reshape(-1)[t]
    t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
    isbox=o.name.split('.')[0] in ('box','boxes','slats','jamb','casing','leaf','winframe','skirt','bars','frame') or o.name.startswith('w_')
    tgt=int(40+800*min(dm,1.6)*(.35+min(mid,.8)))
    if o.name.startswith(('curtain','sheer')): tgt=1400
    if not isbox and len(t)>tgt: 
        v,t=fs.simplify(v.astype(np.float32),t.astype(np.int32),target_count=tgt,agg=9 if o.name.startswith('curtain') else 6)
    log.append((len(t),o.name,nt)); V.append(v.astype(np.float32)); I.append(t.astype(np.uint32)); K.append({'neonata':1,'neo3':3,'neo6':6}.get(o.get('room'),0))
def unisci(ks):   # i pezzi scelti, nell'ordine richiesto
    v,i,n=[],[],0
    for k in ks:
        for a,b,c in zip(V,I,K):
            if c==k: v.append(a); i.append(b+n); n+=len(a)
    return np.concatenate(v),np.concatenate(i)
G0=unisci([0,1]); NB=sum(len(b) for b,c in zip(I,K) if c==0); G3,G6=unisci([3]),unisci([6]); W_=(V,I,K)
print('tris',len(G0[1]),'casa',NB,'3 anni',len(G3[1]),'6 anni',len(G6[1])); from collections import Counter; c=Counter()
for a,b,_ in log: c[b.split('.')[0]]+=a
print(c.most_common(30))
np.savez(B+'geo.npz',V=G0[0],I=G0[1],NB=NB); np.savez(B+'geo-3.npz',V=G3[0],I=G3[1]); np.savez(B+'geo-6.npz',V=G6[0],I=G6[1]); json.dump(WL,open(B+'walls.json','w'))
# pack
import base64
O_=np.array([-1.2,-3.6,-.4]); Q=.0004
def impacca(V,I,f,**kw):
    V=np.clip(V,O_,O_+[22,15,3.75]); q=np.round((V-O_)/Q).astype(np.int64); print('max',q.max(0))
    re=-np.ones(len(V),np.int64); order=[]; out=bytearray(); hw=0
    def vi(n):
        while n>127: out.append(n&127|128); n>>=7
        out.append(n)
    for i in I.reshape(-1).tolist():
        if re[i]<0: re[i]=hw; order.append(i); hw+=1; vi(0)
        else: vi(hw-int(re[i]))
    ib=bytes(out); out.clear(); pv=np.zeros(3,np.int64); q=q[order]; d=np.diff(np.vstack([[0,0,0],q]),axis=0); z=((d<<1)^(d>>63)); 
    for col in range(3):
        for n in z[:,col].tolist(): vi(n)
    vb=bytes(out); json.dump(dict(o=O_.tolist(),q=Q,nv=len(q),nt=len(I),**kw,i=base64.b64encode(ib).decode(),v=base64.b64encode(vb).decode()),open(B+f,'w')); print('bytes',len(ib),len(vb),os.path.getsize(B+f),'gz',len(gzip.compress(open(B+f,'rb').read())))
impacca(*G0,'geo.json',nb=NB); impacca(*G3,'geo-3.json'); impacca(*G6,'geo-6.json')

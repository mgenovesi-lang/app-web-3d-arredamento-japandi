"""controllo della scena: cerca oggetti sospesi (nessun appoggio sotto) e oggetti che si attraversano.
python controllo.py attesa sedute ...  -> $CASA_LAVORO/out/ctl_<stanza>.json   (il muro e il pavimento fanno parte del controllo)"""
import sys,json,math,time; sys.path.insert(0,'.')
import scene,lib,shell,rooms,furn,nuovi,kawaii,types; from lib import *; import numpy as np; from mathutils.bvhtree import BVHTree
G={}; CUR=[None]; CNT=[0]; ROOM=['']
_link=lib.link
STRUT={'box','boxes','cyl','tube','quad','lathe','poly','led_strip','prism','loft','warm','light','spot','cyl_x','cyl_y','pal','ball','poly3','cloth','slats'}
def avvolgi(n,f):
    def w(*a,**k):
        if CUR[0] is not None: return f(*a,**k)
        fr=sys._getframe(1); CNT[0]+=1; e=str(a[0]) if n=='asset' else ''; CUR[0]=f"{n}{':'+e if e else ''}@{fr.f_lineno}#{CNT[0]}"; pr=set(bpy.data.objects.keys())
        try: return f(*a,**k)
        finally:
            for q in bpy.data.objects.keys():
                if q not in pr: bpy.data.objects[q]['gr']=CUR[0]
            CUR[0]=None
    return w
SKIP={'at','sframe','g','g_c','mat','tmat','imat','liscio','pelo','rosaf','washi','ledm','paper','glass','sheer','nosample','A','fillet','_fin','_fin2','img','srgb','ell','info','reset'}
for n,f in list(vars(rooms).items()):
    if isinstance(f,types.FunctionType) and n not in SKIP and n not in rooms.ALL and not n.startswith('__'): setattr(rooms,n,avvolgi(n,f))
def analizza(R):
    t0=time.time(); scene.make([R]); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); P={}
    for o in bpy.context.scene.objects:
        if o.type!='MESH' or o.hide_render: continue
        nm=o.get('gr') or ('CASA:'+o.name if not o.get('room') else 'x:'+o.name); me=o.evaluated_get(dg).data; me.calc_loop_triangles(); nt=len(me.loop_triangles)
        if not nt: continue
        ms=[m.name for m in o.data.materials if m]
        if o.name.startswith(('portal','sky','bk')) or any(m.startswith('sky') for m in ms): continue
        M=np.array(o.matrix_world); v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3).astype(np.float64)@M[:3,:3].T+M[:3,3]; t=np.empty(nt*3,np.int32); me.loop_triangles.foreach_get('vertices',t); P.setdefault(nm,[]).append((v,t.reshape(-1,3)))
    N=[];rr=np.random.default_rng(1)
    for nm,L in P.items():
        n=0;V=[];T=[]
        for v,t in L: V.append(v);T.append(t+n);n+=len(v)
        V=np.concatenate(V);T=np.concatenate(T); N.append(dict(n=nm,V=V,T=T,lo=V.min(0),hi=V.max(0),b=BVHTree.FromPolygons(V.tolist(),T.tolist())))
    print(R,'gruppi',len(N),round(time.time()-t0),'s',flush=True)
    def pts(a,lo,hi,k=1500):
        v=a['V']; q=v[np.all((v>=lo-.003)&(v<=hi+.003),1)]
        T=a['T']; c=v[T].mean(1); q=np.concatenate([q,c[np.all((c>=lo-.003)&(c<=hi+.003),1)]]); return q if len(q)<=k else q[rr.choice(len(q),k,False)]
    D=[Vector((.013,.021,1)).normalized(),Vector((1,.017,.031)).normalized(),Vector((.023,-1,.011)).normalized()]
    def dentro(b,p):
        c=0
        for d in D:
            q=p.copy();k=0
            while k<60:
                h=b.ray_cast(q,d)
                if h[0] is None: break
                k+=1; q=h[0]+d*1e-5
            c+=k&1
        return c>=2
    con={i:set() for i in range(len(N))}; att=[]
    LO=np.array([a['lo'] for a in N]);HI=np.array([a['hi'] for a in N])
    for i,a in enumerate(N):
        ca=a['n'].startswith('CASA')
        for j in np.where(np.all((LO<=a['hi']+.004)&(HI>=a['lo']-.004),1))[0]:
            if j<=i: continue
            b=N[j]; cb=b['n'].startswith('CASA')
            if ca and cb: con[i].add(int(j)); con[int(j)].add(i); continue
            lo=np.maximum(a['lo'],b['lo']);hi=np.minimum(a['hi'],b['hi']); md=9;pa=pb=0;na=nb=0
            for x,y,s in ((a,b,0),(b,a,1)):
                for p in pts(x,lo,hi):
                    p=Vector(p); h=y['b'].find_nearest(p,.25)
                    if h[0] is None: continue
                    md=min(md,h[3])
                    if h[3]>.003 and dentro(y['b'],p):
                        if s==0: pa=max(pa,h[3]);na+=1
                        else: pb=max(pb,h[3]);nb+=1
            if md>.003 and a['b'].overlap(b['b']): md=0
            if md<=.004: con[i].add(int(j)); con[int(j)].add(i)
            if max(pa,pb)>.004: att.append((round(max(pa,pb)*1000),a['n'],b['n'],na,nb,[round(float(c),2) for c in (lo+hi)/2]))
    S=[i for i,a in enumerate(N) if a['n'].startswith('CASA')]; seen=set(S); st=list(S)
    while st:
        for k in con[st.pop()]:
            if k not in seen: seen.add(k); st.append(k)
    vol=[dict(n=N[i]['n'],lo=N[i]['lo'].round(3).tolist(),hi=N[i]['hi'].round(3).tolist()) for i in range(len(N)) if i not in seen]
    # appoggio: dalla base verso il basso
    app=[]
    for i,a in enumerate(N):
        if a['n'].startswith('CASA'): continue
        v=a['V']; q=v[v[:,2]<a['lo'][2]+.006]; q=q if len(q)<120 else q[rr.choice(len(q),120,False)]; g=9;su=''
        for p in q:
            o=Vector((p[0],p[1],p[2]+.03))
            for j in np.where((LO[:,0]<=p[0])&(HI[:,0]>=p[0])&(LO[:,1]<=p[1])&(HI[:,1]>=p[1])&(LO[:,2]<=p[2]+.03))[0]:
                if j==i: continue
                h=N[j]['b'].ray_cast(o,Vector((0,0,-1)),1.5)
                if h[0] is not None and abs(h[3]-.03)<abs(g): g=h[3]-.03;su=N[j]['n']
        app.append((round(g*1000,1),a['n'],su,a['lo'].round(3).tolist(),a['hi'].round(3).tolist()))
    app.sort(key=lambda r:-r[0]); att.sort(key=lambda r:-r[0]); json.dump(dict(sospesi=vol,appoggio=app,attraversano=att),open(B+f'out/ctl_{R}.json','w')); print(R,'fatto',round(time.time()-t0),'s; sospesi',len(vol),'attraversano',len(att),flush=True)
for R in sys.argv[1:]: analizza(R)

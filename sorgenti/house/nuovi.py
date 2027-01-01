"""angolo ricamo (Brother Innov-is NV880E, iMac rosa, fili) e arredi per la neonata"""
from furn import *
from furn import _fin,_fin2
import lib
# ---------- forme
def fillet(P,n=6):
    """P: (x,z,raggio) in senso antiorario -> contorno con angoli raccordati"""
    o=[]; N=len(P)
    for i in range(N):
        p=Vector(P[i][:2]); a=Vector(P[i-1][:2]); b=Vector(P[(i+1)%N][:2]); r=P[i][2] if len(P[i])>2 else 0
        if r<=0: o.append(p); continue
        u=(a-p).normalized(); v=(b-p).normalized(); an=math.acos(max(-1,min(1,u.dot(v)))); t=min(r/math.tan(an/2),(a-p).length*.49,(b-p).length*.49); r=t*math.tan(an/2)
        c=p+(u+v).normalized()*(r/math.sin(an/2)); s=(p+u*t)-c; e=(p+v*t)-c; w=math.atan2(s.x*e.y-s.y*e.x,s.dot(e)); k=n if not GEO else 2
        for q in range(k+1): f=w*q/k; o.append(c+Vector((s.x*math.cos(f)-s.y*math.sin(f),s.x*math.sin(f)+s.y*math.cos(f))))
    return [p for i,p in enumerate(o) if (p-o[i-1]).length>1e-6]
def prism(P,y0,y1,m,r=.003,k=4,name='prisma',smooth=True,back=True):
    """contorno (x,z) estruso da y0 (davanti) a y1, con bordi arrotondati di raggio r"""
    P=[Vector(p[:2]) for p in P]; N=len(P); ar=sum(P[i-1].x*P[i].y-P[i].x*P[i-1].y for i in range(N)); P=P if ar>0 else P[::-1]
    nr=[]
    for i in range(N):
        a=(P[i]-P[i-1]).normalized(); b=(P[(i+1)%N]-P[i]).normalized(); na=Vector((a.y,-a.x)); nb=Vector((b.y,-b.x)); s=(na+nb); s=s.normalized() if s.length>1e-6 else na; nr.append(s/max(.5,s.dot(na)))
    if GEO: k=1
    R=[(r*(1-math.sin(t)),y0+r*(1-math.cos(t))) for t in [math.pi/2*i/k for i in range(k+1)]]; R+=[(q,y1-(y-y0)) for q,y in R[::-1]] if back else [(0,y1)]
    bm=bmesh.new(); l=bm.loops.layers.uv.verify(); G=[[bm.verts.new((p.x-n.x*q,y,p.y-n.y*q)) for p,n in zip(P,nr)] for q,y in R]; ox,oy=random.random()*3,random.random()*3
    for a,b in zip(G,G[1:]):
        for i in range(N): j=(i+1)%N; bm.faces.new((a[i],a[j],b[j],b[i]))
    f0=bm.faces.new(G[0][::-1]); f1=bm.faces.new(G[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    for f in bm.faces:
        n=f.normal; k_=max(range(3),key=lambda i:abs(n[i])); ax=[i for i in range(3) if i!=k_]
        for lp in f.loops: lp[l].uv=(lp.vert.co[ax[0]]+ox,lp.vert.co[ax[1]]+oy)
    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4])
    o=_fin2(bm,name,m)
    if smooth:
        smooth_angle(o,40); w=o.modifiers.new('wn','WEIGHTED_NORMAL'); w.keep_sharp=True; w.weight=100
    return o
def imbottito(P,y,t,m,R=.03,passo=.011,dietro=.35,name='imbottito',uvb=None):
    """sagoma (x,z) imbottita come un cuscinetto: dorso piatto a y, pancia che sporge di t verso -y e si arrotonda su una fascia larga R dal bordo; uvb=(x0,z0,x1,z1) per le stampe"""
    from mathutils.geometry import delaunay_2d_cdt
    if GEO: return prism(P,y-t,y,m,r=t*.3,name=name)
    P=[Vector(p[:2]) for p in P]; Q=[]
    for i,p in enumerate(P): q=P[(i+1)%len(P)]; n=max(1,int((q-p).length/passo)); Q+=[p+(q-p)*k/n for k in range(n)]
    C=np.array([tuple(p) for p in Q]); D=np.roll(C,-1,0)
    def dist(X):
        e=D-C; w=X[:,None]-C[None]; k=np.clip((w*e).sum(-1)/np.maximum((e*e).sum(-1),1e-12),0,1); return np.sqrt(((w-k[...,None]*e)**2).sum(-1)).min(1)
    def dentro(X): a,b=C[:,1][None],D[:,1][None]; x,z=X[:,:1],X[:,1:]; s=((a>z)!=(b>z)); xx=C[:,0]+(z-a)*(D[:,0]-C[:,0])/np.where(np.abs(b-a)<1e-12,1e-12,b-a); return (s&(x<xx)).sum(1)%2==1
    lo,hi=C.min(0),C.max(0); gx,gz=np.meshgrid(np.arange(lo[0],hi[0]+passo,passo),np.arange(lo[1],hi[1]+passo,passo*.87)); gx[1::2]+=passo/2; X=np.stack([gx.ravel(),gz.ravel()],1); X=X[dentro(X)]
    anelli=[]   # punti fitti vicino al bordo, dove la curva e' piu' stretta
    for f in (.12,.35):
        a=np.roll(C,1,0); n_=np.roll(C,-1,0)-a; n_=np.stack([-n_[:,1],n_[:,0]],1); n_/=np.maximum(np.linalg.norm(n_,axis=1,keepdims=True),1e-9); ar=(C[:,0]*D[:,1]-D[:,0]*C[:,1]).sum(); Y=C+n_*(1 if ar>0 else -1)*R*f; Y=Y[dentro(Y)]; Y=Y[np.abs(dist(Y)-R*f)<R*f*.25]; anelli.append(Y)
    dx=dist(X); X=X[dx>R*.5 if R*.5>passo*.6 else dx>passo*.6]; A_=np.concatenate([C]+anelli+[X]); N=len(C)
    V,E,F_,ov,_,_=delaunay_2d_cdt([Vector(p) for p in A_],[(i,(i+1)%N) for i in range(N)],[],1,1e-6)
    v=np.array([tuple(p) for p in V]); d=dist(v); h=np.sqrt(np.clip(1-(1-np.clip(d/R,0,1))**2,0,1)); bm=bmesh.new(); l=bm.loops.layers.uv.verify(); bordo=d<1e-5; yb=y-t*dietro
    f=[bm.verts.new((p[0],yb-(t*(1-dietro))*k,p[1])) for p,k in zip(v,h)]; b=[f[i] if bordo[i] else bm.verts.new((v[i][0],yb+t*dietro*min(1,h[i]*1.3),v[i][1])) for i in range(len(v))]
    for a in F_:
        try: bm.faces.new([f[i] for i in a])
        except ValueError: pass
        if not all(bordo[i] for i in a):
            try: bm.faces.new([b[i] for i in a[::-1]])
            except ValueError: pass
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); ox,oy=random.random()*3,random.random()*3
    for q in bm.faces:
        for lp in q.loops: c=lp.vert.co; lp[l].uv=((c.x-uvb[0])/(uvb[2]-uvb[0]),(c.z-uvb[1])/(uvb[3]-uvb[1])) if uvb else (c.x+ox,c.z+oy)
    from lib import _finish; return _finish(bm,name,m,True,uv=False)
def rr_(x0,z0,x1,z1,r): return fillet([(x0,z0,r),(x1,z0,r),(x1,z1,r),(x0,z1,r)])
def piano(P,y,m,box_,name='faccia',lg=None):
    """faccia piatta con contorno P sul piano y, uv sul rettangolo box_=(x0,z0,x1,z1)"""
    bm=bmesh.new(); l=bm.loops.layers.uv.verify(); f=bm.faces.new([bm.verts.new((p[0],y,p[1])) for p in P]); bm.normal_update()
    if f.normal.y>0: f.normal_flip()
    x0,z0,x1,z1=box_
    for lp in f.loops: c=lp.vert.co; lp[l].uv=((c.x-x0)/(x1-x0),(c.z-z0)/(z1-z0))
    bmesh.ops.triangulate(bm,faces=bm.faces); from lib import _finish; return _finish(bm,name,m,uv=False,lg=lg)
_F={}
def scritta(t,size,m,x=0,y=0,z=0,ext=.0004,bold=True):
    """testo sul piano xz, rivolto a -y, centrato"""
    import glob
    if GEO: return
    p='Inter-Bold.otf' if bold else 'Inter-Regular.otf'
    if p not in _F: _F[p]=bpy.data.fonts.load(glob.glob('/usr/**/'+p,recursive=True)[0])
    c=bpy.data.curves.new('txt','FONT'); c.body=t; c.size=size; c.font=_F[p]; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ext; o=bpy.data.objects.new('txt',c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(m)
    with at(x,y,z,0,rx=90): return link(me,'txt')
def anello(cx,cy,a,b,z,r,m,n=3.2,seg=72,ts=12,name='anello',flat=1.0):
    """toro a superellisse nel piano xy"""
    if GEO: seg,ts=24,6
    P=[]
    for i in range(seg): t=2*math.pi*i/seg; c,s=math.cos(t),math.sin(t); P.append(Vector((cx+a*math.copysign(abs(c)**(2/n),c),cy+b*math.copysign(abs(s)**(2/n),s),z)))
    bm=bmesh.new(); G=[]
    for i in range(seg):
        T=(P[(i+1)%seg]-P[i-1]).normalized(); N=Vector((T.y,-T.x,0)); G.append([bm.verts.new(P[i]+N*r*math.cos(q)+Vector((0,0,r*flat*math.sin(q)))) for q in [2*math.pi*j/ts for j in range(ts)]])
    for i in range(seg):
        for j in range(ts): bm.faces.new((G[i][j],G[(i+1)%seg][j],G[(i+1)%seg][(j+1)%ts],G[i][(j+1)%ts]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return _fin(bm,name,m,True),P
# ---------- Brother Innov-is NV880E col modulo da ricamo (fronte verso -y, origine sotto l'ago a filo del piano)
def brother():
    w=mat('nvw','#f1f0ef',.24,coat=.35); gy=mat('nvg','#c9c8c8',.35); dk=mat('nvd','#1d1c1e',.5); st=g('steel'); X=.153
    with at(X,0,0):
        for x in (-.03,.20): [cyl(x,y,0,.006,.010,dk) for y in (-.07,.07)]
        # base a destra
        prism(fillet([(-.090,.004,.014),(.236,.004,.016),(.240,.0595,.014),(-.090,.0595,.014)]),-.097,.092,w,r=.013,name='nvbase')
        cyl_y(.055,-.0962,.030,.0055,.0012,gy)
        # corpo a C: testa, braccio, colonna
        P=fillet([(-.234,.262,0),(-.241,.196,.05),(-.226,.160,.030),(-.140,.156,.022),(-.100,.197,.035),(.050,.197,.028),(.064,.170,.02),(.064,.030,0),(.235,.030,0),(.235,.262,0)],8)
        prism(P,-.086,.086,w,r=.016,k=6,name='nvcorpo')
        # coperchio
        with at(0,0,0,90): prism(fillet([(-.0875,.2392,0),(-.0875,.268,.03),(-.066,.3005,.035),(.066,.3005,.035),(.0875,.268,.03),(.0875,.2392,0)],8),-.232,.240,w,r=.013,k=5,name='nvtop')
        box(-.2385,-.0864,.2374,.2356,.0864,.2394,dk,bev=0)
        scritta('brother',.0158,dk,-.016,-.0880,.2600)
        # volantino, cavo
        cyl_x(.252,.0,.222,.036,.026,w); cyl_x(.2655,.0,.222,.027,.002,gy); tube([(.238,.06,.02),(.275,.065,.012),(.300,.09,.006),(.310,.20,.005),(.300,.40,.005)],.0035,dk,smooth_curve=True)
        # fessura del filo, tasti, avvio
        box(-.1585,-.0868,.158,-.1555,-.080,.2360,dk,bev=.0005); box(-.1520,-.0864,.170,-.1512,-.080,.2360,gy,bev=0)
        for i,x in enumerate((-.078,-.054,-.030)): 
            with at(x,-.0862,.2175,rx=90): lathe([(.0076,0),(.0076,.0007),(.0086,.0007),(.0086,0)],dk,seg=28); cyl(0,0,0,.0011,.0075,w,seg=28,bev=.0003)
            box(x-.0004,-.0877,.2135,x+.0004,-.0872,.2215,dk,bev=0); box(x-.0035,-.0877,.2150+.002*i,x+.0035,-.0872,.2157+.002*i,dk,bev=0)
        gl=nosample(mat('nvgo','#d8f0b0',.4,emit='#b9ee6a',estr=1.3))
        with at(-.128,-.0862,.1860,rx=90): cyl(0,0,0,.0020,.0098,gl,seg=32,lg='lamp'); lathe([(.0098,0),(.0098,.0016),(.0112,.0012),(.0112,0)],gy,seg=32)
        box(-.1286,-.0889,.1815,-.1274,-.0880,.1890,dk,bev=0); poly3_([(-.1312,.1880),(-.1248,.1880),(-.128,.1922)],-.0889,.0008,dk)
        # pannello inclinato
        with at(.152,-.0935,.137,0,rx=-7):
            prism(rr_(-.087,-.090,.087,.090,.013),-.013,.022,mat('nvp','#dcdbdc',.3,coat=.3),r=.004,name='nvpan'); q=(-.084,-.088,.084,.088)
            piano(rr_(-.0835,-.0865,.0835,.0865,.0105),-.0133,imat('p_nv880',A('p_nv880'),.28,spec=.45),q)
            x0,x1,z0,z1=-.0565,.0720,-.0125,.0595; quad([(x0,-.0137,z0),(x1,-.0137,z0),(x1,-.0137,z1),(x0,-.0137,z1)],nosample(imat('s_nv880',A('s_nv880'),.18,emit=1.5)),lg='lamp')
    # ago, piedino, luce
    cyl(0,0,.112,.160,.0032,st,seg=16); cyl(0,0,.090,.112,.0050,st,seg=16); cyl(0,0,.077,.092,.0009,st,seg=8,bev=0); cyl(.012,.004,.092,.160,.0034,st,seg=14); box(.004,-.004,.088,.016,.008,.100,st,bev=.001)
    with at(0,0,.079): lathe([(.0045,0),(.0085,0),(.0085,.0014),(.0045,.0014)],st,seg=24)
    tube([(.012,.004,.092),(.012,.002,.084),(.007,0,.080)],.0018,st); box(.018,-.012,.150,.050,.004,.158,gy,bev=.002); box(-.030,-.012,.150,-.010,.006,.159,gy,bev=.002)
    box(-.012,-.030,.1555,.030,-.012,.1570,ledm(),bev=0,lg='lamp'); light('AREA',.01,-.02,.1545,.12,'#fff0dc',.04,.02)
    tube([(-.003,-.086,.158),(-.0015,-.02,.140),(0,-.004,.110),(0,-.001,.090)],.0005,g_c('#cf8276'),seg=5)
    # modulo da ricamo a sinistra
    with at(0,0,0,-90): prism(fillet([(-.262,.003,.014),(.082,.003,.014),(.099,.026,.02),(.099,.060,.014),(-.262,.060,.014)]),-.388,.0905,w,r=.012,name='nvmod')
    for a,b in ((-.378,-.292),(-.206,-.118)): box(a,-.1000,.0445,b,-.0960,.0500,dk,bev=0)
    box(-.375,-.093,.0592,-.105,.250,.0606,gy,bev=0)
    # carrello
    with at(0,0,0,-90): prism(fillet([(-.268,.056,.015),(.128,.034,.015),(.130,.104,.018),(-.268,.112,.015)]),-.292,-.206,w,r=.014,k=5,name='nvcar')
    box(-.207,-.085,.066,-.200,.225,.088,mat('nvr','#8f8e90',.35,.6),bev=.001); box(-.200,-.040,.064,-.178,.120,.084,gy,bev=.002); box(-.186,-.020,.070,-.110,.050,.080,gy,bev=.002)
    # telaio 26x16 con la stoffa
    lin=tmat('telaio','rough_linen',.25,gray=True,val=1.9,tint='#e6dac6',sheen=.2); cy=.012
    anello(0,cy,.108,.158,.0790,.0105,lin,name='telaio'); anello(0,cy,.0950,.1450,.0845,.0055,gy,name='telaio2',flat=1.2)
    a,b=.0935,.1435; n=3.2; P=[]
    for i in range(64): t=2*math.pi*i/64; c,s=math.cos(t),math.sin(t); P.append((a*math.copysign(abs(c)**(2/n),c),b*math.copysign(abs(s)**(2/n),s)))
    with at(0,cy,.0790,0,rx=-90): piano(P,0,imat('r_telaio',A('r_telaio'),.85),(-.0935,-.152,.0935,.152),name='art')
    with at(0,cy-.170,.079): 
        for x0,x1,r,m in ((-.034,-.014,.0075,gy),(-.012,.004,.0065,gy),(.006,.022,.0075,gy),(.022,.034,.0062,g('brass')),(.034,.046,.0072,g('brass'))): cyl_x_((x0+x1)/2,0,0,r,x1-x0,m)
        cyl_x_(0,0,0,.003,.07,st)
def cyl_x_(x,y,z,r,l,m):
    with at(x,y,z,0,ry=90): cyl(0,0,-l/2,l/2,r,m,seg=22,bev=.001)
cyl_x=cyl_x_
def poly3_(T,y,d,m):
    bm=bmesh.new(); a=[bm.verts.new((p[0],y,p[1])) for p in T]; b=[bm.verts.new((p[0],y+d,p[1])) for p in T]; n=len(T); bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(n): j=(i+1)%n; bm.faces.new((a[j],a[i],b[i],b[j]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return _fin(bm,'tri',m)
# ---------- iMac 24 rosa: 54,7 x 46,1 cm
def imac():
    ch=mat('imch','#eab0ae',.32,.0,coat=.25); bk=mat('imbk','#d9637a',.30,.35); fo=mat('imst','#e59aa0',.30,.55); bz=mat('imbz','#f3f0ee',.2,coat=.5)
    with at(0,0,0,0,rx=90): prism(fillet([(-.065,-.085,.012),(.065,-.085,.012),(.065,.062,.006),(-.065,.062,.006)]),0,.0042,fo,r=.0012,name='impiede')
    with at(0,.060,.002,0,rx=9): box(-.065,-.0025,0,.065,.0025,.250,fo,bev=.0015,seg=3)
    with at(0,.004,.092,0,rx=-4):
        W,H=.547,.369; prism(rr_(-W/2,0,W/2,H,.011),0,.0115,bk,r=.0022,name='imac'); prism(rr_(-W/2+.0003,.0003,W/2-.0003,H-.0003,.0108),-.0012,.003,ch,r=.0008,name='imacf')
        piano(fillet([(-W/2+.002,.064,.0),(W/2-.002,.064,.0),(W/2-.002,H-.002,.009),(-W/2+.002,H-.002,.009)]),-.00135,bz,(0,0,1,1)); x=.2605; z0=.0755
        quad([(-x,-.0016,z0),(x,-.0016,z0),(x,-.0016,z0+.2925-.012),(-x,-.0016,z0+.2925-.012)],nosample(imat('s_imac',A('s_imac'),.12,emit=1.45)),lg='lamp',name='screen')
        cyl_y(0,-.0014,H-.0075,.0016,.0004,g('blackm'))
        cyl_y(-.0,.0114,.17,.012,.004,fo)
    tube([(.02,.075,.10),(.02,.115,.04),(.03,.14,.006),(.10,.17,.004),(.20,.24,.004)],.0026,ch,smooth_curve=True)
def magic(kx,ky,mx,my):
    """tastiera e mouse rosa, sul piano"""
    al=mat('imka','#e9b3b3',.35,.45); wh=mat('imkw','#f6f3f1',.4)
    with at(kx,ky,0,0,rx=2):
        with at(0,0,.0,0,rx=90): prism(rr_(-.1395,-.0575,.1395,.0575,.010),.0008,.0075,al,r=.0012,name='tast')
        L=[]
        for j,(z,ws) in enumerate((( .0455,[1]*14),(.0275,[1]*13+[1.5]),(.0085,[1.5]+[1]*12+[1]),(-.0105,[1.8]+[1]*11+[1.8]),(-.0295,[2.3]+[1]*10+[2.3]),(-.0480,[1,1,1,1.25,5.2,1.25,1,1,1,1]))):
            u=.268/sum(ws); x=-.134
            for w_ in ws: L.append((x+.0012,z-.0080+(.003 if j==0 else 0),.0074,x+w_*u-.0012,z+.0080,.0092)); x+=w_*u
        boxes(L,wh,bev=.0012,seg=2,name='tasti')
    loft([(mx,my,.027,.054,.0005,2.6),(mx,my,.0285,.0565,.005,2.6)],al,seg=48); loft([(mx,my,.0285,.0565,.0052,2.6),(mx,my,.0282,.056,.011,2.6),(mx,my,.025,.050,.0165,2.6),(mx,my,.016,.034,.0205,2.6),(mx,my,.006,.013,.0217,2.4)],wh,seg=48)
# ---------- attrezzi da ricamo
FILI='#7d3b2a #b4532f #c96f4f #cf8276 #d99a8c #e6b1a2 #f0cdbf #f5e6d8 #efe6d6 #e4d2ae #dcb878 #dcb060 #c08a3e #8a7a3e #a9b08a #97a58c #7f8f74 #55705c #33483f #86a3ab #6e8794 #3c5a72 #22304a #4a4666 #8a7aa0 #b79ab8 #d9a5bb #c25a78 #8c3a4c #262b36'.split()
def fili(w,h,n=5):
    """mensoline a muro con le bobine dei fili, ordinate per colore"""
    o=g('oak'); d=.058; boxes([(-.006,-d,-.006,.014,0,h+.006),(w-.014,-d,-.006,w+.006,0,h+.006),(-.005,-d+.0005,h-.014,w+.005,0,h+.006),(-.005,-d+.0005,-.006,w+.005,0,.014)],o,bev=.003,seg=2); box(.01,-.008,.01,w-.01,0,h-.01,o,bev=0,axis=0); wh=mat('bob','#f4f2ee',.4); st=(h-.014)/n; tot=int((w-.034)/.0335); rr=random.Random(4)
    if not GEO:
        ms={}
        for j in range(n):
            z=.014+j*st
            if j: box(.014,-d+.003,z-.010,w-.014,-.008,z,o,bev=.001)
            for i in range(tot):
                if rr.random()<.05: continue
                x=.017+(i+.5)*(w-.034)/tot; k=((n-1-j)*tot+i)*len(FILI)/(n*tot); c=FILI[int(k)%len(FILI)]
                if c not in ms:
                    a=lathe([(0,0),(.0145,0),(.0145,.004),(.0062,.005),(.0062,.007)],wh,seg=24,name='bob'); b=lathe([(.0062,.0055),(.0126,.0065),(.0133,.012),(.0133,.046),(.0126,.0515),(.0062,.0525)],mat('filo'+c,c,.42,sheen=.6,bump=.25,bscale=900),seg=24,name='filo'); e=lathe([(.0062,.052),(.0145,.054),(.0145,.0575),(.004,.0580),(.004,.05)],wh,seg=24,name='bob'); ms[c]=[q.data for q in (a,b,e)]; [bpy.data.objects.remove(q) for q in (a,b,e)]
                with at(x+rr.uniform(-.0008,.0008),-.027,z+.0004,rr.uniform(0,90)): [link(q,'bob') for q in ms[c]]
    else: box(.016,-.042,.016,w-.016,-.010,h-.03,g_c('#b4532f'),bev=0)
def telaietto(x,z,r,im):
    """ricamo finito appeso nel suo telaio tondo"""
    with at(x,-.0165,z,0,rx=90):
        t=.016; q=.005; c=[(r-.005+q,-t+0),(r+.011-q,-t),(r+.011-q*.3,-t+q*.3),(r+.011,-t+q),(r+.011,t-q),(r+.011-q*.3,t-q*.3),(r+.011-q,t),(r-.005+q,t),(r-.005+q*.3,t-q*.3),(r-.005,t-q),(r-.005,-t+q),(r-.005+q*.3,-t+q*.3)]; lathe(c+c[:1],g('oak'),seg=72,ang=50); box(-.013,r+.008,-.010,.013,r+.032,.010,g('oak'),bev=.004,seg=3); cyl_x(0,r+.022,0,.0042,.044,g('brass'))
    n=56; imbottito([((r-.003)*math.cos(2*math.pi*i/n)+x,(r-.003)*math.sin(2*math.pi*i/n)+z) for i in range(n)],-.006,.022,imat(im,A(im),.85),R=r*.8,passo=.014,uvb=(x-r,z-r,x+r,z+r),name='art')
def stoffe(x,y,z,cs,w=.26,d=.20,r=0,seed=1):
    rr=random.Random(seed)
    for c in cs:
        t=rr.uniform(.022,.034)
        with at(x,y,z,r+rr.uniform(-3,3)): soft(-w/2,-d/2,0,w/2,d/2,t,tmat('st'+c,'rough_linen',.35,gray=True,val=1.75,tint=c,sheen=.3,spec=.1),r=.011,puff=.002,n=10,wr=.002)
        z+=t*.96
    return z
def forbici(x,y,z,r):
    with at(x,y,z,r):
        for s in (-1,1):
            with at(s*.021,-.055,.003): anello(0,0,.015,.020,0,.0028,g('brass'),n=2.2,seg=30,ts=8)
            tube([(s*.012,-.036,.003),(-s*.004,.0,.003+.001*s),(-s*.0015,.075,.003+.001*s)],.0030,g('brass'),seg=8)
def cassettiera(w,d,h,n,m=None):
    """su ruote, fronte -y, dietro y=0"""
    m=m or g('oak'); box(0,-d,.05,w,0,h,m,bev=.003); hh=(h-.05-.02)/n; bk=g('blackm')
    for i in range(n): z=.06+i*hh; box(.008,-d-.014,z+.002,w-.008,-d,z+hh-.004,m,bev=.0015,axis=0); box(w/2-.045,-d-.0148,z+hh-.022,w/2+.045,-d-.013,z+hh-.010,bk,bev=.001)
    for x in (.04,w-.04):
        for y in (-d+.05,-.05): cyl_x(x,y,.022,.022,.022,bk); cyl(x,y,.03,.05,.008,bk)
def deskchair(x,y,r,t):
    if KAW: import cozy; return cozy.sedia_girevole(x,y,r,t)
    bk=g('blackm'); o=g('oak')
    with at(x,y,0,r):
        for i in range(5):
            a=2*math.pi*i/5; tube([(0,0,.09),(.29*math.cos(a),.29*math.sin(a),.065)],.016,bk)
            with at(.29*math.cos(a),.29*math.sin(a),.03,math.degrees(a),rx=90): cyl(0,0,-.012,.012,.03,bk)
        cyl(0,0,.09,.42,.026,bk); box(-.13,-.13,.41,.13,.13,.43,bk,bev=.005)
        soft(-.25,-.25,.43,.25,.24,.52,t,r=.045,puff=.012)
        with at(0,.235,.80,rx=-10):
            soft(-.235,-.035,-.27,.235,.045,.24,t,r=.04,puff=.02); box(-.205,.058,-.24,.205,.082,.21,o,bev=.010,seg=3)
        tube([(0,.10,.42),(0,.27,.44),(0,.325,.56),(0,.322,.76)],.016,bk,smooth_curve=True); box(-.045,.312,.66,.045,.336,.80,bk,bev=.006,seg=3)
        for s in (-1,1): tube([(s*.24,.10,.43),(s*.30,.10,.50),(s*.30,.10,.655)],.012,bk,smooth_curve=True); box(s*.30-.035,-.12,.655,s*.30+.035,.16,.68,o,bev=.008,seg=3)
# ---------- neonata
def rosaf(): return tmat('cipria','rough_linen',.35,gray=True,val=1.65,tint='#d7a598',sheen=.3,spec=.12)
def lettino(W=1.24,D=.66):
    """lettino a sbarre (interno 120x60), rete alta da neonato: dentro solo materasso e lenzuolo con angoli"""
    o=g('oak'); p=.036; H=.90; zb=.44
    boxes([(x,y,0,x+p,y+p,H-.01) for x in (0,W-p) for y in (-D,-p)],o,bev=.008,seg=3,axis=2,name='letto')
    for y in (-D,-p): boxes([(p-.002,y+.004,.24,W-p+.002,y+p-.004,.29),(-.0,y-.003,H-.032,W,y+p+.003,H)],o,bev=.009,seg=3,axis=0,name='letto')
    for x in (0,W-p): boxes([(x+.004,-D+p-.002,.24,x+p-.004,-p+.002,.29),(x-.003,-D,H-.032,x+p+.003,0,H)],o,bev=.009,seg=3,axis=1,name='letto')
    n=18; [cyl(p+(W-2*p)*(i+.5)/n,y+p/2,.285,H-.03,.0085,o,seg=14,bev=0,name='sbarra') for i in range(n) for y in (-D,-p)]
    n=9; [cyl(x+p/2,-D+p+(D-2*p)*(i+.5)/n,.285,H-.03,.0085,o,seg=14,bev=0,name='sbarra') for i in range(n) for x in (0,W-p)]
    boxes([(p,-D+p+.01,zb-.03,W-p,-D+p+.05,zb),(p,-p-.05,zb-.03,W-p,-p-.01,zb)]+[(p+.05+i*.10,-D+p+.01,zb,p+.11+i*.10,-p-.01,zb+.012) for i in range(11)],o,bev=.002)
    soft(p+.006,-D+p+.006,zb+.012,W-p-.006,-p-.006,zb+.118,tmat('lenz','waffle_pique_cotton',.3,gray=True,val=1.85,tint='#f3e3d9',sheen=.3,spec=.1),r=.035,puff=.004,n=18,wr=.002)
def feltro(c): return tmat('fe'+c,'curly_teddy_natural',.12,gray=True,val=1.5,tint=c,sheen=.6,nor=.7,spec=.1)
def giostrina(x,y,ztop):
    """sistema solare di feltro, appeso al soffitto e fuori portata"""
    from rooms import ball
    o=g('oak'); ln=mat('spago','#d9cbb4',.9); z=ztop
    with at(x,y,z):
        cyl(0,0,0,3.2-z,.0014,ln,seg=6,bev=0); cyl(0,0,3.2-z-.02,3.2-z,.035,o); anello(0,0,.20,.20,0,.006,o,n=2,seg=64,ts=10)
        [tube([(.20*math.cos(a),.20*math.sin(a),0),(0,0,.16)],.0010,ln,seg=5) for a in (0,2.094,4.189)]
        for a,l,r,c in ((.3,.22,.040,'#d58c78'),(1.35,.15,.030,'#97a58c'),(2.4,.26,.047,'#e0c08a'),(3.4,.17,.027,'#8fa6ae'),(4.45,.24,.036,'#e6b1a2'),(5.4,.15,.024,'#f0e2cf')):
            px,py=.20*math.cos(a),.20*math.sin(a); tube([(px,py,0),(px,py,-l+r)],.0008,ln,seg=5); ball(px,py,-l,r,r,r,feltro(c))
            if r==.047:
                with at(px,py,-l,20,rx=22): lathe([(.060,-.002),(.082,-.002),(.082,.002),(.060,.002),(.060,-.002)],feltro('#c98f7e'),seg=48)
        tube([(0,0,.16),(0,0,-.10)],.0009,ln,seg=5); ball(0,0,-.155,.058,.058,.058,feltro('#e3ab62'))
def poltrona(x,y,r,m):
    """poltrona da allattamento con dondolo in rovere: schienale alto, braccioli larghi"""
    o=g('oak')
    with at(x,y,0,r):
        for s in (-1,1):
            P=[(s*.25,-.42+.80*t,.016+.105*(2*t-1.02)**2) for t in [i/16 for i in range(17)]]; tube(P,.0155,o,seg=14)
            tube([(s*.25,-.27,.030),(s*.27,-.24,.24)],.016,o); tube([(s*.25,.20,.030),(s*.26,.17,.24)],.016,o)
        tube([(-.25,-.25,.09),(.25,-.25,.09)],.011,o); tube([(-.25,.18,.09),(.25,.18,.09)],.011,o); box(-.30,-.31,.225,.30,.24,.265,o,bev=.008,seg=3)
        soft(-.235,-.35,.262,.235,.20,.43,m,r=.055,puff=.022); [soft(s*.30-.068,-.31,.255,s*.30+.068,.22,.60,m,r=.055,puff=.008) for s in (-1,1)]
        with at(0,.195,.36,0,rx=-14): soft(-.34,-.055,-.08,.34,.085,.60,m,r=.07,puff=.016); soft(-.225,-.115,.06,.225,-.035,.50,m,r=.04,puff=.020)
def palestrina(x,y,r):
    """archetto in legno con pendenti e tappetino"""
    from rooms import ball
    o=g('oak'); ln=mat('spago','#d9cbb4',.9); H=.52
    with at(x,y,0,r):
        for sx in (-1,1):
            for sy in (-1,1): tube([(sx*.29,sy*.20,.024),(sx*.235,sy*-.012,H)],.0115,o,seg=14)
        tube([(-.29,0,H-.012),(.29,0,H-.012)],.0125,o,seg=14)
        for px,l,k,c in ((-.16,.20,'a','#d58c78'),(-.055,.15,'b','#97a58c'),(.055,.19,'c','#dcb878'),(.16,.15,'a','#8fa6ae')):
            tube([(px,0,H-.02),(px,0,H-l)],.0014,ln,seg=6); z=H-l
            if k=='a': 
                with at(px,0,z-.035,0,rx=90): anello(0,0,.032,.032,0,.0065,o,n=2,seg=36,ts=10)
                ball(px,0,z-.080,.014,.014,.014,g_c(c),seg=18)
            elif k=='b': [ball(px,0,z-.012-i*.026,.0145,.0145,.0125,g_c(q),seg=18) for i,q in enumerate((c,'#f0e2cf','#d58c78'))]
            else:
                P=[]
                for i in range(10): q=(.040 if i%2==0 else .019); P.append((px+q*math.sin(math.pi*i/5),z-.035+q*math.cos(math.pi*i/5),.004))
                prism(fillet(P,3),-.009,.009,feltro(c),r=.0035,name='stella')
def abitino(x,z,k,c,s=1.0):
    """capi minuscoli su gruccia, appesi a una fila di pioli; x,z = piolo"""
    m=tmat('ab'+c,'rough_linen',.22,gray=True,val=1.75,tint=c,sheen=.35,spec=.1); o=g('oak'); y=-.055
    P={'body':[(-.085,-.31,.02),(-.075,-.23,.02),(-.092,-.10,.03),(-.135,-.135,.012),(-.158,-.085,.012),(-.075,-.022,.02),(-.045,-.018,.01),(-.0,-.045,.05),(.045,-.018,.01),(.075,-.022,.02),(.158,-.085,.012),(.135,-.135,.012),(.092,-.10,.03),(.075,-.23,.02),(.085,-.31,.02),(.045,-.325,.01),(.022,-.285,.02),(-.022,-.285,.02),(-.045,-.325,.01)],
       'abito':[(-.150,-.36,.03),(-.080,-.13,.05),(-.085,-.10,.02),(-.128,-.12,.012),(-.145,-.075,.014),(-.070,-.022,.02),(-.042,-.018,.01),(0,-.040,.05),(.042,-.018,.01),(.070,-.022,.02),(.145,-.075,.014),(.128,-.12,.012),(.085,-.10,.02),(.080,-.13,.05),(.150,-.36,.03),(0,-.375,.3)],
       'sacco':[(-.135,-.50,.07),(-.100,-.16,.05),(-.095,-.10,.02),(-.100,-.04,.02),(-.045,-.016,.012),(0,-.05,.05),(.045,-.016,.012),(.100,-.04,.02),(.095,-.10,.02),(.100,-.16,.05),(.135,-.50,.07),(0,-.515,.3)]}[k]
    with at(x,0,z,0,s_=s):
        tube([(-.075,y,-.028),(-.03,y,-.008),(0,y,.0),(.03,y,-.008),(.075,y,-.028)],.0045,o,smooth_curve=True,seg=10); tube([(0,y,.0),(0,y,.028),(.010,y,.040),(0,y,.052),(-.010,y,.046)],.0013,g('brass'),smooth_curve=True,seg=6)
        imbottito(fillet(P,5),y+.022,.052,m,R=.034,passo=.010,dietro=.38,name='capo')
        if k=='abito': boxes([(-.077,y-.0325,-.140,.077,y+.017,-.126)],rosaf(),bev=.005,seg=3); [ball_(q*.017,y-.036,-.133,.016,.007,.011,rosaf(),ry=q*18) for q in (-1,1)]
        if k=='sacco': box(-.0022,y-.0315,-.46,.0022,y-.0285,-.085,mat('zip','#cdbfa9',.4),bev=.001); [cyl_y(0,y-.031,-.10-i*.07,.0062,.004,mat('zip','#cdbfa9',.4)) for i in range(5)]
        if k=='body':
            S=[]
            for i in range(10): q=(.022 if i%2==0 else .0105); S.append((q*math.sin(math.pi*i/5),-.14+q*math.cos(math.pi*i/5)))
            prism(fillet([(*p,.003) for p in S],3),y-.0345,y-.026,g_c('#d58c78'),r=.003,name='stella')
def ball_(x,y,z,a,b,c,m,ry=0):
    from rooms import ball; return ball(x,y,z,a,b,c,m,ry=ry,seg=18)
def pioli(w,n):
    o=g('oak'); box(0,-.026,-.036,w,0,.036,o,bev=.007,seg=3,axis=0)
    for i in range(n): x=w*(i+.5)/n; 
    for i in range(n): cyl_y(w*(i+.5)/n,-.018,0,.0095,.052,o); ball_(w*(i+.5)/n,-.070,0,.0155,.0115,.0155,o)
def fasciatoio(w,d,h):
    """cassettiera con vassoio e materassino per il cambio; dietro y=0"""
    o=g('oak'); bk=g('blackm'); box(0,-d,.12,w,0,h,o,bev=.004); hh=(h-.12-.012)/3
    for i in range(3):
        z=.126+i*hh; box(.006,-d-.017,z+.002,w-.006,-d+.001,z+hh-.003,o,bev=.002,axis=0)
        for x in (w*.27,w*.73): cyl_y(x,-d-.016,z+hh*.5,.013,.022,g('walnut'))
    [cyl(x,y,0,.12,.017,o,r2=.023) for x in (.06,w-.06) for y in (-d+.06,-.06)]
    boxes([(0,-d,h,.018,0,h+.085),(w-.018,-d,h,w,0,h+.085),(.018,-.018,h,w-.018,0,h+.085)],o,bev=.004)
    m=tmat('cambio','waffle_pique_cotton',.3,gray=True,val=1.8,tint='#f0e6d8',sheen=.3,spec=.1); a,b=.225,w-.03; soft(a,-d+.012,h+.002,b,-.03,h+.045,m,r=.02,puff=.0,n=12); [soft(a,y0,h+.004,b,y1,h+.095,m,r=.035,puff=.004,n=12) for y0,y1 in ((-d+.012,-d+.10),(-.115,-.028))]
def biberon(x,y,z,s=1):
    with at(x,y,z,0,s_=s): lathe([(0,0),(.027,0),(.029,.004),(.029,.05),(.0265,.062),(.0265,.07),(.029,.082),(.029,.105),(.024,.115),(0,.115)],mat('bibl','#f3eee6',.25,coat=.4),seg=32); lathe([(.0275,.113),(.0275,.135),(.018,.140),(0,.140)],g_c('#d58c78'),seg=32); lathe([(.016,.139),(.012,.150),(.0065,.157),(.0055,.166),(0,.170)],mat('tett','#e8d3b8',.35),seg=24)
def libretti(x0,x1,z,y,seed=3):
    """libri per bambini: coste sottili in tinte tenui"""
    rr=random.Random(seed); x=x0; C=['#d58c78','#97a58c','#e4d2ae','#dcb878','#8fa6ae','#e6b1a2','#f0e2cf','#b9705f','#a9b59d','#6e8794']; k=0
    while True:
        t=rr.uniform(.014,.027); h=rr.uniform(.17,.235); d=h*.72
        if x+t>x1: break
        c_=g_c(C[(k*7+seed)%10]); e=x+t-.0008; boxes([(x,y,z,e,y+.010,z+h),(x,y+.003,z,x+.0026,y+d,z+h),(e-.0026,y+.003,z,e,y+d,z+h)],c_,bev=.0012,seg=2); box(x+.002,y+.008,z+.003,e-.002,y+d-.005,z+h-.006,mat('pagine','#f7efdf',.9),bev=0); q=rr.uniform(.55,.8)*h; box(x+.0015,y-.0004,z+q,x+t-.0023,y+.002,z+q+.012,g_c('#f6efe2'),bev=0); x+=t; k+=1
def pannolini(x,y,z,n=5):
    for i in range(n): soft(x-.10,y-.055,z+i*.021,x+.10,y+.055,z+i*.021+.022,mat('pann','#f8f5ef',.9,bump=.3,bscale=250),r=.010,puff=.001,n=8,wr=.003)

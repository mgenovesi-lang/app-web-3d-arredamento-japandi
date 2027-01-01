from lib import *
import shell, numpy as np
R=random.Random(11)
def g(n): return getattr(shell,n)
def A(n): return ART+n+'.png'
def nosample(m):
    m.cycles.emission_sampling='NONE'; return m
def washi(): return nosample(paper('washi','#ffe9c4',1.5,'#ffcf8c') if KAW else paper('washi','#fff6e6',1.6,'#ffe2bf'))
def ledm(): return nosample(mat('led','#ffe3b4',.5,emit='#ffc681',estr=3.2) if KAW else mat('led','#ffffff',.5,emit='#ffd9ae',estr=9))
def warm(p,x,y,z,size=.12,color='#ffc98f' if KAW else '#ffdcb6'): return light('POINT',x,y,z,p,color,size)
def drape(name,m,th=.03,sub=1,puff=0):
    d=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),f'cloth_{name}.npz')); co,nx,ny=d['co'],int(d['nx']),int(d['ny']); bm=bmesh.new(); l=bm.loops.layers.uv.verify(); vs=[bm.verts.new(c) for c in co]
    for j in range(ny):
        for i in range(nx):
            q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]; f=bm.faces.new([vs[b*(nx+1)+a] for a,b in q])
            for lp,(a,b) in zip(f.loops,q): lp[l].uv=(a/nx*float(d['w']),b/ny*float(d['h']))
    bm.normal_update()
    if puff:
        for v in bm.verts:
            if v.normal.z>.5: v.co.z+=puff*(.5+.8*noise.noise(v.co*3.2)+.4*noise.noise(v.co*8))
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.shade_smooth(); me.materials.append(m); o=link(me,name)
    s=o.modifiers.new('s','SOLIDIFY'); s.thickness=th; s.offset=1; u=o.modifiers.new('u','SUBSURF'); u.levels=u.render_levels=sub; return o
def pic(x,y,z,r,w,h,im,fr=None,pas=.06,d=.046,ft=.024):
    """quadro a cassetta: dietro sul muro (y=0 locale), guarda verso -y, z=centro; cornice profonda d, passe-partout spesso con lo smusso, stampa incassata"""
    if KAW: ft=max(ft,.032 if min(w,h)>.25 else .018); d=max(d,.052 if min(w,h)>.25 else .032); fr=srgbmat('#fff0dc') if fr is None else fr
    fr=fr or g('oak'); p=mat('pass','#f1ece1',.9); ps=mat('pass2','#fbf8f0',.9)
    with at(x,y,z,r):
        W,H=w/2,h/2; ym=-d+(.013 if d>.03 else .008); ya=ym+(.007 if pas>.004 else 0)
        boxes([(-W,-d,-H,-W+ft,0,H),(W-ft,-d,-H,W,0,H),(-W+.0005,-d+.0006,H-ft,W-.0005,0,H-.0004),(-W+.0005,-d+.0006,-H+.0004,W-.0005,0,-H+ft)],fr,bev=.003,seg=3,name='frame')
        a,b=W-ft-pas,H-ft-pas; A_,B_=W-ft*.6,H-ft*.6
        if pas>.004:
            s=.005; R4=lambda u,v,y_:[(-u,y_,-v),(u,y_,-v),(u,y_,v),(-u,y_,v)]; E=R4(A_,B_,ym); I=R4(a+s,b+s,ym); F_=R4(a,b,ya)
            for i in range(4): k=(i+1)%4; quad([E[i],E[k],I[k],I[i]],p,name='pas'); quad([I[i],I[k],F_[k],F_[i]],ps,name='pas')
        else: a,b=A_,B_; 
        u,v=((W-ft-pas),(H-ft-pas)); eu,ev=(a-u)/(2*u),(b-v)/(2*v)
        quad([(-a,ya,-b),(a,ya,-b),(a,ya,b),(-a,ya,b)],imat('i_'+im,A(im),.75),name='art',uv=((-eu,-ev),(1+eu,-ev),(1+eu,1+ev),(-eu,1+ev)))
def slats(L,z0,z1,m=None,pitch=.05,w=.03,d=.034,back=True):
    if KAW: import cozy; return cozy.doghe(L,z0,z1,m)
    m=m or g('oak'); n=int(L/pitch); p=L/n
    if back: box(0,-.006,z0,L,0,z1,mat('felt','#1b1917',.95),bev=0)
    boxes([(i*p+(p-w)/2,-.006-d,z0,i*p+(p+w)/2,-.005,z1) for i in range(n)],m,bev=.003,seg=2,axis=2,name='slats')
def appesa(k,cord,x,y):
    c=STACK[-1]@Vector((x,y,0))
    for o in [o for o in bpy.data.objects if o.name not in k]: o.name='appesa' if cord else 'piantana'; o['centro']=(c.x,c.y)
def akari(x,y,z,r=.3,sq=.85,power=40,cord=True,ribs=True,wood=True):
    k0=set(bpy.data.objects.keys())
    pr=[]; n=26
    for i in range(n*4+1):
        t=i/(n*4); a=-math.pi/2*.93+math.pi*.93*t; k=1-.012*abs(math.sin(math.pi*n*t)) if ribs else 1
        pr.append((r*math.cos(a)*k,r*sq*math.sin(a)))
    with at(x,y,z):
        o=lathe(pr,washi(),name='akari',ang=80,seg=56); o.visible_shadow=False; o.lightgroup='lamp'
        for s in (-1,1): lathe([(0,s*r*sq*.985),(r*.13,s*r*sq*.985),(r*.13,s*r*sq*1.02),(0,s*r*sq*1.02)],g('black'),name='cap')
        if cord: cyl(0,0,r*sq,3.2-z,.006 if KAW else .0025,g('blackm'),bev=0,seg=8); cyl(0,0,3.2-z-.025,3.2-z,.05,g('blackm'))
        warm(power,0,0,0,r*.55)
    appesa(k0,cord,x,y)
def ico(r):
    p=(1+5**.5)/2; v=[(-1,p,0),(1,p,0),(-1,-p,0),(1,-p,0),(0,-1,p),(0,1,p),(0,-1,-p),(0,1,-p),(p,0,-1),(p,0,1),(-p,0,-1),(-p,0,1)]
    F=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    k=r/math.hypot(1,p); V=[Vector(a)*k for a in v]; return V,F
def d20lamp(x,y,z,r=.28,power=55,cord=True,wr=.009,rz=0):
    k0=set(bpy.data.objects.keys())
    V,F=ico(r)
    with at(x,y,z,rz,20.9):
        bm=bmesh.new(); vs=[bm.verts.new(v*.975) for v in V]; [bm.faces.new([vs[i] for i in f]) for f in F]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
        o=_fin(bm,'d20w',washi()); o.visible_shadow=False; o.lightgroup='lamp'
        E={tuple(sorted((f[i],f[(i+1)%3]))) for f in F for i in range(3)}
        for a,b in E: tube([V[a],V[b]],wr,g('oakd'),seg=8,name='d20e')
        for v in V: 
            with at(*v): lathe([(0,-wr*1.25),(wr*1.1,-wr*.6),(wr*1.1,wr*.6),(0,wr*1.25)],g('oakd'),seg=12)
    with at(x,y,z):
        if cord: cyl(0,0,r*.95,3.2-z,.006 if KAW else .0025,g('blackm'),bev=0,seg=8); cyl(0,0,3.2-z-.025,3.2-z,.05,g('blackm'))
        warm(power,0,0,0,r*.5)
    appesa(k0,cord,x,y)
def _fin(bm,n,m,smooth=False):
    from lib import _finish; return _finish(bm,n,m,smooth)
def d20(x,y,z,r,m,rz=0):
    V,F=ico(r); Q=Matrix.Rotation(math.radians(20.9),4,'X')
    with at(x,y,z-min((Q@v).z for v in V)-r*.012,rz,20.9):
        bm=bmesh.new(); vs=[bm.verts.new(v) for v in V]; [bm.faces.new([vs[i] for i in f]) for f in F]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=r*.05,segments=2,affect='EDGES'); _fin(bm,'d20',m)
def spot(x,y,p=22,z=3.2,ang=95):
    cyl(x,y,z-.10,z,.037,g('blackm')); cyl(x,y,z-.101,z-.0995,.028,ledm(),bev=0); light('SPOT',x,y,z-.115,p,'#ffdfc0',.03,spread=ang)
def pot(x,y,r,h,m,plant=None,z=0):
    lathe([(0,0),(r*.72,0),(r*.8,.01),(r,h-.015),(r,h),(r-.02,h),(r-.025,h-.05),(0,h-.05)],m,x,y,name='pot') if z==0 else None
    lathe([(0,h-.055),(r-.026,h-.05)],mat('soil','#2a1f18',.98,bump=1,bscale=90),x,y,name='soil')
def rug(x0,y0,x1,y1,m,th=.024,rnd=False,fringe=False,border=None):
    """tappeto spesso th, con il bordo stondato"""
    if rnd: 
        cx,cy=(x0+x1)/2,(y0+y1)/2; r=(x1-x0)/2; q=th/2; lathe([(0,0),(r-q*.6,0)]+[(r-q+q*math.cos(a),q+q*math.sin(a)) for a in [math.radians(-60+150*i/8) for i in range(9)]]+[(0,th)],m,cx,cy,seg=96,name='rug',ang=60)
    else:
        box(x0,y0,.001,x1,y1,th,m,bev=th*.42,seg=4,name='rug')
        if border: boxes([(x0+.09,y0+.09,th-.003,x1-.09,y0+.11,th+.0030),(x0+.09,y1-.11,th-.003,x1-.09,y1-.09,th+.0030),(x0+.09,y0+.09,th-.003,x0+.11,y1-.09,th+.0030),(x1-.11,y0+.09,th-.003,x1-.09,y1-.09,th+.0030)],border,bev=.0012)
        if fringe:
            L=[]
            for i in range(int((y1-y0)/.012)): 
                yy=y0+i*.012+.004
                for xx,s in ((x0,-1),(x1,1)): l_=.05+R.random()*.012; L.append((min(xx,xx+s*l_),yy,.001,max(xx,xx+s*l_),yy+.006,.007))
            boxes(L,g('linenw'),bev=0,name='fringe')
def sofa(w,d=.95,m=None,seats=2,sh=.43,arm=.12):
    """back against y=0, faces -y, x 0..w"""
    if KAW: import cozy; return cozy.divano(w,d,m,seats,sh,arm)
    m=m or g('teddy'); o=g('oak')
    box(0,-d,.13,w,0,.20,o,bev=.006,seg=3)
    for x in (.10,w-.10):
        for y in (-d+.10,-.10): cyl(x,y,0,.13,.022,o,r2=.026)
    for x0,x1 in ((0,arm),(w-arm,w)): soft(x0,-d+.03,.20,x1,-.02,.60,m,r=.05,puff=.008)
    soft(arm-.02,-.22,.20,w-arm+.02,-.01,.76,m,r=.07,puff=.012)
    sw=(w-2*arm)/seats
    for i in range(seats):
        x=arm+i*sw; soft(x+.004,-d+.02,.20,x+sw-.004,-.18,sh,m,r=.055,puff=.022)
        with at(x+sw/2,-.255,sh+.215,0,rx=-13): soft(-sw/2+.012,-.085,-.215,sw/2-.012,.085,.225,m,r=.075,puff=.03)
def cush(x,y,z,r,rx,m,w=.46,h=.46,t=.17):
    with at(x,y,z,r,rx=rx): pillow(w,h,t*1.12,m)
def chair(x,y,r,seat=None,wood=None):
    """round-back dining chair, faces -y"""
    if KAW: import cozy; return cozy.sedia(x,y,r,seat,wood)
    w=wood or g('oak'); s=seat or tmat('cord','hessian_230',.35,gray=True,val=1.6,tint='#d9c19a',nor=1.5)
    with at(x,y,0,r):
        for sx in (-1,1):
            tube([(sx*.215,-.20,0),(sx*.205,-.19,.43),(sx*.225,-.13,.645)],.0145,w,smooth_curve=True); tube([(sx*.195,.22,0),(sx*.185,.19,.44),(sx*.15,.235,.70)],.0145,w,smooth_curve=True)
            tube([(sx*.21,-.19,.25),(sx*.19,.20,.25)],.009,w)
            tube([(sx*.207,-.19,.425),(sx*.187,.19,.425)],.013,w)
        tube([(-.207,-.19,.425),(.207,-.19,.425)],.013,w); tube([(-.187,.19,.425),(.187,.19,.425)],.013,w)
        P=[(.262*math.cos(a),-.02+.262*math.sin(a)*1.02,.655+.075*max(0,math.sin(a))) for a in [math.radians(-22+t*224/16) for t in range(17)]]
        tube(P,.0165,w,seg=12,smooth_curve=True)
        soft(-.205,-.19,.425,.205,.19,.452,s,r=.012,puff=-.008)
        boxes([(-.05+i*.04,.222,.44,-.03+i*.04,.232,.725) for i in range(3)],w,axis=2)
def rtable(x,y,d,h,m=None,legs=3,th=.03):
    m=m or g('oak'); r=d/2; th*=1.4; q=min(.010,th*.3)
    with at(x,y):
        lathe([(0,h-th),(r-.022,h-th),(r-.004,h-th*.55)]+[(r-q+q*math.cos(a),h-q+q*math.sin(a)) for a in [math.pi/2*i/5 for i in range(6)]]+[(0,h)],m,seg=96,name='top')
        for i in range(legs):
            a=2*math.pi*i/legs+.5; c,s=math.cos(a),math.sin(a); tube([(c*r*.72,s*r*.72,0),(c*r*.55,s*r*.55,h-th)],.020,m,seg=16)
        lathe([(0,h-th-.03),(r*.62,h-th-.03),(r*.62,h-th),(0,h-th)],m,seg=48)
_bk=None
def books(x0,x1,z,y=-.02,seed=0,lean=True,hmax=.3):
    """row of scanned books, spines towards -y; y=front of the spines"""
    rr=random.Random(seed); global _bk
    if KAW: return libri(x0,x1,z,y,rr,hmax)
    import lib
    if 'decorative_book_set_01' not in lib._lib: asset_load('decorative_book_set_01')
    obs=lib._lib['decorative_book_set_01']; pool=[(o,w) for o,w in obs if o.name.startswith('book_')]
    x=x0
    while True:
        o,w=rr.choice(pool); dx,dy,dz=o.dimensions
        if x+dx>x1: break
        c=[w@Vector(k) for k in o.bound_box]; lx=min(k.x for k in c); ly=min(k.y for k in c); lz=min(k.z for k in c)
        n=bpy.data.objects.new('bk',o.data); n.matrix_world=STACK[-1]@Matrix.Translation((x-lx,y-ly+rr.random()*.008,z-lz))@w; bpy.context.scene.collection.objects.link(n); x+=dx+.0008
LIB=['#f2a9a4','#fbe0a6','#c3d9b8','#b7c6ee','#f7c9ba','#fff1e2','#d9c6ea','#ee9a94','#a9cfd6','#f6d3d9']
def libro(o,x0,y0,z0,x1,y1,z1,c,b,ax,f=0):
    """libro di pasta modellabile: copertina tonda, pagine chiare, fascia e bollino sul dorso (verso -y); ax: 0 in piedi, 2 sdraiato"""
    t=min(.0028,(x1-x0 if ax==0 else z1-z0)*.2); C,B,P=[srgbmat(q) for q in (c,b,'#fffaf2')]
    if ax==0: box(x0+t,y0+.012,z0+.003,x1-t,y1-.004,z1-.004,P,bev=0); boxes([(x0,y0,z0,x1,y0+.014,z1),(x0,y0+.004,z0,x0+t,y1,z1),(x1-t,y0+.004,z0,x1,y1,z1)],C,bev=.0035,seg=3); h=z1-z0; box(x0-.0003,y0-.0006,z0+h*f,x1+.0003,y0+.006,z0+h*f+.012,B,bev=0)
    else: box(x0+.012,y0+.012,z0+t,x1-.004,y1-.004,z1-t,P,bev=0); boxes([(x0,y0,z0,x1,y0+.014,z1),(x0,y0+.004,z0,x1,y1,z0+t),(x0,y0+.004,z1-t,x1,y1,z1)],C,bev=.0035,seg=3); w=x1-x0; box(x0+w*f,y0-.0006,z0-.0003,x0+w*f+.012,y0+.006,z1+.0003,B,bev=0)
def srgbmat(c): return mat('lk'+c,c,.55)
def libri(x0,x1,z,y,rr,hmax=.3):
    x=x0; k=rr.randrange(10)
    while True:
        t=rr.choice((.017,.022,.027,.034)); h=min(hmax,rr.choice((.165,.185,.205,.225,.245))); d=h*.72
        if x+t>x1: break
        k=(k+rr.choice((1,2,3,4)))%10; libro(None,x,y+rr.random()*.008,z+.0004,x+t,y+d,z+h,LIB[k],LIB[(k+5)%10],0,rr.choice((.16,.70,.78))); x+=t+.0012
def bookstack(x,y,z,n=3,seed=0,r=0):
    rr=random.Random(seed); import lib
    if KAW:
        k=rr.randrange(10)
        for i in range(n):
            t=rr.choice((.020,.026,.032)); w=rr.uniform(.18,.22)-i*.010; k=(k+3)%10
            with at(x,y,z,r+rr.uniform(-9,9)): libro(None,-w/2,-w*.36,0,w/2,w*.36,t,LIB[k],LIB[(k+5)%10],2,.2)
            z+=t+.0005
        return z
    if 'decorative_book_set_01' not in lib._lib: asset_load('decorative_book_set_01')
    pool=[(o,w) for o,w in lib._lib['decorative_book_set_01'] if o.name.startswith('book_hard')]
    for i in range(n):
        o,w=rr.choice(pool); 
        with at(x,y,z,r+rr.uniform(-9,9),ry=90):
            c=[w@Vector(k) for k in o.bound_box]; mn=[min(k[i_] for k in c) for i_ in range(3)]; mx=[max(k[i_] for k in c) for i_ in range(3)]
            q=bpy.data.objects.new('bk',o.data); q.matrix_world=STACK[-1]@Matrix.Translation((-mx[0],-(mn[1]+mx[1])/2,-(mn[2]+mx[2])/2))@w; bpy.context.scene.collection.objects.link(q)
        z+=o.dimensions.x+.0005
    return z
def asset_load(n):
    k=len(bpy.data.objects); o=asset(n); [bpy.data.objects.remove(i) for i in o]
def games(x,y,z,ids,w=.29,d=.29,t=.068):
    """stack of board game boxes, front to -y"""
    for k,i in enumerate(ids):
        dx=R.uniform(-.006,.006); tt=t*R.choice((1,1,.75,1.1)); ww=w*R.choice((1,1,.97)); 
        with at(x+dx,y,z,R.uniform(-1.5,1.5)):
            c=['#7d3b2a','#33483f','#22304a','#8c7a54','#2f2d45','#4e6a70','#b4532f','#3b2a26','#66776a','#c08a4e','#1f3d4d','#a8443a'][i]
            box(-ww/2,-d/2,.0005,ww/2,d/2,tt,mat('gb'+c,c,.45),bev=.002)
            q=[(-ww/2+.002,-d/2-.0006,.002),(ww/2-.002,-d/2-.0006,.002),(ww/2-.002,-d/2-.0006,tt-.002),(-ww/2+.002,-d/2-.0006,tt-.002)]; quad(q,imat(f'g{i}',A(f'g_{i:02d}'),.4),name='gface')
        z+=tt+.0005
    return z
def shelf(w,h,d,cols,rows,m=None,back=None,th=.028,z0=.0,plinth=.06,widths=None,heights=None):
    """returns list of cells [(x0,x1,z0,z1)] row-major from bottom; back y=0"""
    if KAW: th=.036; back=srgbmat('#f6bfa9') if m is None or m.name=='oak' else back; m=srgbmat('#fff0dc') if m is None or m.name=='oak' else m
    m=m or g('oak'); L=[(0,-d,z0,th,0,z0+h),(w-th,-d,z0,w,0,z0+h),(0,-d,z0+h-th,w,0,z0+h)]
    if plinth: L.append((th,-d+.03,z0,w-th,0,z0+plinth))
    wd=widths or [1]*cols; hd=heights or [1]*rows; IW=w-th*(cols+1); IH=h-plinth-th*(rows+1)
    xs=[th]; 
    for q in wd: xs.append(xs[-1]+IW*q/sum(wd)+th)
    zs=[z0+plinth+th]
    for q in hd: zs.append(zs[-1]+IH*q/sum(hd)+th)
    for i in range(1,cols): L.append((xs[i]-th,-d+.004,z0+plinth,xs[i],0,z0+h-th))
    for j in range(0,rows): L.append((th,-d+.010,zs[j]-th,w-th,0,zs[j]))
    boxes(L,m,bev=.011 if KAW else .0025,seg=4 if KAW else 2,name='shelf'); box(th,-.008,z0+plinth,w-th,0,z0+h,back or m,bev=0,axis=2)
    return [[(xs[i],xs[i+1]-th,zs[j],zs[j+1]-th) for i in range(cols)] for j in range(rows)]
def loft(secs,m,seg=56,n=2.6,cap=True,name='loft'):
    """secs: (cx,cy,a,b,z[,n])"""
    bm=bmesh.new(); rings=[]
    for s in secs:
        cx,cy,a,b,z=s[:5]; nn=s[5] if len(s)>5 else n; r=[]
        for i in range(seg):
            t=2*math.pi*i/seg; c,s_=math.cos(t),math.sin(t); r.append(bm.verts.new((cx+a*math.copysign(abs(c)**(2/nn),c),cy+b*math.copysign(abs(s_)**(2/nn),s_),z)))
        rings.append(r)
    for a,b in zip(rings,rings[1:]):
        for i in range(seg): j=(i+1)%seg; bm.faces.new((a[i],a[j],b[j],b[i]))
    if cap: bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=_fin(bm,name,m,True); smooth_angle(o,38); return o
def toilet(bidet=False):
    """wall-hung, back at y=0, faces -y"""
    p=g('porc'); a=.18
    loft([(0,-.20,.13,.20,.10,3),(0,-.23,.165,.23,.22,3),(0,-.265,a,.265,.36,2.6),(0,-.27,a+.003,.27,.395,2.5)]+([(0,-.27,a-.012,.255,.405,2.5),(0,-.29,a-.05,.20,.398,2.4),(0,-.29,a-.07,.17,.32,2.3),(0,-.29,.05,.06,.27,2)] if bidet else []),p,cap=True)
    if not bidet:
        loft([(0,-.275,a+.004,.262,.398,2.5),(0,-.275,a+.006,.264,.412,2.5),(0,-.275,a-.004,.254,.424,2.5)],p)
        box(-.125,-.012,.93,.125,0,1.09,g('blackm'),bev=.004); cyl_y(-.055,-.013,1.01,.036,.006,g('steel')); cyl_y(.055,-.013,1.01,.026,.006,g('steel'))
    else:
        cyl(0,-.075,.40,.50,.019,g('brass')); tube([(0,-.075,.475),(0,-.185,.468)],.010,g('brass')); tube([(0,-.075,.50),(0,-.12,.535)],.005,g('brass'))
def cyl_y(x,y,z,r,l,m,name='cy'):
    with at(x,y,z,rx=90): cyl(0,0,0,l,r,m,name=name)
def tap(x,y,z,h=.22,reach=.14,m=None):
    m=m or g('brass'); cyl(x,y,z,z+.012,.026,m); tube([(x,y,z),(x,y,z+h*.7),(x,y-reach*.25,z+h),(x,y-reach*.8,z+h),(x,y-reach,z+h*.78)],.0105,m,smooth_curve=True,seg=16); cyl(x+.075,y,z,z+.045,.017,m); tube([(x+.075,y,z+.045),(x+.075,y-.045,z+.06)],.0055,m)
def radiator(w,h=.55):
    if KAW: import cozy; return cozy.calorifero(w,h)
    m=mat('radi','#e9e6df',.35); n=int(w/.046)
    for i in range(n): 
        x=.023+i*.046; tube([(x,-.045,.12),(x,-.045,.12+h)],.0125,m,seg=8); tube([(x,-.085,.12),(x,-.085,.12+h)],.0125,m,seg=8)
    for z in (.13,.11+h): tube([(0,-.065,z),(w,-.065,z)],.021,m)
def switch(x,y,z,r,n=1):
    with at(x,y,z,r): box(-.043*n,-.009,-.04,.043*n,0,.04,g('white'),bev=.003); [box(-.043*n+.012+i*.086,-.012,-.026,-.043*n+.074+i*.086,-.008,.026,g('white'),bev=.001) for i in range(n)]
def monitor(w,h,im,emit=2.2,curve=0,stand=True,zc=.42):
    n=24; bm=bmesh.new(); l=bm.loops.layers.uv.verify(); V=[]
    def yy(x): return -curve*(1-(2*x/w)**2)*-1 if curve else 0
    for i in range(n+1): x=-w/2+w*i/n; V.append((bm.verts.new((x,-.0-(curve*(2*x/w)**2),zc-h/2)),bm.verts.new((x,-(curve*(2*x/w)**2),zc+h/2))))
    for i in range(n):
        f=bm.faces.new((V[i][0],V[i+1][0],V[i+1][1],V[i][1]))
        for lp,u in zip(f.loops,((i/n,0),((i+1)/n,0),((i+1)/n,1),(i/n,1))): lp[l].uv=u
    m=imat('s_'+im,A('s_'+im),.25,emit=emit); o=_fin2(bm,'screen',m); o.lightgroup='lamp'
    bm=bmesh.new(); P=[]
    e=.007
    for i in range(n+1):
        x=(-w/2-e)+(w+2*e)*i/n; y0=.004-(curve*(2*x/w)**2); P.append([bm.verts.new((x,y0-.006,zc-h/2-e)),bm.verts.new((x,y0-.006,zc+h/2+e)),bm.verts.new((x,y0+.035,zc+h/2-.02)),bm.verts.new((x,y0+.035,zc-h/2+.02))])
    for a,b in zip(P,P[1:]):
        for i in range(4):
            j=(i+1)%4
            if i==0:
                continue
            bm.faces.new((a[i],b[i],b[j],a[j]))
    bm.faces.new(P[0]); bm.faces.new(P[-1][::-1]); _fin(bm,'mshell',g('blackm'))
    boxes([(-w/2-e,-.0062-curve,zc-h/2-e,-w/2,.02-curve,zc+h/2+e),(w/2,-.0062-curve,zc-h/2-e,w/2+e,.02-curve,zc+h/2+e)],g('blackm'),bev=.001)
    if stand:
        tube([(0,.07,.0),(0,.07,zc)],.02,g('blackm')); box(-.12,-.06,0,.12,.13,.012,g('blackm'),bev=.004); box(-.05,.03,zc-.05,.05,.07,zc+.05,g('blackm'))
def _fin2(bm,n,m):
    from lib import _finish; return _finish(bm,n,m,True,uv=False)
def keyboard(x,y,z,r=0):
    c=mat('kc','#e8dfcf',.55); c2=mat('kc2','#4a5360',.55); c3=mat('kc3','#b4532f',.55)
    with at(x,y,z,r,rx=4):
        box(-.165,-.06,.002,.165,.06,.022,g('walnut'),bev=.004); L=[]
        rows=[(15,1),(15,1),(14,1),(13,1),(8,1)]
        for j in range(5):
            n=[15,14,13,12,8][j]; xx=-.155; tot=.31; ws=[1]*n
            if j<4: ws[-1]=15-(n-1) if j else 1
            if j==1: ws=[1.5]+[1]*12+[1.5]
            if j==2: ws=[1.75]+[1]*11+[2.25]
            if j==3: ws=[2.25]+[1]*10+[2.75]
            if j==4: ws=[1.25,1.25,1.25,6.25,1.25,1.25,1.25,1.25]
            u=tot/sum(ws); yy=.048-j*.0195
            for i,q in enumerate(ws): L.append((xx+.0008,yy-.0088,.022,xx+u*q-.0008,yy+.0088,.031,2 if (j==0 and i==0) or (j==2 and i==len(ws)-1) else 1 if (i==0 or i==len(ws)-1 or (j==4 and i!=3)) else 0)); xx+=u*q
        boxes(L,[c,c2,c3],bev=.002,name='keys')
def pc(x,y,z,r=0):
    with at(x,y,z,r):
        k=g('blackm'); boxes([(0,0,0,.21,.42,.008),(0,0,.44,.21,.42,.448),(0,.41,0,.21,.42,.448),(0,0,0,.21,.008,.448),(.202,0,0,.21,.42,.448)],k)
        quad([(.001,.006,.008),(.001,.412,.008),(.001,.412,.44),(.001,.006,.44)],glass('gl2','#cfd2d2'))
        led=nosample(mat('rgb','#ffffff',.5,emit='#ff9d5c',estr=5)); led2=nosample(mat('rgb2','#ffffff',.5,emit='#7fd0c4',estr=4))
        for zz in (.12,.25,.38):
            with at(.12,.012,zz-.0,rx=-90): lathe([(.050,0),(.055,.0),(.055,.012),(.050,.012),(.050,0)],led,name='fan').lightgroup='lamp'; [box(-.004,.008,.002,.004,.046,.008,k,bev=0) for _ in [0]]
        box(.06,.12,.05,.19,.40,.09,mat('gpu','#3a3a3c',.4,.6)); box(.185,.10,.12,.2,.38,.40,mat('mobo','#1f2a26',.6)); box(.10,.22,.24,.185,.32,.34,mat('cool','#c9c5bd',.3,.9))
        box(.055,.119,.066,.06,.40,.074,led2,bev=0,lg='lamp'); warm(.8,.1,.2,.2,.03,'#ff9d5c')
def headphones(x,y,z,r=0):
    with at(x,y,z-.0425,r):
        P=[(.085*math.cos(a),0,.10+.095*math.sin(a)) for a in [math.radians(t*180/14) for t in range(15)]]; tube(P,.008,g('blackm'),smooth_curve=True)
        for s in (-1,1):
            with at(s*.085,0,.085,ry=90): cyl(0,0,-.02,.02,.042,g('walnut') if s<0 else g('walnut')); cyl(0,0,.018 if s<0 else -.036,.036 if s<0 else -.018,.038,g('blackm'))
def rocket(x,y,z,s=1):
    with at(x,y,z,0,s_=s):
        lathe([(0,.06),(.045,.06),(.062,.14),(.062,.24),(.045,.33),(.018,.40),(0,.42)],mat('rk','#efe6d6',.5),name='rk'); lathe([(.0466,.32),(.0455,.33),(.0185,.402),(0,.423)],g_c('#b4532f')); lathe([(.03,.03),(.045,.06),(.0,.06)],g('blackm'))
        for i in range(3):
            with at(0,0,0,i*120): boxes([(.05,-.006,0,.115,.006,.09),(.05,-.006,.08,.08,.006,.17)],g_c('#b4532f'),bev=.004)
        cyl_y(0,-.055,.235,.022,.012,g_c('#5e7f8c'))
def g_c(c): return mat('c'+c,c,.5)
def robot(x,y,z,r=0,s=1):
    with at(x,y,z,r,s_=s):
        b=g('oak'); box(-.055,-.035,.07,.055,.035,.17,b,bev=.008,seg=3); box(-.04,-.032,.18,.04,.032,.245,b,bev=.008,seg=3); cyl(0,0,.17,.18,.018,g_c('#b4532f'))
        for sx in (-1,1): cyl(sx*.026,0,0,.07,.013,g_c('#5e7f8c')); tube([(sx*.056,0,.155),(sx*.085,-.01,.12),(sx*.08,-.03,.09)],.009,g_c('#5e7f8c'),smooth_curve=True); cyl_y(sx*.017,-.031,.218,.008,.005,g('blackm'))
        cyl(0,0,.245,.275,.003,g('steel')); lathe([(0,.27),(.008,.278),(0,.286)],g_c('#b4532f'))
def ship(x,y,z,r=0,s=1):
    """brick-built starship, original design"""
    a,b,c,d=g_c('#d9d3c5'),g_c('#6d7480'),g_c('#b4532f'),g_c('#33383f'); U=.008
    L=[(-3,-14,0,3,10,2,0),(-2,-18,0,2,-14,1.2,0),(-4,-4,1,4,10,3,0),(-2,-6,3,2,2,5,3),(-12,2,.4,-4,9,1.4,0),(4,2,.4,12,9,1.4,0),(-14,-3,.2,-12,10,2.2,1),(12,-3,.2,14,10,2.2,1),(-13.6,-7,.9,-12.4,-3,1.5,2),(12.4,-7,.9,13.6,-3,1.5,2),(-3,10,.4,-1,13,2.4,1),(1,10,.4,3,13,2.4,1),(-4,4,3,4,6,3.6,2),(-9,4,1.4,-6,7,1.9,2),(6,4,1.4,9,7,1.9,2)]
    st=[]
    for bx in L[:6]:
        for i in range(int(bx[0])+1,int(bx[3]),2):
            for j in range(int(bx[1])+1,int(bx[4]),2): st.append((i-.55,j-.55,bx[5],i+.55,j+.55,bx[5]+.35,bx[6]))
    with at(x,y,z,r,s_=s): boxes([tuple(v*U for v in q[:6])+(q[6],) for q in L+st],[a,b,c,d],bev=.0006,name='ship')
def led_strip(x0,y0,z0,x1,y1,z1,p,rx=0,r=0,ry=0,color='#ffd9ae'):
    o=box(x0,y0,z0,x1,y1,z1,ledm(),bev=0,lg='lamp'); L=max(abs(x1-x0),abs(y1-y0),abs(z1-z0)); ax=max(range(3),key=lambda i:[abs(x1-x0),abs(y1-y0),abs(z1-z0)][i])
    light('AREA',(x0+x1)/2,(y0+y1)/2,(z0+z1)/2-.006,p,color,L,.02,r=r+(90 if ax==1 else 0),rx=rx,ry=ry); return o
def curtains(x0,x1,z0,z1,y,rod=True,open_=.0,m=None,side=None):
    """sheer pair, local XZ, in front of window; hung from ceiling track"""
    if KAW: import cozy; return cozy.tende(x0,x1,z0,z1,y,open_>.4)
    s=sheer(); w=x1-x0
    if rod: box(x0-.05,y-.02,z1,x1+.05,y+.02,z1+.018,g('white'),bev=.002)
    a=w*(1-open_)/2
    curtain(x0,x0+a,z0,z1,s,y=y); curtain(x1-a,x1,z0,z1,s,y=y)
    if side: 
        curtain(x0-side,x0+.02,z0,z1,m or g('linen'),y=y-.02,fold=.075,amp=.045); curtain(x1-.02,x1+side,z0,z1,m or g('linen'),y=y-.02,fold=.075,amp=.045)

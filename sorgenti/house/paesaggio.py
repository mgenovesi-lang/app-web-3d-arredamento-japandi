"""quello che si vede dalle finestre: un centro storico di fantasia guardato dal terzo piano, reso una volta sola come panorama a 360 gradi
case intonacate con le persiane, tetti di coppi, cupola, torre e castello sulla collina; la strada e' undici metri piu' in basso
STILE=foto -> assets/hdri/veduta.exr (intonaci e coppi fotografati, cielo vero)   STILE=kawaii -> assets/hdri/paesaggio.exr (pasta modellabile)
python paesaggio.py [larghezza]"""
import sys; sys.path.insert(0,"."); import numpy as np
from lib import *; import render,time,stile
import lib as _l; K=stile.KAW; _l.KAW=False   # colori e spigoli si decidono qui sotto
reset(); rr=random.Random(12); s=bpy.context.scene; Z=-11.   # quota della strada: terzo piano
R=lambda a,b:rr.uniform(a,b)
if K:
    tm=lambda n,c,r=.8: mat('v_'+n,c,r)
    INT=[tm('i%d'%i,c) for i,c in enumerate(('#fff0dd','#fbd5cf','#fde6b4','#e4def6','#f9cdbf','#d9ecdf','#fff7ee'))]; COP=[tm('co%d'%i,c) for i,c in enumerate(('#f0a58f','#f2b39c','#ee9a94'))]
    PER=[tm('pe%d'%i,c) for i,c in enumerate(('#a9d1b0','#b3c4ee','#ee9a94','#c9b6e6','#f4c08a'))]; PIE=tm('pie','#fffaf2'); VET=tm('vet','#bcdcf2',.3); FER=tm('fer','#c9a7b0'); STR=tm('str','#efdccf'); LEG=tm('leg','#e9b99a'); VER=[tm('ve%d'%i,c) for i,c in enumerate(('#a5d3a1','#b8dca4','#94c8a5','#f4b9c0','#cbe6bd'))]
    TRO=tm('tro','#c99f82'); CUP=tm('cup','#a9dccb'); MAT_=tm('mat','#f3bfa6'); COL=[tm('col%d'%i,c) for i,c in enumerate(('#c2e2b8','#b5d9b4','#cfe8c0'))]; MON=[tm('mo%d'%i,c) for i,c in enumerate(('#c9d8f0','#d8d3f0','#bfe0e0'))]; PIA=tm('pia','#fdf1e6'); B1,B2=.09,4
else:
    INT=[tmat('v_i%d'%i,t,2.6,tint=c,sat=.6,val=v,rs=1,nor=.7) for i,(t,c,v) in enumerate((('beige_wall_001','#f6e2b8',1.75),('plastered_wall_04','#efcfa4',1.7),('beige_wall_001','#efc194',1.7),('plastered_wall_04','#f0e2ce',1.75),('beige_wall_001','#e8b79a',1.7),('plastered_wall_04','#e4ddcc',1.75),('beige_wall_001','#f8eed8',1.8)))]
    COP=[tmat('v_c%d'%i,'clay_roof_tiles_02',2.2,tint=c,sat=.62,val=v,nor=1.2) for i,(c,v) in enumerate((('#fff4ea',1.75),('#f3e0cf',1.5),('#efdccb',1.95)))]
    PER=[mat('v_pe%d'%i,c,.6) for i,c in enumerate(('#46584b','#5d6a5f','#6b5a4a','#7d7f78','#3f5551'))]; PIE=tmat('v_pie','plastered_wall_04',2.,tint='#efe8da',sat=.3,val=1.7); VET=mat('v_vet','#1c2429',.06,spec=.9); FER=mat('v_fer','#2e2c2a',.5); LEG=mat('v_leg','#6e5238',.7)
    STR=tmat('v_str','cobblestone_floor_04',2.4,sat=.35,val=.85); VER=[mat('v_ve%d'%i,c,.85) for i,c in enumerate(('#4e6a38','#5d7a42','#3f5a33','#6d8449','#54703c'))]; TRO=mat('v_tro','#5d4a3a',.9); CUP=mat('v_cup','#8fa39c',.5); MAT_=tmat('v_mat','plastered_wall_04',1.6,tint='#cfa07e',sat=.7,val=1.35)
    COL=[mat('v_col%d'%i,c,.95) for i,c in enumerate(('#6c8250','#5e7546','#788c5c'))]; MON=[mat('v_mo%d'%i,c,1) for i,c in enumerate(('#7f8fa0','#8f9db0','#74879a'))]; PIA=PIE; B1,B2=.012,1
def sfere(L,m,sub=(20,12)):   # tante palline in un pezzo solo
    bm=bmesh.new()
    for x,y,z,a,b,c in L:
        q=bmesh.ops.create_uvsphere(bm,u_segments=sub[0],v_segments=sub[1],radius=1)['verts']
        for v in q: v.co=Vector((x+v.co.x*a,y+v.co.y*b,z+v.co.z*c))
    me=bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free(); me.shade_smooth(); me.materials.append(m); return link(me,'p')
def foglie(L,m,n=60,g=.5):   # chiome: tanti ritagli orientati a caso sulla superficie delle palline
    q=np.random.default_rng(len(L)+n); C=np.repeat(np.array(L,float),n,0); d=q.normal(size=(len(C),3)); d/=np.linalg.norm(d,axis=1,keepdims=True); c=C[:,:3]+d*C[:,3:]*q.uniform(.72,1.06,(len(C),1)); a=np.cross(d,q.normal(size=d.shape)); a/=np.linalg.norm(a,axis=1,keepdims=True); b=np.cross(d,a)+d*q.uniform(-.7,.7,(len(C),1)); k=g*q.uniform(.5,1.1,(len(C),1)); V=np.stack([c-a*k,c-b*k*.6,c+a*k,c+b*k*.6],1).reshape(-1,3)
    me=bpy.data.meshes.new('f'); me.from_pydata(V.tolist(),[],np.arange(len(V)).reshape(-1,4).tolist()); me.materials.append(m); return link(me,'f')
def tetto(w,d,h,p,m,ricco):
    """due falde con la gronda sporgente (locale: fronte y=0, casa verso -y)"""
    o=.55; an=math.radians(p); L=(d/2+o)/math.cos(an); zc=h+math.tan(an)*(d/2); t=.34 if K else .14
    for q in (0,1):
        with at(w/2,-d/2,zc,180*q,rx=-p): box(-w/2-.12,0,0,w/2+.12,L,t,m,axis=0,bev=.15 if K else 0,seg=B2)
        if K and ricco:   # bordo a onde
            y=-d/2+(1-2*q)*(d/2+o-.05); n=int(w/.62); sfere([((i+.5)*w/n,y,h-math.tan(an)*o+.12,.3,.26,.24) for i in range(n)],m,(16,10))
    if K: tube([(-.1,-d/2,zc+.3),(w+.1,-d/2,zc+.3)],.24,m)
    else: tube([(-.1,-d/2,zc+.13),(w+.1,-d/2,zc+.13)],.13,m); [box(-.1,y-.09,h-math.tan(an)*o-.10,w+.1,y+.09,h-math.tan(an)*o+.03,FER,bev=0) for y in (o,-d-o)]
    bm=bmesh.new()
    for x in (0,w):
        a=[bm.verts.new((x,y,z)) for y,z in ((0,h),(-d,h),(-d/2,zc))]; bm.faces.new(a if x else a[::-1])
    return zc,bm
def casa(w,d,h,ci,ricco=True,piani=None,p=None):
    """casa con la facciata sul piano y=0 rivolta verso +y, larga w, profonda d, alta h alla gronda"""
    c=INT[ci%len(INT)]; pe=rr.choice(PER); co=rr.choice(COP); p=p or R(16,21); box(0,-d,0,w,0,h,c,bev=B1*1.6,seg=B2); zc,bm=tetto(w,d,h,p,co,ricco); from lib import _finish; _finish(bm,'tim',c)
    pt=3.9; n=max(1,int((h-pt)/3.1)); hp=(h-pt-.35)/n; nc=max(2,round(w/2.9)); G,Q,S1,S2,D,F=[],[],[],[],[],[]
    if ricco or not K: box(-.02,-.02,h-.38,w+.02,.24 if ricco else .1,h-.02,PIE,bev=.05 if K else .02,seg=B2)   # cornicione
    if ricco: box(-.02,-.05,pt-.12,w+.02,.09,pt+.06,PIE,bev=.04 if K else .01,seg=B2)
    for f in range(n):
        z=pt+f*hp+.75; al=min(1.75,hp-1.15); 
        if f==n-1 and n>1: al*=.86
        for i in range(nc):
            x=(i+.5)*w/nc; a=.52; F+=[(x-a-.13,-.05,z-.13,x+a+.13,.05,z+al+.13)]; G.append((x-a,-.03,z,x+a,.065,z+al)); Q+=[(x-.03,0,z,x+.03,.085,z+al),(x-a,0,z+al*.62,x+a,.085,z+al*.62+.05)]
            Q.append((x-a-.2,0,z-.2,x+a+.2,.16,z-.1))
            if not ricco: S1+=[(x-a-.52,0,z,x-a-.02,.07,z+al),(x+a+.02,0,z,x+a+.52,.07,z+al)]; continue
            ch=rr.random()<.16; v=[(x-a,x-.01,.10),(x+.01,x+a,.10)] if ch else [(x-a-.55,x-a-.03,.05),(x+a+.03,x+a+.55,.05)]
            for x0,x1,y in v:
                if K: S1.append((x0,y,z,x1,y+.09,z+al))
                else: S1+=[(x0,y,z,x0+.06,y+.045,z+al),(x1-.06,y,z,x1,y+.045,z+al),(x0,y,z,x1,y+.045,z+.07),(x0,y,z+al-.07,x1,y+.045,z+al),(x0,y,z+al*.5-.03,x1,y+.045,z+al*.5+.03)]; S2+=[(x0+.05,y+.008,z+.09+k*.062,x1-.05,y+.034,z+.09+k*.062+.045) for k in range(int((al-.18)/.062))]
            if rr.random()<(.4 if K else .2): D.append((x,z-.1))
    boxes(F,PIE,bev=.03 if K else .008,seg=B2); boxes(G,VET,bev=0); boxes(Q,PIE,bev=0 if not ricco else .012); boxes(S1,pe,bev=.035 if K else .004,seg=3 if K else 1)
    if S2: boxes(S2,pe,bev=0)
    for x,z in D:   # fioriere
        box(x-.5,.10,z,x+.5,.36,z+.2,LEG if K else COP[1],bev=.04 if K else .01,seg=B2); sfere([(x+R(-.42,.42),.23+R(-.06,.08),z+.26+R(-.03,.08),.12,.11,.10) for _ in range(9)],VER[rr.randrange(5) if K else rr.randrange(3)],(10,7)); sfere([(x+R(-.42,.42),.28+R(-.03,.08),z+.33+R(-.03,.06),.045,.045,.045) for _ in range(12)],rr.choice(COP if K else [mat('v_fi','#c8453f',.6),mat('v_fi2','#e6dcd8',.6)]),(8,6))
    # piano terra: portoncini e botteghe
    P1,P2=[],[]
    for i in range(nc):
        x=(i+.5)*w/nc; b=.62 if i%3 else .95; P1.append((x-b-.16,-.03,0,x+b+.16,.07,2.95)); P2.append((x-b,0,.05,x+b,.09,2.78))
    if ricco: boxes(P1,PIE,bev=.03 if K else .01,seg=B2); boxes(P2,LEG if K else FER,bev=.03 if K else 0,seg=B2)
    for _ in range(rr.choice((1,2,2)) if ricco or rr.random()<.7 else 0):   # camini
        x,y=R(.8,w-.8),-d/2+R(-1,1)*d*.28; zt=zc-abs(y+d/2)*math.tan(math.radians(p)); box(x-.3,y-.26,zt-.4,x+.3,y+.26,zt+1.05,c,bev=.06 if K else .01,seg=B2); box(x-.4,y-.36,zt+1.05,x+.4,y+.36,zt+1.2,co,bev=.05 if K else .01,seg=B2)
    if not K and ricco and rr.random()<.7: x=R(1,w-1); tube([(x,-d/2,zc),(x,-d/2,zc+2.1)],.02,FER); [tube([(x-.4,-d/2,zc+q),(x+.4,-d/2,zc+q)],.01,FER) for q in (1.5,1.75,2.0)]
    if ricco and rr.random()<.55:   # abbaino
        x=R(1.6,w-1.6); y=-d*.2; zt=h+(d*.2)*math.tan(math.radians(p)); box(x-.62,y-1.6,zt-.3,x+.62,y+.05,zt+1.15,c,bev=.05 if K else .01,seg=B2); box(x-.36,y,zt+.28,x+.36,y+.09,zt+.98,VET,bev=0); box(x-.85,y-1.7,zt+1.12,x+.85,y+.35,zt+1.28,co,bev=.07 if K else .01,seg=B2)
box(-900,-900,Z-1,900,900,Z,STR if not K else COL[2],bev=0)
if K: box(-60,-9,Z,80,-1,Z+.03,STR,bev=0); box(-12,-1,Z,-1,40,Z+.03,COL[0],bev=0)
# ---------- dall'altra parte della strada: di fronte al balcone i tetti sono piu' bassi e si vede lontano
x=-46.; ALT={0:11.6,1:9.3,2:12.4,3:9.9,4:8.9,5:12.0,6:9.6}; k=0; F=[]
while x<62: F.append((x,R(7.5,11.5))); x+=F[-1][1]+.02
for x,w in F:
    m=x+w/2; h=9.0+R(-.3,.4) if 3<m<15.5 else 10.4+R(-.6,1.1) if -8<m<=3 else R(9.4,13.6)
    with at(x,-9.2,Z): casa(w,R(9,11),h,k*3+1); k+=1
# ---------- a ovest il cortile con gli alberi e le case che lo chiudono
y=-6.
while y<40:
    w=R(8,11)
    with at(-13,y+w,Z,-90): casa(w,R(8,10),R(9.2,12.2),k*3+2); k+=1; y+=w+.02
def albero(x,y,z,q,c):
    cyl(x,y,z-.3,z+2.6*q,.17*q,TRO,seg=12)
    if K: sfere([(x,y,z+4.*q,1.7*q,1.7*q,1.8*q),(x+.9*q,y+.3*q,z+3.2*q,1.1*q,1.1*q,1.1*q),(x-.8*q,y-.4*q,z+3.4*q,1.1*q,1.1*q,1.1*q)],c,(32,20))
    else: sfere([(x+R(-1.6,1.6)*q,y+R(-1.6,1.6)*q,z+4.2*q+R(-1.6,1.8)*q,R(.35,.75)*q,R(.35,.75)*q,R(.3,.55)*q) for _ in range(110)],c,(8,6)); foglie([(x,y,z+4.3*q,2.3*q,2.3*q,2.3*q),(x+.9*q,y,z+3.4*q,1.6*q,1.6*q,1.4*q)],c,5000,.13*q)
for x_,y_,q in ((-6.5,1.5,1.25),(-8.5,8,1.5),(-5.5,14,1.1),(-9,20,1.3)): albero(x_,y_,Z,q,VER[k%5]); k+=1
# ---------- gli altri isolati, solo tetti e ultimi piani
for i in range(230):
    a,d_=R(125,345),28+R(0,1)**1.35*250; x,y=7+d_*math.cos(math.radians(a)),-1+d_*math.sin(math.radians(a))
    if y>-26 and x>-28: continue
    with at(x,y,Z+(0 if d_<150 else R(-1,3)),rr.choice((0,90,180,270))+R(-7,7)): casa(R(8,15),R(8,12),R(8.4,13.4) if d_>45 else R(8,11),rr.randrange(7),ricco=False)
for i in range(26):
    a,d_=R(130,340),R(35,170); x,y=7+d_*math.cos(math.radians(a)),-1+d_*math.sin(math.radians(a))
    if y<-26 or x<-28: albero(x,y,Z+2,R(1.7,2.6),rr.choice(VER))
def merli(cx,cy,z,r,n,m,q=1.,tondo_=False):
    L=[]
    if tondo_: L=[(cx+r*math.cos(t*math.tau/n)-.45*q,cy+r*math.sin(t*math.tau/n)-.45*q,z,cx+r*math.cos(t*math.tau/n)+.45*q,cy+r*math.sin(t*math.tau/n)+.45*q,z+1.3*q) for t in range(n)]
    else:
        for t in range(n):
            u=-r+2*r*t/(n-1)
            for X,Y in ((u,-r),(u,r),(-r,u),(r,u)): L.append((cx+X-.4*q,cy+Y-.4*q,z,cx+X+.4*q,cy+Y+.4*q,z+1.2*q))
    boxes(L,m,bev=.12*q if K else .02,seg=B2)
# cupola con lanterna
a=math.radians(287); X,Y=7+135*math.cos(a),-1+135*math.sin(a); box(X-17,Y-13,Z,X+17,Y+13,Z+21,PIA,bev=.5 if K else .05,seg=B2); cyl(X,Y,Z+20,Z+31,10.2,PIA,seg=64,bev=.3); cyl(X,Y,Z+30.4,Z+31.6,11,PIA,seg=64,bev=.3)
sfere([(X,Y,Z+31.2,10.2,10.2,12.4)],CUP,(64,40)); boxes([(X+10.15*math.cos(t*math.tau/16)-.55,Y+10.15*math.sin(t*math.tau/16)-.55,Z+23,X+10.15*math.cos(t*math.tau/16)+.55,Y+10.15*math.sin(t*math.tau/16)+.55,Z+28.5) for t in range(16)],VET,bev=.1)
for t in range(16): tube([(X+(10.25*math.cos(e_))*math.cos(t*math.tau/16),Y+(10.25*math.cos(e_))*math.sin(t*math.tau/16),Z+31.2+12.45*math.sin(e_)) for e_ in np.linspace(0,1.42,14)],.22 if K else .14,PIA if K else CUP)
cyl(X,Y,Z+43,Z+46.6,1.7,PIA,seg=32,bev=.1); sfere([(X,Y,Z+46.6,1.9,1.9,2.2),(X,Y,Z+49.4,.35,.35,.35)],CUP,(32,20))
# torre civica con i merli e l'orologio
a=math.radians(258); X,Y=7+84*math.cos(a),-1+84*math.sin(a); box(X-2.7,Y-2.7,Z,X+2.7,Y+2.7,Z+27,MAT_,bev=.25 if K else .03,seg=B2); box(X-3.1,Y-3.1,Z+25.6,X+3.1,Y+3.1,Z+27.2,MAT_,bev=.2 if K else .03,seg=B2); merli(X,Y,Z+27.2,2.75,5,MAT_)
with at(X,Y+2.72,Z+21.5): sfere([(0,0,0,1.25,.12,1.25)],PIA,(40,20)); boxes([(-.06,.08,0,.06,.2,.95),(0,.08,-.06,.62,.2,.06)],FER,bev=0)
# colline, castello e montagne
def collina(x,y,a,b,h,m): sfere([(x,y,Z-1,a,b,h)],m,(96,48))
a=math.radians(229); X,Y=7+330*math.cos(a),-1+330*math.sin(a); collina(X,Y,150,110,62,COL[0]); collina(X-120,Y+60,130,100,38,COL[1])
def su(x,y): q=1-((x-X)/150)**2-((y-Y)/110)**2; return Z-1+62*max(q,0)**.5
with at(X,Y,0,-41): 
    top=Z+57; box(-34,-12,top-14,34,12,top+7,PIA if K else MAT_,bev=.8 if K else .05,seg=B2); merli(-24,2,top+7,9,7,PIA if K else MAT_,1.6); box(-34,10,top-14,-14,22,top+3,PIA if K else MAT_,bev=.6 if K else .05,seg=B2)
    cyl(22,8,top-14,top+17,8,PIA if K else MAT_,seg=48,bev=.4); merli(22,8,top+17,7.3,14,PIA if K else MAT_,1.6,True)
    if K: cyl(22,8,top+18.4,top+30,7,COP[2],r2=.2,seg=48,bev=0); box(-9,4,top+7,9,12,top+15,INT[1],bev=.8,seg=4)
    else: box(-9,-4,top+7,9,8,top+13,MAT_,bev=.05)
L=[]
for i in range(260 if K else 900):
    x,y=X+R(-1,1)*138,Y+R(-1,1)*100; q=(x-X)**2/150**2+(y-Y)**2/110**2
    if q<.9 and not (abs(x-X)<44 and abs(y-Y)<40): e_=R(4,7.5) if K else R(2.6,5.4); L.append((x,y,su(x,y)+e_*.4,e_,e_,e_*1.05))
for j in range(4): sfere(L[j::4],VER[j],(20,12) if K else (8,6)); K or foglie(L[j::4],VER[(j+1)%5],150,.85)
for i in range(15):
    t=128+i*15.5+R(-4,4); d_=R(1100,2300); collina(7+d_*math.cos(math.radians(t)),d_*math.sin(math.radians(t)),d_*R(.2,.34),d_*R(.2,.34),d_*R(.065,.12)*(1 if K else .9),MON[i%3])
if K:   # nuvole
    for k in range(16):
        t_=120+k*15+R(-6,6); d_=R(260,420); x,y=7+d_*math.cos(math.radians(t_)),d_*math.sin(math.radians(t_)); z=R(95,215); w=R(17,32); t=math.radians(t_+90); sfere([(x+math.cos(t)*o*w,y+math.sin(t)*o*w,z+q*w*.25,w*q*.62,w*q*.5,w*q*.52) for o,q in ((-1.05,.55),(-.45,.85),(.2,1.0),(.8,.72),(1.3,.45))],mat('v_nu','#ffffff',1,emit='#fff4f6',estr=.25),(48,30))
# ---------- cielo, foschia e sole
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new; tc=N('ShaderNodeTexCoord'); b=N('ShaderNodeBackground'); o=N('ShaderNodeOutputWorld'); L(b.outputs[0],o.inputs[0])
if K:
    sx=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'],sx.inputs[0]); cr=N('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].color=srgb('#fff0e2'); e[1].color=srgb('#b9d4f7'); e[1].position=.75
    for p_,c in ((.16,'#f7e2ee'),(.42,'#cfdff8')): q=e.new(p_); q.color=srgb(c)
    L(sx.outputs['Z'],cr.inputs[0]); L(cr.outputs[0],b.inputs[0]); b.inputs[1].default_value=.95
else:
    mp=N('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.radians(75)); L(tc.outputs['Generated'],mp.inputs[0]); e=N('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(B+'assets/hdri/cielo.hdr'); L(mp.outputs[0],e.inputs[0])
    v=N('ShaderNodeVectorMath'); v.operation='MINIMUM'; v.inputs[1].default_value=(2.2,2.2,2.2); L(e.outputs[0],v.inputs[0]); L(v.outputs[0],b.inputs[0]); b.inputs[1].default_value=1.0
hz=(.80,.86,.98) if K else (.62,.72,.86); sc=1500
for m in bpy.data.materials:   # le cose lontane sfumano nell'aria
    if not m.name.startswith('v_') or not m.use_nodes: continue
    nt=m.node_tree; out=[q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'][0]; l0=out.inputs[0].links[0].from_socket; N=nt.nodes.new; L=nt.links.new; c=N('ShaderNodeCameraData'); d=N('ShaderNodeMath'); d.operation='DIVIDE'; d.inputs[1].default_value=-sc; L(c.outputs['View Distance'],d.inputs[0]); x=N('ShaderNodeMath'); x.operation='EXPONENT'; L(d.outputs[0],x.inputs[0])
    em=N('ShaderNodeEmission'); em.inputs[0].default_value=(*hz,1); em.inputs[1].default_value=1.; mx=N('ShaderNodeMixShader'); L(x.outputs[0],mx.inputs[0]); L(em.outputs[0],mx.inputs[1]); L(l0,mx.inputs[2]); L(mx.outputs[0],out.inputs[0])
l=bpy.data.lights.new('sun','SUN'); l.energy=3.3 if K else 4.6; l.angle=math.radians(12 if K else 1); l.color=srgb('#fff0d8')[:3]; ob=bpy.data.objects.new('sun',l); a,el=math.radians(150 if K else 128),math.radians(42); ob.rotation_euler=Vector((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el))).to_track_quat('Z','Y').to_euler(); s.collection.objects.link(ob)
def scatta(W_,camera,file,spp=24):
    render.setup(*W_,spp,groups=False); s.cycles.use_denoising=True; s.cycles.max_bounces=3; s.cycles.diffuse_bounces=2; camera.data.clip_start=.3; camera.data.clip_end=6000; s.view_settings.view_transform='Raw'; s.render.image_settings.media_type='IMAGE'
    s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='16'; s.render.filepath=file; t=time.time(); bpy.ops.render.render(write_still=True); print('fatto',round(time.time()-t),len(bpy.data.objects),flush=True)
LUCE={True:2.13,False:2.62}   # quanta luce entra: la stessa per cui sono tarate le esposizioni delle stanze
def irr(a):   # luce che arriva su una facciata rivolta a sud
    h,w=a.shape[:2]; v,u=np.mgrid[0:h,0:w]; el=np.pi*(.5-(v+.5)/h); az=np.pi*(1-2*(u+.5)/w)+math.pi/2; k=np.maximum(-np.cos(el)*np.sin(az),0)*np.cos(el)*np.pi/h*2*np.pi/w; return (a*k[...,None]).sum((0,1))
def leggi(p):
    c=OpenEXR.File(p).parts[0].channels; k=[q for q in c if q in('RGB','RGBA')]; return np.nan_to_num((c[k[0]].pixels[...,:3] if k else np.stack([c[q].pixels for q in 'RGB'],-1)).astype(np.float32))
if __name__=='__main__':
    n='paesaggio' if K else 'veduta'; import OpenEXR,cv2
    if len(sys.argv)>2: scatta((960,640),render.cam(9.4,-.9,1.6,float(sys.argv[2]),pano=False,fov=88,pitch=-6),B+f'out/pv_{n}_{sys.argv[2]}.exr',16)   # prova: una vista sola
    else:   # tutto il giro in piccolo, per la luce; in grande solo la parte che si vede dalle finestre (sud e ovest)
        W_=int(sys.argv[1]) if len(sys.argv)>1 else 6144; c=render.cam(8.,-1.3,1.6,90); f=B+f'out/{n}_'; scatta((1024,512),c,f+'0.exr',32); r=s.render; r.use_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=.0,1.,.2,.86
        u=lambda az:(.5-(az-90)/360)%1   # colonna di un azimut
        P_=leggi(f+'0.exr'); E=irr(P_); G=cv2.resize(P_,(W_,W_//2),interpolation=cv2.INTER_LINEAR); y0,y1=int(.14*W_/2),int(.80*W_/2)
        for a0,a1 in ((u(350),1.),(0.,u(125)-0.)) if u(350)>u(125) else ((u(350),u(125)),):
            r.border_min_x,r.border_max_x=a0,a1; scatta((W_,W_//2),c,f+'1.exr',16); H=leggi(f+'1.exr'); x0,x1=int(a0*W_)+2,int(a1*W_)-2; G[y0+2:y1-2,x0:x1]=H[y0+2:y1-2,x0:x1]
        q=LUCE[K]/E.mean(); G=np.minimum(G*q,12); print('luce',E,q,G.shape); OpenEXR.File({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},{'RGB':OpenEXR.Channel(G.astype(np.float16))}).write(B+f'assets/hdri/{n}.exr')

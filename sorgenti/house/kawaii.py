"""oggetti e arredi kawaii (personaggi originali) e mobili per la cameretta a 3 e 6 anni.
Ogni pezzo guarda verso -y; r = rotazione in gradi attorno alla verticale."""
from nuovi import *
from furn import _fin,_fin2
import lib
INK_='#2c2422'
def pal(x,y,z,a,b,c,m,r=0,rx=0,ry=0,seg=28):
    with at(x,y,z,r,rx=rx,ry=ry):
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg if not GEO else 12,v_segments=(seg*2//3) if not GEO else 8,radius=1)
        for v in bm.verts: v.co=Vector((v.co.x*a,v.co.y*b,v.co.z*c))
        return _fin(bm,'ball',m,True)
def pelo(c): return tmat('pl'+c,'curly_teddy_natural',.17,gray=True,val=1.5,tint=c,sheen=.6,nor=1.1,spec=.1)
def liscio(c): return mat('li'+c,c,.42,coat=.15)
def corpo(a,b,h,m,k=.55,n=2.35,seg=44,name='mochi'):
    """superellissoide con la base schiacciata, appoggiato a z=0; restituisce la y della superficie davanti"""
    c=h/(1+k); bm=bmesh.new(); s_=seg if not GEO else 14; bmesh.ops.create_uvsphere(bm,u_segments=s_,v_segments=s_*2//3,radius=1)
    for v in bm.verts:
        p=v.co; t=(abs(p.x)**n+abs(p.y)**n+abs(p.z)**n)**(-1/n); z=p.z*t; z=z if z>-k*.72 else -k*.72-(k*.28)*(1-math.exp(-(-k*.72-z)/(k*.28))); v.co=Vector((p.x*t*a,p.y*t*b,(z+k)*c))
    _fin(bm,name,m,True)
    return lambda x,z:-b*max(0,1-abs(x/a)**n-abs((z/c-k))**n)**(1/n)
def ell(a,b,c,cx=0,cy=0,cz=0): return lambda x,z:cy-b*math.sqrt(max(0,1-((x-cx)/a)**2-((z-cz)/c)**2))
def viso(S,ez,e,u='w',s=None,gu='#e59c90',ch=True,cx=0):
    """occhi a distanza 2e, bocca e guance sulla superficie S(x,z); u: w, sorriso, dorme, triste, rabbia, o"""
    if GEO: return
    r=s or e*.25; k=mat('occhi',INK_,.18,coat=.6); w=mat('luce','#ffffff',.3); gm=mat('gu'+gu,gu,.9)
    def su(x,z): d=.004; return math.degrees(math.atan2(S(x+d,z)-S(x-d,z),2*d))
    lin=lambda P,t:tube([(x,S(x,z)-t*.25,z) for x,z in P],t,k,seg=8,smooth_curve=True)
    for q in (-1,1):
        x=cx+q*e
        if u=='dorme': lin([(x-r*1.5,ez+r*.1),(x-r*.8,ez-r*.6),(x,ez-r*.85),(x+r*.8,ez-r*.6),(x+r*1.5,ez+r*.1)],r*.26)
        else:
            pal(x,S(x,ez)+r*.12,ez,r,r*.42,r*1.18,k,r=su(x,ez),seg=20); pal(x-r*.30,S(x-r*.3,ez+r*.45)-r*.27,ez+r*.45,r*.32,r*.10,r*.32,w,r=su(x,ez),seg=12)
        if u=='rabbia': lin([(x-q*r*1.3,ez+r*1.5),(x+q*r*1.1,ez+r*2.3)],r*.26)
        if u=='triste': lin([(x-q*r*1.2,ez+r*2.4),(x+q*r*1.2,ez+r*1.7)],r*.22)
        if ch: xx=cx+q*(e+r*2.1); zz=ez-r*1.75; pal(xx,S(xx,zz)+r*.10,zz,r*1.25,r*.30,r*.78,gm,r=su(xx,zz),seg=18)
    z=ez-r*1.5; f=r*.24
    if u in ('w','dorme'): [lin([(cx+q*r*.95*t,z-r*.62*math.sin(math.pi*t)) for t in (0,.2,.4,.6,.8,1)],f) for q in (-1,1)]
    elif u=='o': pal(cx,S(cx,z-r*.4)+r*.1,z-r*.4,r*.55,r*.3,r*.75,k,seg=16)
    elif u in ('triste','rabbia'): lin([(cx+r*1.1*t,z-r*.9+r*.7*math.cos(math.pi/2*t)) for t in (-1,-.6,-.25,.25,.6,1)],f)
    else: lin([(cx+r*1.3*t,z-r*.75*math.cos(math.pi/2*t)) for t in (-1,-.6,-.25,.25,.6,1)],f)
def orecchio(x,z,w,h,y,t,m,mi=None,inc=0):
    """triangolo arrotondato da gatto, con l'interno rosa"""
    with at(x,y,z,0,ry=inc):
        prism(fillet([(-w/2,-h*.25,w*.10),(w/2,-h*.25,w*.10),(w*.06,h,w*.17)],5),-t/2,t/2,m,r=min(t*.45,w*.12),name='orecchio')
        if mi and not GEO: prism(fillet([(-w*.24,h*.02,w*.05),(w*.24,h*.02,w*.05),(w*.04,h*.66,w*.09)],4),-t/2-.0012*max(1,w/.05),-t/2+t*.3,mi,r=t*.10,name='orecchio')
def mochi(x,y,z,r=0,w=.16,k='gatto',c='#f3ece0',u='w',m=None,sq=.80):
    """peluche a forma di mochi, largo w"""
    a=w/2; b=a*.90; h=w*sq; m=m or pelo(c); ro=mat('orr','#e8b3a6',.9)
    with at(x,y,z,r):
        S=corpo(a,b,h,m); ez=h*.50; e=a*.40
        if k=='gatto': [orecchio(q*a*.52,h*.84,a*.56,a*.44,0,a*.24,m,ro,q*14) for q in (-1,1)]; [pal(q*a*.42,S(q*a*.42,h*.08)-a*.02,h*.10,a*.18,a*.16,a*.13,m,seg=18) for q in (-1,1)]; tube([(a*.55,b*.78,h*.14),(a*.95,b*.95,h*.22),(a*1.10,b*.60,h*.42)],a*.12,m,seg=14,smooth_curve=True)
        if k=='coniglio':
            for q in (-1,1): pal(q*a*.32,.0,h*1.18,a*.17,a*.11,h*.42,m,ry=q*9); pal(q*a*.335,-a*.075,h*1.19,a*.09,a*.05,h*.30,ro,ry=q*9,seg=18)
            pal(0,b*.95,h*.22,a*.24,a*.22,a*.24,pelo('#fbf6ec'))
        if k=='orso': [(pal(q*a*.62,0,h*.90,a*.27,a*.16,a*.27,m),pal(q*a*.62,-a*.10,h*.90,a*.16,a*.09,a*.16,ro if c!='#b9977a' else pelo('#e3cba6'),seg=18)) for q in (-1,1)]
        if k=='rana':
            for q in (-1,1): pal(q*a*.46,-b*.18,h*.97,a*.27,a*.24,a*.26,m)
            T=ell(a*.27,a*.24,a*.26,0,-b*.18,h*.97)
            for q in (-1,1):
                if not GEO: pal(q*a*.46,T(0,h*.97)+a*.02,h*.98,a*.13,a*.06,a*.155,mat('occhi',INK_,.18,coat=.6),seg=20); pal(q*a*.46-a*.04,T(0,h*.97)-a*.035,h*.98+a*.06,a*.045,a*.02,a*.045,mat('luce','#ffffff',.3),seg=12)
            if not GEO: k_=mat('occhi',INK_,.18,coat=.6); tube([(a*.42*t,S(a*.42*t,h*.60-a*.16*math.cos(math.pi/2*t))-a*.008,h*.60-a*.16*math.cos(math.pi/2*t)) for t in (-1,-.6,-.2,.2,.6,1)],a*.028,k_,seg=8,smooth_curve=True); [pal(q*a*.62,S(q*a*.62,h*.52)+a*.02,h*.52,a*.13,a*.05,a*.08,mat('gu#e59c90','#e59c90',.9),r=q*34,seg=16) for q in (-1,1)]
            return
        if k=='pulcino':
            be=liscio('#e2954a'); pal(0,S(0,h*.44)-a*.03,h*.44,a*.13,a*.13,a*.08,be,seg=18); [pal(q*a*.95,.0,h*.40,a*.12,a*.30,a*.22,m,ry=q*20) for q in (-1,1)]; [tube([(0,0,h*.96),(q*a*.10,0,h*1.08),(q*a*.22,-a*.03,h*1.13)],a*.035,m,seg=8,smooth_curve=True) for q in (-1,.2,1)]
            viso(S,h*.56,e,'x',a*.10); return
        if k=='axolotl':
            br=pelo('#d9786f')
            for q in (-1,1):
                for j,(dz,l,an) in enumerate(((.86,.52,52),(.66,.62,18),(.46,.52,-14))): an=math.radians(an); p0=(q*a*.72,.02*a,h*dz); p1=(q*(a*.72+l*a*math.cos(an)),a*.10,h*dz+l*a*math.sin(an)); tube([p0,((p0[0]+p1[0])/2,a*.12,(p0[2]+p1[2])/2+a*.05),p1],a*.085,br,seg=12,smooth_curve=True); pal(*p1,a*.12,a*.10,a*.12,br,seg=14)
            tube([(0,b*.8,h*.25),(0,b*1.35,h*.22),(a*.25,b*1.8,h*.18)],a*.20,m,seg=16,smooth_curve=True); u='sorriso'
        if k=='fantasma': [pal(q*a*.95,-b*.2,h*.45,a*.18,a*.16,a*.13,m,ry=q*-30) for q in (-1,1)]
        viso(S,ez,e,u)
def capibara(x,y,z,r=0,s=1,frutto=True,u='dorme'):
    """capibara serafico con lo yuzu in testa; lunga 50 cm con s=1"""
    m=pelo('#b98d68'); sc=pelo('#96694a'); k=mat('occhi',INK_,.18,coat=.6)
    with at(x,y,z,r,s_=s):
        with at(0,.07,0): corpo(.135,.205,.225,m,k=.8,n=2.7)
        with at(0,-.165,.055): T=corpo(.082,.115,.150,m,k=.8,n=3.0,name='testa')
        pal(0,-.272,.115,.058,.022,.045,sc,seg=22)
        for q in (-1,1):
            pal(q*.052,-.10,.205,.024,.016,.026,sc,seg=16); pal(q*.080,-.09,.026,.036,.060,.028,sc,seg=18); pal(q*.095,.20,.028,.044,.060,.030,sc,seg=18)
            if not GEO: pal(q*.020,-.292,.128,.0065,.004,.0085,k,seg=10); tube([(q*.0795,-.205+d_,.150+h_) for d_,h_ in ((-.016,.002),(-.006,-.004),(.006,-.004),(.016,.002))],.0030,k,seg=8,smooth_curve=True); pal(q*.074,-.232,.122,.006,.017,.011,mat('gu#e59c90','#e59c90',.9),seg=14)
        if not GEO: tube([(-.022,-.293,.098),(-.010,-.2955,.090),(0,-.295,.097),(.010,-.2955,.090),(.022,-.293,.098)],.0026,k,seg=8,smooth_curve=True)
        if frutto: pal(0,-.150,.232,.036,.036,.031,mat('yuzu','#e8b23c',.55,bump=.35,bscale=260)); pal(.012,-.150,.264,.016,.007,.0035,mat('fogl','#6f8a55',.5),ry=-18,seg=14); cyl(0,-.150,.258,.268,.002,g('walnut'),seg=8,bev=0)
def onigiri(x,y,z,r=0,rx=0,w=.36,u='w',m=None):
    """cuscino (o timer) a forma di onigiri"""
    m=m or tmat('riso','rough_linen',.35,gray=True,val=1.95,tint='#f8f3e9',sheen=.3,spec=.1); t=w*.17
    with at(x,y,z,r,rx=rx):
        prism(fillet([(-.52*w,0,.19*w),(.52*w,0,.19*w),(0,.92*w,.22*w)],9),-t,t,m,r=w*.125,k=6,name='onigiri')
        box(-.17*w,-t-.004,-.003*w,.17*w,t+.004,.30*w,tmat('nori','rough_linen',.3,gray=True,val=.75,tint='#37463d',sheen=.3) if w>.15 else mat('noril','#2f3d35',.5),bev=.05*w,seg=4,smooth=True); viso(lambda a,b:-t,.44*w,.135*w,u,.036*w)
def nuvola(x,y,z=0,r=0,s=1,m=None,u='w'):
    """pouf a nuvola"""
    m=m or tmat('nuv','curly_teddy_natural',.45,gray=True,val=1.75,tint='#f7f1e7',sheen=.6,nor=1.3)
    with at(x,y,z,r,s_=s):
        corpo(.30,.235,.33,m,k=.75,n=2.3); S=ell(.30,.235,.19,0,0,.14)
        for a,b,h,px,py in ((.175,.18,.235,-.235,.02),(.18,.185,.25,.235,.01),(.165,.16,.40,-.10,.05),(.155,.15,.37,.12,.045)):
            with at(px,py): corpo(a,b,h,m,k=.8,n=2.2)
        viso(lambda a,b:-.235*max(0,1-abs(a/.30)**2.3-abs(b/(.33/1.75)-.75)**2.3)**(1/2.3),.155,.072,u,.0185)
def cappello(R,H,z,m,mp,n=9,seed=1,pr=None,rp=.17):
    """cappello di fungo con i puntini"""
    pr=pr or [(0,z),(R*.62,z-.004*R),(R*.94,z+.02*H),(R,z+.14*H)]+[(R*math.cos(t),z+.14*H+.86*H*math.sin(t)) for t in [math.pi/2*i/12 for i in range(1,12)]]+[(0,z+H)]
    o=lathe(pr,m,seg=56,ang=80,name='fungo')
    if not GEO:
        rr=random.Random(seed); P=[(0,1.45,1.15)]+[(2*math.pi*i/4+.3,.80,1.0) for i in range(4)]+[(2*math.pi*i/7+.1,.28,.8) for i in range(7)]
        for a,e,q in P: q*=R*rp*rr.uniform(.85,1.1); cx,cz=R*math.cos(e),z+.14*H+.86*H*math.sin(e); d=Vector((math.cos(e)/R,math.sin(e)/(.86*H))).normalized(); pal((cx-d.x*q*.62)*math.cos(a),(cx-d.x*q*.62)*math.sin(a),cz-d.y*q*.62,q*.92,q*.92,q*.92,mp,seg=18)
    return o
def fungolamp(x,y,z,s=1,c='#dd9a8a',p=3,u='w',r=0):
    """lampada a fungo, alta 20 cm con s=1"""
    with at(x,y,z,r,s_=s):
        g_=nosample(paper('gambo','#fff1df',1.5,'#ffd9ac')); lathe([(0,0),(.040,0),(.046,.006),(.040,.045),(.034,.09),(.036,.115)],g_,seg=40,ang=80).lightgroup='lamp'
        o=cappello(.088,.095,.105,nosample(paper('capp'+c,c,.42,c)),nosample(paper('punti','#fff6ea',.8,'#ffe9cf'))); o.lightgroup='lamp'; viso(lambda a,b:-math.sqrt(max(0,.041**2-a*a)),.058,.0155,u,.0048); warm(p,0,-.075,.07,.03)
def fungosgab(x,y,c,r=0,h=.30,u='w'):
    """sgabello basso a fungo per bambini"""
    with at(x,y,0,r):
        k=h/.30; w=mat('gambow','#f2e7d6',.6); lathe([(0,0),(.105,0),(.112,.012*k),(.090,.08*k),(.080,.15*k),(.088,.215*k)],w,seg=48,ang=80)
        pr=[(0,.205*k),(.12,.202*k),(.168,.206*k),(.182,.222*k),(.176,.248*k),(.150,.274*k),(.105,.292*k),(.05,.299*k),(0,.30*k)]; lathe(pr,tmat('fu'+c,'rough_linen',.4,gray=True,val=1.7,tint=c,sheen=.35,spec=.12),seg=64,ang=80)
        if not GEO: [pal(R_*math.cos(a),R_*math.sin(a),z*k,q,q,q*.35,tmat('fud','rough_linen',.4,gray=True,val=1.9,tint='#f8f1e4',sheen=.3),seg=20) for R_,z,q,n in ((0,.297,.036,1),(.092,.291,.026,5),(.160,.258,.022,9)) for a in [2*math.pi*i/n+.2 for i in range(n)]]
        viso(lambda a,b:-math.sqrt(max(0,.0835**2-a*a)),.115*k,.030,u,.0085)
def gattolamp(x,y,z,r=0,s=1,p=3,u='dorme'):
    """lucina notturna in silicone a forma di gatto"""
    m=nosample(paper('gattol','#fff3e2',.55,'#ffdcb2'))
    with at(x,y,z,r,s_=s):
        k=len(bpy.data.objects); S=corpo(.066,.060,.118,m,k=.55); [orecchio(q*.036,.100,.040,.030,0,.020,m,None,q*13) for q in (-1,1)]
        for o in list(bpy.data.objects):
            if o.data and o.type=='MESH' and o.data.materials and o.data.materials[0]==m: o.lightgroup='lamp'; o.visible_shadow=False
        viso(S,.058,.026,u,.0065); warm(p*.8,0,0,.05,.05)
def boba(x,y,z,s=1,r=0,c='#d9b592',u='w'):
    """bicchiere di te' con le perle, di peluche"""
    with at(x,y,z,r,s_=s):
        lathe([(0,0),(.040,0),(.045,.006),(.057,.135),(.055,.142)],pelo(c),seg=44,ang=80); lathe([(.052,.136),(.063,.138),(.066,.147),(.062,.156),(.045,.172),(0,.180)],pelo('#fbf5ea'),seg=44,ang=80); tube([(.010,0,.17),(.022,0,.245)],.0085,liscio('#cf8276'),seg=14)
        if not GEO: rr=random.Random(3); [pal(.0455*math.cos(a)*(1+zz*1.6),.0455*math.sin(a)*(1+zz*1.6),zz,.0085,.0085,.0085,liscio('#5b4035'),seg=12) for i in range(26) for a,zz in ((i*2*math.pi/13+(i//13)*.24+rr.uniform(-.05,.05),.016+(i//13)*.019+rr.uniform(-.002,.002)),)]
        viso(lambda a,b:-math.sqrt(max(0,(.045+b*.09)**2-a*a)),.088,.021,u,.0058)
def tazzag(x,y,z,c='#e7dccb',r=0,u='w'):
    """tazza con le orecchie da gatto"""
    m=mat('cu'+c,c,.35)
    with at(x,y,z,r):
        lathe([(0,0),(.024,0),(.036,.016),(.0385,.060),(.0355,.060),(.032,.02),(0,.012)],m,seg=36,name='cup'); [orecchio(q*.0215,.0585,.021,.017,-.0290,.006,m,None,q*8) for q in (-1,1)]; tube([(.036,.004,.047),(.058,.006,.044),(.058,.006,.022),(.035,.004,.018)],.0042,m,seg=10,smooth_curve=True); viso(lambda a,b:-math.sqrt(max(0,(.0362+b*.03)**2-a*a)),.034,.0125,u,.0034)
def maneki(x,y,z,r=0,s=1):
    """gatto portafortuna, alto 16 cm con s=1"""
    m=liscio('#f6f0e4'); ro=liscio('#cf7f72'); oro=mat('oro','#c9a04e',.3,.8)
    with at(x,y,z,r,s_=s):
        corpo(.050,.046,.095,m,k=.7); 
        with at(0,0,.074): S=corpo(.047,.042,.072,m,k=.75,n=2.4,name='testa'); viso(S,.036,.018,'dorme',.0052)
        [orecchio(q*.028,.136,.028,.024,0,.013,m,ro,q*13) for q in (-1,1)]; tube([(.040,-.014,.075),(.060,-.020,.095),(.058,-.024,.125)],.0125,m,seg=14,smooth_curve=True); pal(.058,-.025,.129,.0155,.0145,.0155,m,seg=18); [pal(q*.022,-.040,.010,.015,.017,.010,m,seg=16) for q in (-1,1)]
        lathe([(.034,.072),(.040,.076),(.034,.081)],ro,seg=36); pal(0,-.043,.071,.0085,.0085,.0085,oro,seg=16); loft([(-.012,-.047,.013,.002,.022,2),(-.012,-.0465,.016,.002,.040,2),(-.012,-.045,.011,.002,.058,2)],oro,seg=22)
def pantofole(x,y,r=0,c='#e6b7ab'):
    m=pelo(c); ro=mat('orr','#e8b3a6',.9)
    with at(x,y,0,r):
        for q in (-1,1):
            with at(q*.062,q*.012,.012,q*-5):
                box(-.044,-.125,-.012,.044,.125,.002,g('linenw'),bev=.01,seg=3); pal(0,-.055,.018,.047,.070,.045,m); pal(0,.06,.004,.043,.066,.012,m)
                S=ell(.047,.070,.045,0,-.055,.018); [pal(w*.018,-.035,.075,.010,.007,.032,m,ry=w*10,rx=-16) for w in (-1,1)]; viso(S,.030,.015,'w',.0040)
def poltronaorso(x,y,r=0,c='#cfa67c'):
    """poltroncina avvolgente con le orecchie da orso"""
    m=tmat('orsop','curly_teddy_natural',.45,gray=True,val=1.45,tint=c,sheen=.6,nor=1.4); l=tmat('orsol','curly_teddy_natural',.45,gray=True,val=1.7,tint='#efe0c6',sheen=.6,nor=1.2); o=g('oak')
    with at(x,y,0,r):
        [cyl(a,b,0,.10,.018,o,r2=.026) for a in (-.24,.24) for b in (-.22,.22)]
        with at(0,0,.09): corpo(.345,.335,.25,m,k=.95,n=2.8)
        with at(0,-.055,.29): corpo(.235,.245,.15,l,k=.9,n=2.6)
        P=[(.300*math.cos(a),.02+.275*math.sin(a),.43+.07*max(0,math.sin(a))) for a in [math.radians(-32+t*244/18) for t in range(19)]]; tube(P,.092,m,seg=26,smooth_curve=True); [pal(*p,.094,.094,.092,m) for p in (P[0],P[-1])]
        with at(0,.265,.40,0,rx=-7): S=corpo(.305,.105,.47,m,k=.8,n=2.6); viso(S,.300,.105,'w',.021)
        for q in (-1,1): pal(q*.225,.30,.880,.085,.050,.085,m); pal(q*.225,.262,.880,.050,.025,.050,l)
def tappetofiore(cx,cy,a,b,m,n=8,th=.028,k=.11,centro=None,r=0):
    """tappeto a petali (o a nuvola, con pochi lobi)"""
    P=[]
    for i in range(n*14): t=2*math.pi*i/(n*14); q=1-k+k*1.6*abs(math.sin(n*t/2))**.75; P.append((a*q*math.cos(t),b*q*math.sin(t)))
    bm=bmesh.new(); l=bm.loops.layers.uv.verify(); f0=.016
    with at(cx,cy,0,r):
        G=[[bm.verts.new((x*s,y*s,z)) for x,y in P] for s,z in ((1-f0/a*.35,0),(1-f0/a*.05,th*.2),(1,th*.45),(1-f0/a*.12,th*.72),(1-f0/a*.5,th*.92),(1-f0/a*1.1,th))]
        for u,v in zip(G,G[1:]):
            for i in range(len(P)): j=(i+1)%len(P); bm.faces.new((u[i],u[j],v[j],v[i]))
        c=bm.verts.new((0,0,th))
        for i in range(len(P)): bm.faces.new((G[-1][i],G[-1][(i+1)%len(P)],c))
        for f in bm.faces:
            f.smooth=True
            for lp in f.loops: lp[l].uv=(lp.vert.co.x,lp.vert.co.y)
        from lib import _finish; _finish(bm,'rug',m,uv=False)
        if centro: lathe([(0,th),(a*.30,th),(a*.30,th+.004),(a*.28,th+.007),(0,th+.008)],centro,seg=64)
def festone(p0,p1,cs,n=9,w=.10,h=.12,g_=.10):
    """bandierine di lino fra due punti"""
    f=lambda t:Vector(p0)*(1-t)+Vector(p1)*t-Vector((0,0,g_*4*t*(1-t))); tube([tuple(f(i/16)) for i in range(17)],.0022,mat('spago','#d9cbb4',.9),seg=6)
    a=math.degrees(math.atan2(p1[1]-p0[1],p1[0]-p0[0]))
    for i in range(n):
        q=f((i+.5)/n); c=cs[i%len(cs)]
        with at(q.x,q.y,q.z,a): imbottito(fillet([(-w/2,0,.010),(0,-h,.012),(w/2,0,.010)],4),.007,.016,tmat('ba'+c,'rough_linen',.3,gray=True,val=1.75,tint=c,sheen=.3),R=.022,passo=.012,dietro=.45,name='bandiera')
def coperta(x0,y0,x1,y1,z,h,c,tex='rough_linen',r=.05,sc=.4): return soft(x0,y0,z,x1,y1,z+h,tmat('cop'+c,tex,sc,gray=True,val=1.75,tint=c,sheen=.35,spec=.1),r=r,puff=.022,n=26,wr=.010)
def lettocasetta(L=1.66,D=.80):
    """letto basso a casetta: ci si sale da soli; dietro y=0, cuscino verso x=L"""
    o=g('oak'); p=.040; H=1.12; T=1.58
    boxes([(x,y,0,x+p,y+p,H) for x in (0,L-p) for y in (-D,-p)],o,bev=.004,axis=2,name='casetta')
    for x in (0,L-p):
        a=math.degrees(math.atan2(T-H,D/2)); l=math.hypot(T-H,D/2)+.012
        for s in (0,1):
            with at(x,-D if s==0 else 0,H-.012,0 if s==0 else 0,rx=(a if s==0 else -a)): box(.0,-.0 if s==0 else -l,-.0,p,l if s==0 else 0,p,o,bev=.004,axis=1,name='casetta')
        boxes([(x+.004,-D+p,H-.055,x+p-.004,-p,H-.015)],o,bev=.004,axis=1,name='casetta')
    boxes([(-.03,-D/2-p/2,T-.004,L+.03,-D/2+p/2,T+p-.004)]+[(p-.002,y+.004,H-.050,L-p+.002,y+p-.004,H-.012) for y in (-D,-p)],o,bev=.004,axis=0,name='casetta')
    boxes([(0,-D,.07,L,-D+.026,.21),(0,-.026,.07,L,0,.21),(0,-D,.07,.026,0,.21),(L-.026,-D,.07,L,0,.21)],o,bev=.004,axis=0,name='letto')
    boxes([(L-.62,-D,.36,L-.02,-D+.024,.42),(L-.62,-D,.21,L-.59,-D+.026,.42)],o,bev=.006,seg=3,axis=0,name='letto')
    soft(.03,-D+.03,.13,L-.03,-.03,.27,tmat('lenz','waffle_pique_cotton',.3,gray=True,val=1.85,tint='#f3e3d9',sheen=.3,spec=.1),r=.035,puff=.004,n=18,wr=.002)
    coperta(.03,-D+.015,L*.66,-.02,.235,.085,'#d9ab9d'); soft(L*.60,-D+.018,.27,L*.69,-.022,.335,tmat('riso','rough_linen',.35,gray=True,val=1.95,tint='#f8f3e9',sheen=.3,spec=.1),r=.02,puff=.008,n=18); cush(L-.24,-D/2,.345,90,18,tmat('riso','rough_linen',.35,gray=True,val=1.95,tint='#f8f3e9',sheen=.3,spec=.1),.56,.36,.13)
    # lucine lungo il colmo e bandierine sul davanti
    n=15; z0=T-.004; tube([(.02+(L-.04)*i/(n*2),-D/2-.024,z0-.012-.012*(i%2)) for i in range(n*2+1)],.0013,mat('spago','#d9cbb4',.9),seg=6)
    for i in range(n):
        with at(.02+(L-.04)*(i+.5)/n,-D/2-.026,z0-.034): lathe([(0,-.011),(.010,0),(0,.011)],ledm(),seg=10).lightgroup='lamp'
    warm(5,L*.5,-D*.5,T-.10,.14)
    festone((p*.5,-D+p*.5,H-.03),(L-p*.5,-D+p*.5,H-.03),('#d58c78','#efe0c6','#97a58c','#dcb878','#8fa6ae'),11,.095,.11,.09)
def lettogatto(L=1.88,D=.88):
    """letto singolo con due cassettoni e testata con le orecchie da gatto; testata a x=L, dietro y=0"""
    o=g('oak'); bk=g('blackm'); box(0,-D,.05,L-.03,0,.30,o,bev=.004,axis=0); box(.03,-D+.04,0,L-.06,-.03,.05,bk,bev=0)
    for i in range(2): a=.02+i*(L-.07)/2; b=a+(L-.07)/2-.01; box(a,-D-.016,.065,b,-D,.285,o,bev=.002,axis=0); prism(fillet([(q*.030+(a+b)/2,.175+w*.018,.010) for q,w in ((-1,-1),(1,-1),(1,1),(-1,1))],3),-D-.019,-D-.012,bk,r=.001,name='presa')
    with at(L-.03,0,0,-90): # testata: contorno con orecchie, visto dal letto
        P=fillet([(-.01,.05,.01),(D+.01,.05,.01),(D+.01,.86,.10),(D-.05,1.06,.035),(D-.27,.90,.10),(.27,.90,.10),(.05,1.06,.035),(-.01,.86,.10)],7); prism(P,-.0,.034,o,r=.010,name='testata')
        if not GEO: viso(lambda a,b:0,.72,.13,'dorme',.030,cx=D/2)
    soft(.02,-D+.02,.285,L-.045,-.02,.44,tmat('lenz','waffle_pique_cotton',.3,gray=True,val=1.85,tint='#f3e3d9',sheen=.3,spec=.1),r=.04,puff=.004,n=20,wr=.002)
    coperta(.005,-D-.012,L*.64,.0,.36,.125,'#a3ae97',r=.055); soft(L*.58,-D-.008,.44,L*.68,-.004,.508,tmat('riso','rough_linen',.35,gray=True,val=1.95,tint='#f8f3e9',sheen=.3,spec=.1),r=.025,puff=.008,n=18); cush(L-.25,-D/2,.525,90,24,tmat('riso','rough_linen',.35,gray=True,val=1.95,tint='#f8f3e9',sheen=.3,spec=.1),.66,.42,.15)
def libreriagatto(w=.86,h=1.16,d=.28,cols=2,rows=4):
    o=g('oak'); C=shelf(w,h,d,cols,rows,o,plinth=.05); [prism(fillet([(x-.13,h-.012,.004),(x+.13,h-.012,.004),(x+s*.035,h+.155,.035)],5),-d,-d+.022,o,r=.004,name='orecchio') for x,s in ((.13,-1),(w-.13,1))]; return C
def zaino(x,y,z,c='#d9a497',r=0,s=1):
    """zainetto con le orecchie, appeso per la maniglia (z = gancio)"""
    m=tmat('za'+c,'rough_linen',.3,gray=True,val=1.7,tint=c,sheen=.3,spec=.12); l=tmat('riso','rough_linen',.35,gray=True,val=1.95,tint='#f8f3e9',sheen=.3,spec=.1)
    with at(x,y,z,r,s_=s):
        tube([(-.035,-.05,-.075),(-.028,-.045,-.012),(0,-.04,.0),(.028,-.045,-.012),(.035,-.05,-.075)],.007,m,smooth_curve=True); [orecchio(q*.082,-.085,.075,.055,-.075,.030,m,mat('orr','#e8b3a6',.9),q*12) for q in (-1,1)]
        prism(fillet([(-.130,-.375,.05),(.130,-.375,.05),(.125,-.07,.10),(-.125,-.07,.10)],8),-.125,-.012,m,r=.040,k=6,name='zaino'); prism(fillet([(-.095,-.350,.03),(.095,-.350,.03),(.095,-.225,.03),(-.095,-.225,.03)],5),-.155,-.10,l,r=.018,k=5,name='zaino'); viso(lambda a,b:-.125,-.165,.042,'w',.0105)
def impila(x,y,z,s=1):
    """anelli da impilare"""
    with at(x,y,z,s_=s):
        cyl(0,0,0,.012,.052,g('oak')); cyl(0,0,.012,.125,.007,g('oak'),seg=16)
        for i,c in enumerate(('#d58c78','#dcb878','#97a58c','#8fa6ae','#efe0c6')): anello(0,0,.040-i*.0050,.040-i*.0050,.022+i*.0195,.0105,liscio(c),n=2,seg=40,ts=12)
        pal(0,0,.128,.013,.013,.013,liscio('#d58c78'),seg=16)
def cubi(x,y,z,r=0,s=1):
    with at(x,y,z,r,s_=s):
        for bx,by,bz,c,a in ((-.056,0,0,'#d58c78',2),(0,0,0,'#dcb878',-3),(.056,.002,0,'#8fa6ae',4),(-.028,0,.05,'#97a58c',-5),(.028,.002,.05,'#efe0c6',6),(0,0,.10,'#d58c78',14),(.15,-.06,0,'#97a58c',34),(-.13,-.09,0,'#dcb878',52)):
            with at(bx,by,bz,a): box(-.025,-.025,0,.025,.025,.0495,g_c(c),bev=.003)
def libretti_fronte(ims,W=.98,m=None):
    """mensola bassa con i libri di faccia"""
    o=m or g('oak'); box(0,-.100,-.010,W,0,.016,o,bev=.004,seg=3); box(0,-.100,.010,W,-.082,.066,o,bev=.005,seg=3); n=len(ims)
    for i,im in enumerate(ims):
        with at(W*(i+.5)/n,-.074,.0165,0,rx=-10): ww=.24 if im not in('a_star','a_bonsai') else .19; c=mat('lcov','#e9dfca',.6); boxes([(-ww/2,0,0,ww/2,.0045,.25),(-ww/2,.0235,0,ww/2,.028,.25),(-ww/2,.001,0,-ww/2+.006,.027,.25)],c,bev=.0018,seg=3); box(-ww/2+.004,.004,.004,ww/2-.005,.024,.245,mat('pagine','#f7efdf',.9),bev=0); quad([(-ww/2+.003,-.0006,.003),(ww/2-.003,-.0006,.003),(ww/2-.003,-.0006,.247),(-ww/2+.003,-.0006,.247)],imat('i_'+im,A(im),.45),name='art')
def ciotola_mochi(x,y,z,r=0):
    """tre dolcetti mochi con la faccina su un piattino"""
    with at(x,y,z,r):
        lathe([(0,.004),(.085,.004),(.100,.014),(.103,.014),(.088,0),(0,0)],mat('cu#d8cbb5','#d8cbb5',.35),seg=48)
        for i,(a,b,c,u) in enumerate(((-.040,.018,'#e8b9ac','dorme'),(.040,.020,'#b3c0a4','sorriso'),(0,-.036,'#f7f1e6','w'))): 
            with at(a,b,.0045,(i-1)*-12): S=corpo(.034,.033,.036,mat('mo'+c,c,.8,sheen=.4),k=.35,n=2.2); viso(S,.018,.0115,u,.0034)

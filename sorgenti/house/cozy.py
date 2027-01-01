"""oggetti "da videogioco": forme cicciotte e lisce che nella versione kawaii prendono il posto dei modelli fotografati.
lib.asset() guarda in COZY: nome del modello -> funzione che lo disegna nell'origine, con lo stesso ingombro e appoggiato a z=0"""
from kawaii import *
from furn import srgbmat as K,cyl_y
from lib import _finish
import lib
FRA,TER,ROSA,BUR,CRE,SAL,PER,MIE,CIO,VER,LIL='#ea7d70','#cf6650','#f7b9b2','#f8d389','#fff2df','#a8cf9c','#a3b3e8','#efc48c','#8f5f4e','#7fb57c','#cdb4e6'
COZY=lib.COZY
def cozy(*nomi):
    def d(f): [COZY.__setitem__(n,f) for n in nomi]; return f
    return d
def dado(k,pick): 
    """numero che cambia da un posto all'altro, sempre uguale per lo stesso posto"""
    t=STACK[-1].translation; return int(abs(t.x*7.3+t.y*13.7+t.z*3.1)*10)%k
def vaso(r,h,c,faccia=None):
    m=K(c); lathe([(0,0),(r*.66,0),(r*.80,h*.05),(r*.90,h*.18),(r*.97,h*.62),(r*1.02,h*.90),(r*1.0,h*.985),(r*.93,h),(r*.86,h*.97),(r*.84,h*.86),(0,h*.86)],m,seg=44,ang=80,name='vaso'); lathe([(0,h*.875),(r*.85,h*.875)],K(CIO),seg=32,name='terra')
    if faccia: viso(lambda a,b:-math.sqrt(max(0,(r*(.90+.07*min(1,b/h)))**2-a*a)),h*.50,r*.30,faccia,r*.075)
def foglia(a,t,l,w,s,m,z=0,r0=0,curva=0):
    """foglia carnosa: a=direzione, t=inclinazione verso l'alto, l lunga, w larga, s spessa"""
    with at(0,0,z,a):
        with at(0,r0,0,0,rx=t): pal(0,l*.5,0,w/2,l/2,s/2,m,seg=18)
@cozy('potted_plant_04')
def piantina(pick=None,skip=None):
    k=dado(4,pick); c=(CRE,ROSA,BUR,FRA,PER)[dado(5,pick)]
    if k==0:   # rosetta
        vaso(.070,.100,c,'w'); g1,g2=K('#9ccf98'),K('#b9dfae')
        for n,t,l,z,m,q in ((9,16,.105,.088,g1,0),(8,40,.088,.096,g2,.3),(5,66,.066,.104,g1,.1)): [foglia(360*i/n+q*60,t,l,.050,.022,m,z,.008) for i in range(n)]
    elif k==1: # cactus con il fiore
        vaso(.070,.095,c,'dorme'); m=K('#8cc58d'); pal(0,0,.160,.052,.048,.092,m); tube([(.040,0,.15),(.084,0,.155),(.088,0,.205)],.0185,m,seg=14,smooth_curve=True); pal(.088,0,.205,.0195,.0195,.0195,m,seg=16); tube([(-.040,0,.17),(-.076,0,.175),(-.080,0,.212)],.0165,m,seg=14,smooth_curve=True); pal(-.080,0,.212,.0175,.0175,.0175,m,seg=16)
        for i in range(5): a=2*math.pi*i/5; pal(.019*math.cos(a),.019*math.sin(a),.256,.016,.016,.010,K(FRA),seg=14)
        pal(0,0,.262,.011,.011,.009,K(BUR),seg=14)
    elif k==2: # foglie tonde
        vaso(.068,.095,c,'w'); rr=random.Random(dado(97,pick)); m=[K('#86bf85'),K('#a3d29b')]; st=K('#9fc98f')
        for i in range(15):
            a=2.4*i; d=.030+.075*(i/15)**.7; z=.255-.115*(i/15)**1.1; P=(d*math.cos(a),d*math.sin(a),z); tube([(0,0,.085),(P[0]*.5,P[1]*.5,.085+(z-.085)*.75),P],.0034,st,seg=6,smooth_curve=True)
            with at(*P,math.degrees(a)+90,rx=-(12+32*i/15)): pal(0,0,.004,.033,.031,.008,m[i%2],seg=18)
    else:      # ciuffo di foglie lunghe
        vaso(.068,.098,c,'sorriso'); [foglia(137.5*i,82-5.2*i,.175-.006*i,.040,.014,K('#8cc58d' if i%2 else '#b5dca6'),.086,.006) for i in range(11)]
def edera(l=.45,n=5,c=CRE,seme=1):
    """vaso con i rami che scendono sul davanti"""
    vaso(.075,.105,c,'w'); rr=random.Random(seme); m=[K('#86bf85'),K('#a9d6a0')]
    for j in range(n):
        a=math.radians(-150+120*j/max(1,n-1)+rr.uniform(-9,9)); L=l*rr.uniform(.55,1); P=[(0,0,.09),(.06*math.cos(a),.06*math.sin(a),.135),(.11*math.cos(a),.11*math.sin(a),.085)]+[(.118*math.cos(a)+rr.uniform(-.014,.014),.118*math.sin(a)+rr.uniform(-.008,.008),.085-L*q) for q in (.3,.65,1)]
        tube(P,.0036,K('#9fc98f'),seg=6,smooth_curve=True); k=int(L/.030)+4
        for i in range(k):
            q=i/(k-1)*(len(P)-1); b=min(int(q),len(P)-2); p=Vector(P[b]).lerp(Vector(P[b+1]),q-b); s=(-1)**i
            with at(p.x+s*.015,p.y-.006,p.z,s*24+rr.uniform(-14,14),rx=rr.uniform(-25,10),ry=s*26): pal(0,-.004,0,.020,.007,.024,m[i%2],seg=14)
    [foglia(60*i,38,.085,.045,.014,m[i%2],.092,.006) for i in range(6)]
@cozy('potted_plant_02')
def pianta_cascata(pick=None,skip=None): 
    with at(s_=2.1): edera(.10,5,CRE,4)
def ficus(h=1.5):
    """pianta alta: tronco e foglie grandi e tonde (senza vaso, terra a z=0)"""
    tr=K('#b98562'); m=[K('#76ad74'),K('#8cc287'),K('#a4d198')]; v=K('#c5e3b4'); rr=random.Random(6); up=Vector((0,0,1)); F=[]
    for i,(a,r,k) in enumerate(((20,.05,1.),(150,.20,.84),(262,.19,.72),(65,.22,.62),(330,.17,.52))):   # cinque fusti che si aprono a ventaglio
        a=math.radians(a); c,q=math.cos(a),math.sin(a); G=lambda t: Vector((r*c*t**1.5,r*q*t**1.5,h*k*t)); tube([tuple(G(t)) for t in (0,.25,.5,.75,.97)],.0135 if i else .018,tr,seg=10,smooth_curve=True)
        n=10 if i<2 else 8
        for l in range(n):
            t=.34+.66*l/(n-1); b=a+2.4*l+.7; su=.55+.9*max(0,t-.62); F.append((G(t),Vector((math.cos(b),math.sin(b),su)).normalized(),(1.05-.30*t)*rr.uniform(.88,1.12),m[(l+i)%3],l==n-1))
        F.append((G(1.),Vector((.15*c,.15*q,1)),.62,m[2],True))
    for p,d,k,mt,cima in F:   # foglia larga e tonda: parte dal fusto, si apre e ricade un poco, la pagina guarda fuori e in alto
        g=p+d*(.05 if cima else .12)*k; tube([tuple(p),tuple(p+(g-p)*.5+up*.012),tuple(g)],.0052,tr,seg=6,smooth_curve=True); y=(d+up*(.10 if cima else -.12)).normalized(); x=y.cross(up); x=x.normalized() if x.length>.05 else Vector((1,0,0)); z=x.cross(y)
        L=.195*k; M=Matrix(((x.x,y.x,z.x,g.x),(x.y,y.y,z.y,g.y),(x.z,y.z,z.z,g.z),(0,0,0,1))); STACK.append(STACK[-1]@M)
        try: pal(0,L*.92,0,L*.70,L,.019,mt,seg=20); tube([(0,-.004,.006),(0,L*.9,.0205),(0,L*1.72,.011)],.0042,v,seg=6,smooth_curve=True)
        finally: STACK.pop()
@cozy('wicker_basket_01')
def cesto(pick=None,skip=None): cestone(.165,.120,.110,BUR if dado(2,pick) else ROSA)
@cozy('wicker_basket_02')
def cesto_alto(pick=None,skip=None): cestone(.160,.115,.205,CRE,FRA)
def cestone(a,b,h,c,c2=None):
    """cesto di corda cotta: anelli cicciotti uno sull'altro, due manici"""
    r=.0155; n=max(3,int(round((h-r)/(r*1.66)))); st=(h-2*r)/(n-1); loft([(0,0,a*.94,b*.94,.004,3),(0,0,a*.94,b*.94,.016,3)],K(c),seg=40); loft([(0,0,a*.95,b*.95,.014,3),(0,0,a*.99,b*.99,h*.72,3)],K('#d9a877'),seg=40,cap=False)
    for i in range(n): k=.95+.05*math.sin(math.pi*.5*i/(n-1)); anello(0,0,a*k,b*k,r+i*st,r,K(c2 if c2 and i>=n-2 else c),n=3,seg=44,ts=10)
    for s in (-1,1): tube([(s*(a+.004),-.030,h-.026),(s*(a+.030),-.022,h-.006),(s*(a+.030),.022,h-.006),(s*(a+.004),.030,h-.026)],.0085,K(TER if c2 else CIO),seg=10,smooth_curve=True)
@cozy('boombox')
def radio(pick=None,skip=None):
    """radio grande con le casse"""
    m=K(FRA); box(-.33,-.085,0,.33,.085,.36,m,bev=.045,seg=6); box(-.115,-.094,.045,.115,-.06,.235,K(CRE),bev=.018,seg=4); box(-.085,-.099,.085,.085,-.08,.20,K('#7e5a54'),bev=.012,seg=4)
    for s in (-1,1): cyl_y(s*.215,-.082,.150,.098,.016,K(CRE)); cyl_y(s*.215,-.094,.150,.070,.012,K(CIO)); cyl_y(s*.215,-.102,.150,.030,.012,K(ROSA))
    for i in range(6): box(-.10+i*.036,-.095,.285,-.076+i*.036,-.07,.318,K((BUR,SAL,PER,CRE,BUR,SAL)[i]),bev=.006,seg=3)
    tube([(-.25,0,.35),(-.25,0,.435),(.25,0,.435),(.25,0,.35)],.016,K(CRE),seg=14); tube([(.27,.05,.34),(.31,.05,.48)],.006,K(CIO)); pal(.31,.05,.48,.012,.012,.012,K(BUR),seg=12)
@cozy('portable_cassette_player')
def walkman(pick=None,skip=None):
    box(-.082,-.020,0,.082,.020,.126,K(PER),bev=.016,seg=5); box(-.060,-.025,.030,.060,-.012,.104,K(CRE),bev=.008,seg=3); [cyl_y(s*.028,-.024,.070,.016,.006,K(CIO)) for s in (-1,1)]; [box(-.05+i*.036,-.012,.122,-.024+i*.036,.012,.133,K((FRA,BUR,SAL)[i]),bev=.004,seg=3) for i in range(3)]
@cozy('vintage_spacecraft_instrument')
def console_tasca(pick=None,skip=None):
    """console tascabile gigante, in piedi"""
    with at(0,.02,.010,0,rx=-8):
        box(-.110,-.030,0,.110,.030,.262,K(SAL),bev=.022,seg=5); box(-.085,-.037,.130,.085,-.02,.240,K('#6f6a78'),bev=.012,seg=4); box(-.066,-.040,.146,.066,-.03,.226,nosample(mat('led_gb','#cfe6a8',.4,emit='#dff0b4',estr=.55)),bev=.004)
        box(-.080,-.040,.070,-.026,-.025,.086,K('#6f6a78'),bev=.005,seg=3); box(-.061,-.040,.051,-.045,-.025,.105,K('#6f6a78'),bev=.005,seg=3); cyl_y(.038,-.028,.066,.0155,.014,K(FRA)); cyl_y(.074,-.028,.090,.0155,.014,K(FRA)); [box(-.03+i*.030,-.035,.022,-.010+i*.030,-.025,.030,K('#6f6a78'),bev=.003) for i in (0,1)]
    box(-.075,-.05,0,.075,.055,.014,K(CRE),bev=.006,seg=3)
@cozy('Camera_01')
def macchinafoto(pick=None,skip=None):
    box(-.085,-.032,0,.085,.032,.105,K(CRE),bev=.020,seg=5); box(-.0855,-.0325,.022,.0855,.0325,.066,K(FRA),bev=.006,seg=3); box(-.030,-.026,.098,.030,.026,.128,K(CRE),bev=.010,seg=4); cyl_y(0,-.030,.050,.042,.030,K('#6f5a58')); cyl_y(0,-.058,.050,.034,.012,K(CRE)); cyl_y(0,-.066,.050,.024,.006,mat('occhi','#54383c')); pal(-.009,-.073,.058,.006,.003,.006,mat('luce','#ffffff',.3),seg=12); cyl(.058,0,.100,.116,.012,K(BUR)); box(-.070,-.036,.076,-.046,-.02,.092,K(BUR),bev=.004)
@cozy('binoculars')
def binocolo(pick=None,skip=None):
    for s in (-1,1): cyl_y(s*.036,.02,.038,.030,.075,K(PER)); cyl_y(s*.036,-.050,.038,.036,.030,K(CRE)); cyl_y(s*.036,-.0802,.038,.026,.004,K('#6f6a78'))
    box(-.02,-.03,.028,.02,.01,.052,K(FRA),bev=.008,seg=3)
@cozy('television_02')
def tv(pick=None,skip=None):
    """televisore a tubo con la faccina"""
    m=K(ROSA); box(-.20,-.16,.045,.20,.15,.365,m,bev=.055,seg=7); box(-.165,-.176,.085,.085,-.10,.325,K(CRE),bev=.040,seg=6); box(-.140,-.183,.110,.060,-.12,.300,nosample(mat('led_tv','#8fb7c9',.3,emit='#a9d3df',estr=.35)),bev=.030,seg=6); viso(lambda a,b:-.183,.215,.040,'sorriso',.0125,cx=-.040)
    [cyl_y(.140,-.155,z,.020,.022,K(c)) for z,c in ((.270,BUR),(.205,SAL))]; [box(.118,-.166,.100+i*.018,.162,-.150,.108+i*.018,K(TER),bev=.002) for i in range(3)]; [cyl(x,y,0,.06,.016,K(MIE)) for x in (-.14,.14) for y in (-.11,.10)]
    for s in (-1,1): tube([(0,0,.36),(s*.10,0,.50)],.0065,K(CIO)); pal(s*.10,0,.50,.014,.014,.014,K(FRA),seg=14)
@cozy('gamepad')
def joypad(pick=None,skip=None):
    m=K(CRE); loft([(0,0,.070,.042,.004,2.6),(0,0,.076,.047,.016,2.6),(0,0,.072,.043,.030,2.6)],m,seg=40); [pal(s*.062,-.030,.016,.030,.042,.016,m,r=s*-16,seg=18) for s in (-1,1)]; box(-.056,-.004,.028,-.024,.004,.036,K('#6f6a78'),bev=.002); box(-.044,-.016,.028,-.036,.016,.036,K('#6f6a78'),bev=.002); [pal(.040+a,b,.032,.0072,.0072,.006,K(c),seg=12) for a,b,c in ((.013,0,FRA),(-.013,0,PER),(0,.013,BUR),(0,-.013,SAL))]
@cozy('gaming_console')
def scatola_gioco(pick=None,skip=None): box(-.15,-.11,0,.15,.11,.075,K(CRE),bev=.024,seg=5); box(-.152,-.112,.030,.152,.112,.042,K(FRA),bev=.005,seg=3); viso(lambda a,b:-.1135,.056,.022,'w',.0062); cyl(0,.02,.070,.082,.035,K(PER))
@cozy('antique_katana_01')
def katana(pick=None,skip=None): tube([(0,0,-.50),(0,.006,-.10),(0,0,.20)],.0195,K(FRA),seg=16,smooth_curve=True); pal(0,0,-.50,.0235,.0235,.0235,K(BUR),seg=16); cyl(0,0,.195,.212,.045,K(BUR)); tube([(0,0,.21),(0,0,.46)],.0180,K(CRE),seg=16); [anello(0,0,.0215,.0215,.24+i*.034,.0055,K(PER),n=2,seg=24,ts=8) for i in range(7)]; pal(0,0,.465,.024,.024,.022,K(BUR),seg=16)
@cozy('treasure_chest')
def forziere(pick=None,skip=None):
    m=K('#d99a63'); W,D=.46,.25; b=K(BUR); box(-W,-D,0,W,D,.34,m,bev=.030,seg=5); P=[(D*math.cos(a),.335+.235*math.sin(a)) for a in [math.pi*i/20 for i in range(21)]]
    with at(0,0,0,90): prism([(y,z) for y,z in P],-W,W,K('#e3a972'),r=.030,k=5,name='coperchio')
    for x in (-.30,.30):
        box(x-.035,-D-.010,.0,x+.035,D+.010,.335,b,bev=.010,seg=3)
        with at(x,0,0,90): prism([(y*1.04,(z-.335)*1.045+.335) for y,z in P],-.035,.035,b,r=.008,k=3,name='fascia')
    box(-W-.006,-D-.006,.318,W+.006,D+.006,.352,b,bev=.008,seg=3); box(-.060,-D-.030,.255,.060,-D+.02,.375,K(CRE),bev=.018,seg=4); [pal(s*.013,-D-.031,.322,.0175,.010,.0175,K(TER),seg=16) for s in (-1,1)]; pal(0,-D-.031,.306,.019,.009,.021,K(TER),seg=16)
@cozy('carved_wooden_elephant')
def elefantino(pick=None,skip=None):
    m=K(PER); [cyl(x,y,0,.045,.0135,m) for x in (-.026,.022) for y in (-.013,.013)]; pal(0,0,.050,.045,.030,.030,m); pal(-.046,0,.062,.027,.025,.025,m); [pal(-.040,s*.028,.062,.019,.006,.023,K(ROSA),r=s*-14,seg=16) for s in (-1,1)]; tube([(-.068,0,.058),(-.084,0,.040),(-.084,0,.022),(-.096,0,.018)],.0072,m,seg=12,smooth_curve=True); [pal(-.066,s*.012,.068,.0035,.0035,.0042,mat('occhi','#54383c'),seg=12) for s in (-1,1)]; tube([(.044,0,.056),(.056,0,.044)],.0035,m)
def pezzo(k,m):
    lathe([(0,0),(.0165,0),(.0178,.004),(.0160,.010),(.0098,.018),(.0082,.030+.012*(k!='p')),(0,.032+.012*(k!='p'))],m,seg=22,ang=70)
    if k=='p': pal(0,0,.038,.0115,.0115,.0115,m,seg=16)
    elif k=='t': cyl(0,0,.040,.060,.0135,m,seg=22); [pal(.010*math.cos(a),.010*math.sin(a),.062,.0042,.0042,.0042,m,seg=10) for a in (0,1.57,3.14,4.71)]
    elif k=='c': pal(0,-.004,.055,.0095,.0165,.0125,m,rx=18,seg=16); pal(0,.004,.050,.0098,.011,.018,m,seg=16); [pal(s*.005,.006,.071,.0030,.0030,.0055,m,seg=8) for s in (-1,1)]
    elif k=='a': pal(0,0,.053,.0115,.0115,.0160,m,seg=16); pal(0,0,.070,.0042,.0042,.0042,m,seg=10)
    else: pal(0,0,.056,.0135,.0135,.0155,m,seg=18); pal(0,0,.074,.0060,.0060,.0060,K(BUR),seg=12); k=='r' and box(-.0085,-.0022,.080,.0085,.0022,.0845,K(BUR),bev=.001); k=='r' and box(-.0022,-.0022,.0745,.0022,.0022,.0925,K(BUR),bev=.001)
@cozy('chess_set')
def scacchi(pick=None,skip=None):
    W,N_=K(CRE),K(FRA)
    if pick: 
        with at(s_=1.05): pezzo('r' if 'king' in pick[0] else 'c',N_ if 'black' in pick[0] else W)
        return
    s=.054; box(-.245,-.245,0,.245,.245,.026,K(MIE),bev=.012,seg=4); boxes([(-4*s+i*s+.0012,-4*s+j*s+.0012,.02,-3*s+i*s-.0012,-3*s+j*s-.0012,.0300,(i+j)%2) for i in range(8) for j in range(8)],[K('#e9a08f'),K(CRE)],bev=.002,seg=2,name='caselle')
    for m,y0,y1 in ((W,-3.5,-2.5),(N_,3.5,2.5)):
        for i,k in enumerate('tcarqact'.replace('q','d')):
            for kk,y in ((k,y0),('p',y1)):
                with at((-3.5+i)*s,y*s,.0300,180 if y0>0 else 0): pezzo(kk,m)
@cozy('alarm_clock_01')
def sveglia(pick=None,skip=None):
    cyl_y(0,.028,.078,.064,.056,K(FRA)); cyl_y(0,-.026,.078,.053,.006,K(CRE)); viso(lambda a,b:-.0325,.070,.020,'w',.0052); tube([(0,-.036,.092),(0,-.036,.112)],.0026,K(CIO)); tube([(0,-.036,.092),(.014,-.036,.098)],.0026,K(CIO)); [cyl(s*.030,0,0,.03,.009,K(MIE)) for s in (-1,1)]
    for s in (-1,1): pal(s*.036,0,.144,.024,.022,.017,K(BUR),ry=s*26,seg=20)
    tube([(-.030,0,.150),(-.018,0,.172),(.018,0,.172),(.030,0,.150)],.0042,K(CRE),smooth_curve=True)
@cozy('wall_clock')
def orologio(pick=None,skip=None):
    """orologio a fiore"""
    for i in range(8): a=2*math.pi*i/8+.39; pal(.112*math.cos(a),0,.16+.112*math.sin(a),.058,.018,.058,K(BUR),seg=22)
    cyl_y(0,.008,.16,.112,.036,K(CRE)); [pal(.090*math.cos(a),-.030,.16+.090*math.sin(a),.0055,.003,.0055,K(FRA),seg=10) for a in [math.pi/6*i for i in range(12)]]; tube([(0,-.034,.16),(.0,-.034,.225)],.0050,K(CIO)); tube([(0,-.034,.16),(.040,-.034,.178)],.0062,K(CIO)); pal(0,-.036,.16,.011,.006,.011,K(FRA),seg=14); viso(lambda a,b:-.029,.122,.026,'w',.0056)
@cozy('modern_wooden_cabinet')
def mobiletv(pick=None,skip=None):
    """mobile basso bianco con le ante color fragola e legno"""
    W,D=1.17,.25; box(-W,-D,.11,W,D,.679,K(CRE),bev=.030,seg=5); [cyl(x,y,0,.13,.026,K(MIE),r2=.034) for x in (-W+.14,0,W-.14) for y in (-D+.09,D-.09)]; box(-W-.012,-D-.012,.650,W+.012,D,.679,K(MIE),bev=.012,seg=4); n=4; w=(2*W-.10)/n
    for i in range(n): a=-W+.05+i*w; box(a+.008,-D-.016,.155,a+w-.008,-D+.01,.625,K((ROSA,CRE,CRE,ROSA)[i]),bev=.014,seg=4); x=a+(w-.06 if i%2==0 else .06); pal(x,-D-.026,.40,.017,.015,.017,K(TER),seg=18)
@cozy('wooden_display_shelves_01')
def scaffale(pick=None,skip=None):
    W,D=.535,.180; m=K(CRE); [box(s*W-.018 if s>0 else s*W,-D,0,s*W if s>0 else s*W+.018,D,1.58,m,bev=.008,seg=4) for s in (-1,1)]; [box(-W+.006,-D+.006,z-.030,W-.006,D,z,m,bev=.008,seg=4) for z in (.4127,.789,1.164,1.542)]; box(-W+.01,D-.012,.05,W-.01,D,1.54,K('#f8d9c6'),bev=0); box(-W,-D,.03,W,D,.388,m,bev=.012,seg=4)
    for s in (-1,1): box(min(s*.010,s*(W-.03)),-D-.014,.065,max(s*.010,s*(W-.03)),-D+.01,.360,K(ROSA if s<0 else SAL),bev=.014,seg=4); pal(s*.055,-D-.022,.22,.015,.013,.015,K(TER),seg=16)
@cozy('modern_arm_chair_01')
def poltroncina(pick=None,skip=None):
    """poltrona cicciotta, guarda verso -y"""
    m=K('#f2a99e') if STACK[-1].translation.x<12.8 else K('#aebbec'); l=K(CRE); [cyl(x,y,0,.13,.026,K(MIE),r2=.034) for x in (-.27,.27) for y in (-.27,.27)]
    soft(-.34,-.36,.11,.34,.36,.34,m,r=.095,puff=.014); soft(-.235,-.40,.30,.235,.20,.465,l,r=.070,puff=.030); [soft(s*.300-.085,-.38,.22,s*.300+.085,.32,.60,m,r=.080,puff=.014) for s in (-1,1)]
    with at(0,.28,.30,0,rx=-9): soft(-.355,-.085,-.08,.355,.105,.56,m,r=.090,puff=.026); soft(-.23,-.165,.10,.23,-.05,.47,l,r=.055,puff=.030)
    with at(.10,.03,.60,10,rx=66): fiorecusc(.17,K('#fff6e8') if m!=l else m,K(BUR))
def fiorecusc(r,m,c,n=7):
    """cuscino a fiore, disteso nel piano"""
    for i in range(n): a=2*math.pi*i/n; pal(r*.60*math.cos(a),r*.60*math.sin(a),0,r*.40,r*.40,r*.24,m,seg=24)
    pal(0,0,0,r*.55,r*.55,r*.22,m,seg=24); pal(0,0,r*.13,r*.30,r*.30,r*.17,c,seg=22); pal(0,0,-r*.13,r*.30,r*.30,r*.17,c,seg=22)
@cozy('vintage_electric_kettle')
def bollitore(pick=None,skip=None): lathe([(0,0),(.082,0),(.095,.012),(.100,.06),(.090,.13),(.068,.19),(.055,.205),(0,.215)],K(FRA),seg=44,ang=80); pal(0,0,.222,.050,.050,.018,K(CRE)); pal(0,0,.246,.015,.015,.014,K(BUR),seg=16); tube([(-.082,0,.095),(-.125,0,.135),(-.142,0,.185)],.0175,K(FRA),seg=14,smooth_curve=True); tube([(.075,0,.175),(.135,0,.175),(.142,0,.10),(.090,0,.06)],.0125,K(CRE),seg=12,smooth_curve=True)
@cozy('concrete_cat_statue')
def gattino(pick=None,skip=None):
    m=K('#fbe6d2' if dado(2,pick) else '#d9c2ea'); corpo(.066,.066,.165,m,k=.75,n=2.3)
    with at(0,-.012,.118): S=corpo(.066,.058,.108,m,k=.72,n=2.4,name='testa'); viso(S,.052,.026,'dorme',.0070)
    [orecchio(q*.038,.212,.042,.038,-.010,.020,m,K(ROSA),q*12) for q in (-1,1)]; tube([(.045,.045,.018),(.088,.02,.022),(.080,-.045,.020)],.0145,m,seg=12,smooth_curve=True); [pal(q*.026,-.060,.012,.017,.022,.012,m,seg=16) for q in (-1,1)]
@cozy('marble_bust_01')
def coniglietto(pick=None,skip=None):
    with at(s_=1.9): mochi(0,0,0,0,.16,'coniglio','#fbf0e0','w')
@cozy('ceramic_pot')
def pentola(pick=None,skip=None): lathe([(0,0),(.20,0),(.235,.03),(.245,.10),(.240,.19),(0,.19)],K(FRA),seg=56,ang=70); lathe([(0,.19),(.250,.19),(.252,.205),(.20,.245),(.10,.268),(0,.275)],K(CRE),seg=56,ang=70); pal(0,0,.295,.036,.036,.030,K(BUR)); [tube([(s*.235,-.06,.135),(s*.30,-.05,.14),(s*.30,.05,.14),(s*.235,.06,.135)],.020,K(FRA),seg=14,smooth_curve=True) for s in (-1,1)]; viso(lambda a,b:-math.sqrt(max(0,.243**2-a*a)),.115,.075,'w',.019)
@cozy('desk_lamp_arm_01')
def lampadina(pick=None,skip=None):
    """lampada da scrivania a cupola, alta 90 cm (si usa in scala)"""
    m=K(FRA); lathe([(0,0),(.15,0),(.165,.015),(.160,.035),(.10,.055),(0,.06)],K(CRE),seg=48,ang=80); tube([(0,.05,.04),(0,.10,.35),(0,.06,.62),(0,-.06,.74)],.024,K(MIE),seg=14,smooth_curve=True)
    with at(0,-.10,.72,0,rx=-24): lathe([(.170,-.12),(.176,-.10),(.160,-.02),(.11,.055),(.045,.09),(0,.095)],m,seg=48,ang=80); lathe([(.168,-.118),(.150,-.02),(.10,.045),(0,.075)],K('#fff0d2'),seg=40,ang=80); q=pal(0,0,-.045,.060,.060,.060,nosample(paper('bulbo','#fff3df',3.2,'#ffdba8')),seg=20); q.lightgroup='lamp'; q.visible_shadow=False; warm(2.5,0,0,-.09,.05)
@cozy('stationery_supplies')
def portapenne(pick=None,skip=None):
    if pick and 'pencilcup' in pick[0]: lathe([(0,0),(.030,0),(.036,.006),(.040,.088),(.0365,.092),(.033,.088),(.030,.012),(0,.012)],K((ROSA,BUR,SAL,PER)[dado(4,pick)]),seg=32,ang=70); viso(lambda a,b:-math.sqrt(max(0,.0385**2-a*a)),.048,.0125,'w',.0036)
    else:
        with at(0,0,.0052,0,ry=90): cyl(0,0,-.065,.065,.0052,K(FRA),seg=12)
@cozy('wooden_stool_02')
def sgabellino(pick=None,skip=None): box(-.13,-.092,.140,.13,.092,.182,K(MIE),bev=.018,seg=5); [cyl(x,y,0,.15,.017,K(CRE),r2=.021) for x in (-.095,.095) for y in (-.060,.060)]
def sedia(x,y,r,seat=None,wood=None):
    """sedia tondeggiante con il cuscino a fiore, guarda verso -y"""
    w=K(CRE); o=K(MIE); q=dado(4,None); pet,cen=((K('#f9c3bb'),K(BUR)),(K('#fff6e8'),K(BUR)),(K('#c9dfb8'),K('#fff6e8')),(K('#c3cdf2'),K('#fff6e8')))[q]
    with at(x,y,0,r):
        for sx in (-1,1): tube([(sx*.205,-.185,0),(sx*.165,-.145,.40)],.0215,o,seg=14); tube([(sx*.205,.205,0),(sx*.165,.150,.40)],.0215,o,seg=14)
        soft(-.225,-.215,.385,.225,.215,.445,w,r=.028,puff=.004,n=12); prof=fillet([(-.215,.44,.05),(.215,.44,.05),(.235,.80,.13),(-.235,.80,.13)],8)
        with at(0,.185,0,0): 
            with at(0,0,.44,0,rx=-9): prism([(a,b-.44) for a,b in prof],-.002,.034,w,r=.016,k=5,name='schienale')
        with at(0,-.01,.474,22): fiorecusc(.200,pet,cen)
# ---------- mobili (chiamati da furn.py e shell.py quando lo stile e' kawaii)
def sedia_girevole(x,y,r,t):
    """poltroncina con le rotelle, tutta tonda; ingombri come deskchair"""
    w=K(CRE); o=K(MIE); pet=t.name!='sagef'
    with at(x,y,0,r):
        for i in range(5):
            a=2*math.pi*i/5+.3; tube([(0,0,.105),(.17*math.cos(a),.17*math.sin(a),.098),(.28*math.cos(a),.28*math.sin(a),.072)],.019,w,seg=14,smooth_curve=True); pal(.28*math.cos(a),.28*math.sin(a),.032,.032,.032,.032,K(CIO),seg=18)
        cyl(0,0,.08,.40,.030,w); pal(0,0,.395,.17,.17,.035,w)
        soft(-.27,-.27,.395,.27,.26,.525,t if not pet else K(ROSA),r=.062,puff=.018)
        with at(0,.235,.80,rx=-10): soft(-.255,-.045,-.30,.255,.055,.26,t if not pet else K(ROSA),r=.055,puff=.026)
        tube([(0,.10,.42),(0,.27,.44),(0,.335,.56),(0,.325,.74)],.022,w,smooth_curve=True)
        for s in (-1,1): tube([(s*.24,.10,.43),(s*.315,.10,.50),(s*.315,.10,.64)],.016,w,smooth_curve=True); tube([(s*.315,-.10,.668),(s*.315,.14,.668)],.026,o,seg=16); [pal(s*.315,y_,.668,.035,.035,.035,o,seg=18) for y_ in (-.10,.14)]
        if pet:
            with at(0,-.01,.560,10): fiorecusc(.205,K('#fff6e8'),K(BUR))
def divano(w,d,m,seats,sh,arm):
    """divano cicciotto, stessi appoggi di sofa()"""
    m=tmat('divano','rough_linen',.35,tint='#e9b5a2',gray=True,sheen=.4) if m is None or m.name=='teddy' else m; o=K(MIE)
    for x in (.14,w-.14):
        for y in (-d+.14,-.14): cyl(x,y,0,.13,.034,o,r2=.044)
    soft(.01,-d+.01,.10,w-.01,-.01,.26,m,r=.07,puff=.004)
    for x0,x1 in ((-.02,arm+.05),(w-arm-.05,w+.02)): soft(x0,-d+.01,.14,x1,-.01,.63,m,r=.082,puff=.016)
    soft(arm-.03,-.27,.20,w-arm+.03,-.005,.80,m,r=.105,puff=.018)
    sw=(w-2*arm)/seats
    for i in range(seats):
        x=arm+i*sw; soft(x+.002,-d-.005,.20,x+sw-.002,-.18,sh,m,r=.080,puff=.034)
        with at(x+sw/2,-.265,sh+.215,0,rx=-13): soft(-sw/2+.008,-.10,-.215,sw/2-.008,.09,.235,m,r=.090,puff=.045)
def doghe(L,z0,z1,m,pitch=.155):
    """perlinato: assi larghe e tonde accostate, senza fessure scure"""
    n=max(2,round(L/pitch)); p=L/n; m=m if m and m.name=='walnut' else K('#f3cd9a'); box(0,-.016,z0,L,0,z1,m,bev=0); boxes([(i*p+.0008,-.040,z0,(i+1)*p-.0008,-.004,z1) for i in range(n)],m,bev=.014,seg=4,axis=2,name='slats')
def nome(o,n): o.name=n; return o
def calorifero(w,h):
    m=K('#fff3e2'); n=max(3,round(w/.082)); p=w/n
    for i in range(n): x=(i+.5)*p; tube([(x,-.070,.13),(x,-.070,.10+h)],.0265,m,seg=16,name='termo'); [nome(pal(x,-.070,z,.0358,.0358,.0358,m,seg=18),'termo') for z in (.13,.10+h)]
    for z in (.17,.06+h): tube([(.02,-.060,z),(w-.02,-.060,z)],.024,m,seg=14,name='termo')
    [cyl(x,-.070,0,.13,.018,m,name='termo') for x in (p*.5,w-p*.5)]; nome(pal(w+.018,-.060,.17,.026,.026,.026,K(FRA),seg=18),'termo')
TENDE=((2.1,0,'vverde'),(5.3,0,'vrosa'),(9.4,0,'vmattone'),(0,4.7,'vrosa'),(12.4,-.6,'vgiallo'),(14.9,-1.6,'vblu'))
def tende(x0,x1,z0,z1,y,lunga=False):
    """due teli spessi a quadretti su un bastone di legno con i pomelli; corti sotto il davanzale, lunghi alla portafinestra"""
    o=K(MIE); t=STACK[-1]@Vector(((x0+x1)/2,y,0)); n=min(TENDE,key=lambda q:(q[0]-t.x)**2+(q[1]-t.y)**2)[2]; m=tmat(n,'rough_linen',.16,trans_l=.30); zr=2.68; z0=max(z0,.03) if lunga else .70; e=.10
    tube([(x0-e,y,zr),(x1+e,y,zr)],.0165,o,seg=16,name='curtain'); [nome(pal(q,y,zr,.038,.038,.038,K(TER),seg=22),'curtain') for q in (x0-e-.02,x1+e+.02)]; [nome(pal(q,y/2,zr,.016,abs(y)/2+.006,.016,o,seg=14),'curtain') for q in (x0-e+.05,x1+e-.05)]
    w=(x1-x0)*(.27 if not lunga else .24); N=int(w/.006); k=22
    for s,a in ((1,x0-.05),(-1,x1+.05)):
        bm=bmesh.new(); l=bm.loops.layers.uv.verify(); G=[]; f=max(3,round(w/.095))
        for j in range(k+1):
            q=j/k; z=zr-.035-(zr-.035-z0)*q; r=[]
            for i in range(N+1):
                u=i/N; am=.020+.022*min(1,q*1.6); ph=2*math.pi*f*u+.5*math.sin(3*q+u*4); r.append(bm.verts.new((a+s*(u*w*(1+.10*q)+.010*math.sin(2*ph)),y+am*math.sin(ph),z)))
            G.append(r)
        for j in range(k):
            for i in range(N):
                c=(G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i]); F=bm.faces.new(c if s>0 else c[::-1])
                for lp in F.loops: lp[l].uv=(abs(lp.vert.co.x-a)*1.75,lp.vert.co.z)
        ob=_finish(bm,'curtain',m,True,uv=False); md=ob.modifiers.new('s','SOLIDIFY'); md.thickness=.014; md.offset=0
        for i in range(f): q=a+s*w*(i+.5)/f; anello_v(q,y,zr,.027,.0055,K(TER))
def anello_v(x,y,z,R_,r,m): tube([(x,y+R_*math.cos(a),z+R_*math.sin(a)) for a in [2*math.pi*i/20 for i in range(20)]],r,m,seg=8,closed=True,name='curtain')
def finestra(x0,x1,zb,zt,th,sill,door):
    """telaio bianco cicciotto, cornice interna e davanzale di legno"""
    w=K('#fff3e2'); o=K(MIE); d0,d1=-th*.50,-th*.50-.085; fw=.075; xm=(x0+x1)/2; lf=.062; b0=.10 if door else .062
    F=[(x0,d1,zb,x0+fw,d0,zt),(x1-fw,d1,zb,x1,d0,zt),(x0+.01,d1,zt-fw,x1-.01,d0-.001,zt),(x0+.01,d1,zb,x1-.01,d0-.001,zb+fw)]
    for a,b in ((x0+fw-.01,xm+.006),(xm-.006,x1-fw+.01)):
        F+=[(a,d1+.01,zb+fw-.01,a+lf,d0+.03,zt-fw+.01),(b-lf,d1+.01,zb+fw-.01,b,d0+.03,zt-fw+.01),(a+.01,d1+.01,zt-fw-lf,b-.01,d0+.029,zt-fw+.01),(a+.01,d1+.01,zb+fw-.01,b-.01,d0+.029,zb+fw+b0)]
        zc=(zb+zt)/2 if not door else 1.45; F+=[((a+b)/2-.014,(d0+d1)/2-.016,zb+fw,(a+b)/2+.014,(d0+d1)/2+.016,zt-fw),(a+.02,(d0+d1)/2-.015,zc-.014,b-.02,(d0+d1)/2+.015,zc+.014)]
        quad([(a+lf-.01,(d0+d1)/2,zb+fw+b0-.02),(b-lf+.01,(d0+d1)/2,zb+fw+b0-.02),(b-lf+.01,(d0+d1)/2,zt-fw-lf+.02),(a+lf-.01,(d0+d1)/2,zt-fw-lf+.02)],glass(),name='pane')
    boxes(F,w,bev=.010,seg=4,name='winframe'); z=(zb+zt)/2+(-.25 if door else -.1); pal(xm,d0+.05,z,.022,.022,.022,K(BUR),seg=18); cyl_y(xm,d0+.05,z,.011,.04,K(BUR))
    c=.075; boxes([(x0-c,-.004,zb if not door else 0,x0+.012,.026,zt+c),(x1-.012,-.004,zb if not door else 0,x1+c,.026,zt+c),(x0-c-.012,-.004,zt-.012,x1+c+.012,.032,zt+c+.012)],o,bev=.012,seg=4,name='casing')
    if sill: box(x0-c-.03,d0+.005,zb-.045,x1+c+.03,.075,zb+.004,o,bev=.016,seg=5,name='casing')
def porta(w,y0,y1,z1,m,s):
    """anta con due pannelli e il pomello"""
    w_=K('#fff0dc') if m.name!='walnut' else K('#e58a72'); p=K('#f6c9a4') if m.name!='walnut' else K('#ee9f88'); box(0,y0,.008,w,y1,z1,w_,bev=.012,seg=4,name='leaf')
    for a,b in ((.12,.86),(.98,z1-.12)): box(.11,y0-.009,a,w-.11,y1+.009,b,p,bev=.022,seg=4,name='leaf')
    for y,q in ((y0,-1),(y1,1)): cyl_y(w-.060,y+(0 if q<0 else .03),1.00,.013,.030,K(BUR),name='handle'); pal(w-.060,y+q*.045,1.00,.031,.026,.031,K(BUR),seg=22)
def muri(m):
    """pareti: la tinta dipende dalla stanza (immagine in pianta), boiserie a listelli fino a 92 cm"""
    import contorni as c; f=B+'assets/tex/kaw/'; os.makedirs(f,exist_ok=True); c.mappa(f); nt=m.node_tree; N=nt.nodes.new; L=nt.links.new; p=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'][0]
    def M(op,a,b=None,cl=False):
        n=N('ShaderNodeMath'); n.operation=op; n.use_clamp=cl
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): n.inputs[i].default_value=v
            else: L(v,n.inputs[i])
        return n.outputs[0]
    g=N('ShaderNodeNewGeometry'); sn=N('ShaderNodeSeparateXYZ'); L(g.outputs['True Normal'],sn.inputs[0]); sp=N('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],sp.inputs[0]); nx,ny=sn.outputs[0],sn.outputs[1]; x,y,z=sp.outputs
    px=M('ADD',x,M('MULTIPLY',nx,.07)); py=M('ADD',y,M('MULTIPLY',ny,.07)); uv=N('ShaderNodeCombineXYZ'); L(M('DIVIDE',M('SUBTRACT',px,c.X0),c.LX*c.PASSO),uv.inputs[0]); L(M('DIVIDE',M('SUBTRACT',py,c.Y0),c.LY*c.PASSO),uv.inputs[1])
    T=[]
    for n in ('muri','boiserie'): t=N('ShaderNodeTexImage'); t.image=bpy.data.images.load(f+n+'.png',check_existing=True); t.interpolation='Closest'; t.extension='EXTEND'; L(uv.outputs[0],t.inputs[0]); T.append(t)
    u=M('SUBTRACT',M('MULTIPLY',y,nx),M('MULTIPLY',x,ny)); q=M('ABSOLUTE',M('SUBTRACT',M('FRACT',M('DIVIDE',u,.115)),.5)); so=M('MULTIPLY',M('SUBTRACT',q,.425),14.,True)   # solco
    giu=M('MULTIPLY',M('LESS_THAN',z,.905),T[1].outputs[1]); cor=M('MULTIPLY',M('MULTIPLY',M('GREATER_THAN',z,.905),M('LESS_THAN',z,.958)),T[1].outputs[1])   # fascia e cornice
    a=N('ShaderNodeMix'); a.data_type='RGBA'; L(giu,a.inputs[0]); L(T[0].outputs[0],a.inputs[6]); L(T[1].outputs[0],a.inputs[7]); b=N('ShaderNodeMix'); b.data_type='RGBA'; L(cor,b.inputs[0]); L(a.outputs[2],b.inputs[6]); b.inputs[7].default_value=srgb('#fff3e0')
    d=N('ShaderNodeMix'); d.data_type='RGBA'; d.blend_type='MULTIPLY'; L(M('MULTIPLY',M('MULTIPLY',so,giu),.34),d.inputs[0]); L(b.outputs[2],d.inputs[6]); d.inputs[7].default_value=srgb('#b87a52'); L(d.outputs[2],p.inputs['Base Color'])
    h=M('ADD',M('MULTIPLY',M('SUBTRACT',1,so),giu),M('MULTIPLY',cor,1.9)); bu=N('ShaderNodeBump'); bu.inputs['Distance'].default_value=.008; bu.inputs['Strength'].default_value=.75; L(h,bu.inputs['Height'])
    for l in list(p.inputs['Normal'].links): nt.links.remove(l)
    L(bu.outputs[0],p.inputs['Normal'])

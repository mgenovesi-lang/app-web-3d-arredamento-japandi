from furn import *
from furn import _fin,_fin2
from nuovi import *
from kawaii import *
def studio():
    o,ok,w,bk=g('oak'),g('oakd'),g('walnut'),g('blackm')
    # libreria a tutta parete nord
    with at(.03,3.15,0,0):
        C=shelf(2.58,2.75,.32,4,6,o,heights=[1.15,1,1,1,1,.85]); F=-.30
        def cell(j,i): return C[j][i]
        def bk_(j,i,s,a=0,b=1): x0,x1,z0,z1=cell(j,i); books(x0+.01+(x1-x0-.02)*a,x0+.01+(x1-x0-.02)*b,z0,-.27,s)
        x0,x1,z0,z1=cell(0,0); games((x0+x1)/2-.15,-.16,z0,[0,1,2,3]); games((x0+x1)/2+.15,-.16,z0,[4,5,6])
        x0,x1,z0,z1=cell(0,1); asset('wicker_basket_02',(x0+x1)/2,-.16,z0,0,.95,skip=['lid'])
        x0,x1,z0,z1=cell(0,2); bk_(0,2,1)
        x0,x1,z0,z1=cell(0,3); games((x0+x1)/2-.14,-.16,z0,[7,8,9,10]); games((x0+x1)/2+.16,-.16,z0,[11,0,5])
        bk_(1,0,2); bk_(1,1,3,0,.55); x0,x1,z0,z1=cell(1,1); asset('portable_cassette_player',x0+.45,-.17,z0,-18,1.1)
        x0,x1,z0,z1=cell(1,2); asset('boombox',(x0+x1)/2,-.17,z0,4,.72); bk_(1,3,4)
        x0,x1,z0,z1=cell(2,0); asset('vintage_spacecraft_instrument',(x0+x1)/2,-.16,z0,6,1); bk_(2,1,5); x0,x1,z0,z1=cell(2,2); mochi(x0+.10,-.22,z0,8,.11,'pulcino','#ecd08d'); ship((x0+x1)/2+.05,-.16,z0+.045,80,1.05); tube([((x0+x1)/2+.05,-.16,z0),((x0+x1)/2+.05,-.16,z0+.06)],.004,bk); bk_(2,3,6,.35,1); x0,_,z0,_=cell(2,3); d20(x0+.1,-.18,z0,.06,g_c('#b4532f'),20)
        bk_(3,0,7,0,.6); x0,x1,z0,z1=cell(3,0); asset('potted_plant_04',x1-.11,-.16,z0,30,.85); x0,x1,z0,z1=cell(3,1); asset('Camera_01',x0+.17,-.17,z0,-14,1.1); asset('binoculars',x1-.17,-.16,z0-.006,20,.95); bk_(3,2,8); x0,x1,z0,z1=cell(3,3); robot(x0+.14,-.17,z0,-12,1.05); bookstack(x1-.16,-.17,z0,4,3)
        x0,x1,z0,z1=cell(4,0); asset('ceramic_vase_02',x0+.16,-.16,z0,0,.95); asset('concrete_cat_statue',x1-.14,-.16,z0,-160,1); bk_(4,1,9); bk_(4,2,10,0,.5); x0,x1,z0,z1=cell(4,2); mochi(x1-.13,-.19,z0,-6,.17,'rana','#a9b98f'); bk_(4,3,11)
        x0,x1,z0,z1=cell(5,0); asset('wicker_basket_01',(x0+x1)/2,-.16,z0,0,.85); bk_(5,1,12,0,.5); x0,x1,z0,z1=cell(5,3); asset('wicker_basket_01',(x0+x1)/2,-.16,z0,0,.85); x0,x1,z0,z1=cell(5,2); games((x0+x1)/2,-.16,z0,[3,8,2])
        for j in (2,3,4): 
            for i in range(4): x0,x1,z0,z1=cell(j,i); led_strip(x0+.03,-.285,z1-.004,x1-.03,-.277,z1,1.1)
    # postazione su parete ovest con doghe
    with at(0,2.78,0,-90): pass
    with at(0,.02,0,90):
        slats(2.76,0,3.2,o); led_strip(.1,-.05,3.17,2.7,-.04,3.18,9)
        # scrivania
        box(.22,-.80,.704,2.42,-.06,.75,o,bev=.008,seg=3)
        for x in (.34,2.30): 
            for y in (-.72,-.14): cyl(x,y,0,.715,.022,o,r2=.030)
            tube([(x,-.72,.62),(x,-.14,.62)],.013,o)
        box(1.72,-.74,.585,2.28,-.12,.712,o,bev=.003); box(1.98,-.745,.60,2.02,-.74,.70,bk)
        box(.72,-.70,.7505,1.62,-.36,.7535,mat('mat_','#3a4038',.9,bump=.6,bscale=700),bev=.0015)
        with at(1.17,-.24,.75): monitor(.82,.345,'ultra',2.0,curve=.035,zc=.33)
        with at(1.80,-.27,.75,-24): monitor(.31,.55,'vert',1.7,zc=.36)
        keyboard(1.10,-.53,.7535); loft([(1.41,-.53,.029,.052,.7535,2.3),(1.41,-.53,.031,.055,.768,2.3),(1.41,-.525,.024,.044,.787,2.2),(1.41,-.52,.008,.016,.792,2)],mat('mouse','#e6dccb',.5))
        pc(.27,-.60,.75,0); headphones(.60,-.23,.75,20); 
        with at(.60,-.23,.7075,20): [orecchio(q*.045,.182,.042,.034,0,.012,liscio('#e6b1a2'),None,q*20) for q in (-1,1)]
        boba(2.12,-.55,.7505,.85,-14);
        
        for x in (.60,): pass
        asset('stationery_supplies',2.13,-.22,.7505,20,1,pick=['pencilcup']); [tube([(2.13+.01*math.cos(a),-.22+.01*math.sin(a),.76),(2.13+.035*math.cos(a),-.22+.035*math.sin(a),.76+.13+.02*k)],.0036,g_c(c)) for k,(a,c) in enumerate(((0,'#b4532f'),(1.5,'#262b36'),(2.9,'#d9b26a'),(4.4,'#8d987f')))]
        asset('industrial_microscope',.56,-.62,.7505,-35,.0001)
        asset('potted_plant_04',2.30,-.52,.7505,60,.72); d20(1.60,-.60,.7505,.016,g_c('#b4532f')); d20(1.565,-.635,.7505,.013,g_c('#3c5a72'),30)
        cyl(.66,-.50,.7505,.835,.038,mat('mug','#5e6a5b',.35)); cyl(.66,-.50,.828,.8355,.034,mat('tea','#5a3018',.1),bev=0)
        asset('desk_lamp_arm_01',2.18,-.38,.7505,200,.0001)
    light('AREA',.62,1.2,.98,2.2,'#dfe4ff',.75,.3,ry=90,spread=150)
    # seduta da scrivania
    deskchair(1.02,1.30,-72,g('sagef'))
    with at(1.02,1.30,0,-72): # orecchie da gatto sulla sedia da gaming
        with at(0,.235,.80,0,rx=-10): [orecchio(q*.150,.240,.120,.090,.005,.055,g('sagef'),rosaf(),q*9) for q in (-1,1)]
    capibara(2.00,.88,.024,196,1.05)
    # parete est, di fronte: scrivania da ricamo con Brother NV880E e iMac rosa
    with at(3.77,2.30,0,-90):   # x lungo la parete da nord a sud, fronte verso la stanza
        L=2.14; T=.752
        box(0,-.73,T-.046,L,-.004,T,o,bev=.008,seg=3)
        for x in (.09,L-.09):
            for y in (-.65,-.09): cyl(x,y,0,T-.035,.022,o,r2=.030)
            tube([(x,-.65,.60),(x,-.09,.60)],.013,o)
        box(.16,-.66,T-.105,L-.16,-.64,T-.036,o,bev=.002,axis=0)
        with at(.455,-.401,T): brother()
        with at(1.44,-.315,T,-13): imac(); magic(-.035,-.225,.155,-.215)
        with at(1.62,-.10,0): cassettiera(.40,.50,.60,5)
        # a destra: stoffe, forbici, luce
        z=stoffe(1.96,-.17,T+.0005,('#efe6d6','#d7a598','#97a58c','#e4d2ae','#86a3ab'),.25,.20,4); forbici(1.93,-.50,T+.001,28); mochi(2.03,-.37,T,-24,.105,'gatto','#e9b9ad','dorme')
        asset('stationery_supplies',1.02,-.10,T+.0005,0,1,pick=['pencilcup']); [tube([(1.02+.012*math.cos(a),-.10+.012*math.sin(a),T+.01),(1.02+.034*math.cos(a),-.10+.034*math.sin(a),T+.135+.02*k)],.0036,g_c(c)) for k,(a,c) in enumerate(((.4,'#cf8276'),(1.7,'#262b36'),(3.1,'#97a58c'),(4.4,'#dcb060')))]
        # fili a parete sopra la macchina
        with at(.10,0,1.20): fili(.80,.66,8)
        led_strip(.13,-.047,1.193,.87,-.040,1.199,3.2)
        # mensola sopra l'iMac con stoffe e telai, ricami finiti appesi
        box(1.03,-.235,1.508,2.12,0,1.545,o,bev=.004,seg=3); led_strip(1.06,-.225,1.501,2.09,-.218,1.507,3.2)
        stoffe(1.20,-.12,1.545,('#d9b26a','#f1e8d9','#d7a598','#8c9880','#3c5a72'),.24,.18,0,3); asset('wicker_basket_01',1.50,-.12,1.545,0,.80); asset('potted_plant_04',1.72,-.12,1.545,20,.90); mochi(1.94,-.12,1.545,-6,.17,'coniglio','#f3e6d8')
        telaietto(1.24,2.06,.155,'r_d20'); telaietto(1.60,2.10,.125,'r_fiore'); telaietto(1.92,2.04,.140,'r_monti')
    with at(0,0,.024): deskchair(2.72,1.16,78,g('linenw'))
    # angolo retrogaming fra la finestra e la scrivania da ricamo
    with at(3.02,0,0,180):
        box(0,-.44,.12,.82,0,.50,o,bev=.004); [box(.02+i*.392,-.451,.14,.02+i*.392+.386,-.44,.48,o,bev=.002,axis=2) for i in range(2)]; [box(.02+i*.392+.13,-.4525,.448,.02+i*.392+.256,-.449,.462,bk,bev=.001) for i in range(2)]
        for x in (.07,.75):
            for y in (-.38,-.06): cyl(x,y,0,.12,.016,o)
        asset('television_02',.55,-.22,.50,0,.94); asset('gamepad',.17,-.29,.5005,25,.9); bookstack(.17,-.11,.50,3,8,90)
        x=.155; box(x-.51,-.034,1.395,x+.51,0,1.485,w,bev=.007,seg=3); [box(x+q,-.085,1.435,x+q+.022,-.02,1.515,w,bev=.004) for q in (-.34,.31)]; asset('antique_katana_01',x,-.062,1.495,0,1.0,ry=90,ground=False)
        pic(-.13,-.001,2.05,0,.50,.67,'a_d20',g('black')); pic(.45,-.001,2.05,0,.50,.67,'a_star',g('black'))
    rug(1.36,.52,3.16,2.32,g('knit'),rnd=True)
    with at(1.98,0,0,180): radiator(1.3,.5)
    with at(1.98+.16,.0,0,180): curtains(.0,1.68,.02,3.1,-.13)
    akari(1.95,1.55,2.48,.29,.72,48)

def neonata():
    """stanza per una neonata: lettino a sbarre vuoto e lontano dalla finestra, poltrona da allattamento, fasciatoio, palestrina"""
    o=g('oak')
    _cameretta()
    with at(1.17,5.575): lettino()
    qx=.06 if KAW else 0; poltrona(.565+qx,4.90-qx*.4,50,g('teddy')); cush(.50+qx,4.955-qx*.4,.565,50,68,rosaf(),.38,.30,.11)
    # tavolino con biberon e lucina
    rtable(.245,4.17,.34,.50,o,3,.022); biberon(.17,4.12,.50); d20lamp(.27,4.20,.575,.072,5,False,.0035,10); 
    # tappeto, palestrina, libretto ad alto contrasto, orsacchiotto
    rug(.62,3.72,1.72,4.82,tmat('rgk','curly_teddy_natural',.5,gray=True,val=1.3,tint='#eadacb',sheen=.5,nor=1.4),rnd=True,th=.03)
    with at(0,0,.010): palestrina(1.20,4.36,14)
    bear(.83,4.02,.028,-150,.72)
    with at(1.36,3.92,.0305,-24):
        for i in range(4):
            with at(-.20+i*.10,0,0,(26 if i%2 else -26)): box(-.052,-.0045,0,.052,.0045,.112,mat('cart','#f4f1ea',.7),bev=.002,seg=3); quad([(-.0495,-.0049,.003),(.0495,-.0049,.003),(.0495,-.0049,.109),(-.0495,-.0049,.109)],imat('i_bn',A('i_bn'),.6),name='art',uv=((i/4,0),((i+1)/4,0),((i+1)/4,1),(i/4,1))); quad([(.0495,.0049,.003),(-.0495,.0049,.003),(-.0495,.0049,.109),(.0495,.0049,.109)],imat('i_bn',A('i_bn'),.6),name='art',uv=((1-(i+1)/4,0),(1-i/4,0),(1-i/4,1),(1-(i+1)/4,1)))
    # parete sud: fasciatoio, mensola, quadri
    with at(1.40,3.25,0,180):
        W=.98; fasciatoio(W,.50,.86); pannolini(.12,-.12,.862); biberon(.055,-.30,.861,.95); cyl(.13,-.31,.861,.935,.036,mat('crema','#e9d6c8',.35),seg=36); cyl(.13,-.31,.935,.950,.037,g('oak'),seg=36)
        box(.02,-.19,1.407,W-.02,0,1.443,o,bev=.004,seg=3); libretti(.05,.32,1.443,-.18); asset('carved_wooden_elephant',.46,-.10,1.443,18,1.35); asset('potted_plant_04',.84,-.10,1.443,0,.9)
        for i,(x,c) in enumerate(((.62,'#d58c78'),(.67,'#97a58c'),(.645,'#dcb878'))): box(x-.024,-.12,1.443+(i==2)*.049,x+.024,-.072,1.491+(i==2)*.049,g_c(c),bev=.003)
        pic(.27,-.001,1.98,0,.44,.44,'a_coniglio',o,pas=.0); pic(.74,-.001,1.98,0,.40,.52,'a_livello1',o,pas=.0)
    asset('wicker_basket_02',.215,3.50,0,20,.95)
    # parete ovest: pioli con i vestitini
    with at(0,3.27,1.62,90): pioli(.79,3); abitino(.1317,-.035,'body','#efe3d2',.80); abitino(.395,-.035,'abito','#dba99b',.80); abitino(.6583,-.035,'sacco','#a3ae97',.80)
    pic(1.93,3.25,1.60,180,.62,.42,'a_whale',o,pas=.02); pic(2.48,3.60,1.60,-90,.50,.28,'a_moon',o,pas=.0)
    mochi(.46,3.92,0,150,.15,'coniglio','#e6b9ad','dorme')
def _cameretta():
    """cio' che resta uguale mentre la bambina cresce: murale, pianeti di feltro, tenda, nuvola"""
    o=g('oak'); quad([(0,5.5985,0),(2.48,5.5985,0),(2.48,5.5985,3.2),(0,5.5985,3.2)],imat('mural',A('m_neonata'),.85),name='mural'); giostrina(1.79,5.22,2.12)
    with at(0,5.22+.06,0,-90): curtains(-.02,1.23,.93,3.05,.085 if KAW else -.10)
    # nuvola
    with at(1.10,4.20,2.50):
        for x,y,z,r in ((0,0,0,.17),(.17,.02,-.02,.13),(-.17,-.01,-.02,.135),(.07,.06,.09,.12),(-.08,.03,.08,.12)):
            with at(x,y,z): q=lathe([(r*math.cos(a),r*.86*math.sin(a)) for a in [math.radians(t*180/20-90) for t in range(21)]],washi(),seg=32,ang=80); q.visible_shadow=False; q.lightgroup='lamp'
        cyl(0,0,.1,.70,.0025,g('blackm'),seg=8); warm(30,0,0,0,.18)
    switch(2.48,4.86,1.05,-90)
def neo3():
    """la stessa stanza a 3 anni: letto a casetta basso, giochi e libri alla sua altezza, tavolino con funghetti"""
    o=g('oak'); _cameretta()
    with at(.74,5.575): lettocasetta(1.68,.80)
    bear(1.93,5.02,.334,166,.78); mochi(1.64,4.95,.331,-6,.17,'coniglio','#f3e6d8','dorme'); mochi(1.05,5.10,.335,20,.15,'axolotl','#eab0a6')
    tappetofiore(1.20,4.06,.50,.50,tmat('rgk','curly_teddy_natural',.5,gray=True,val=1.45,tint='#f3e4d8',sheen=.5,nor=1.4),8,.03,centro=tmat('rgc','curly_teddy_natural',.5,gray=True,val=1.4,tint='#dcb878',sheen=.5,nor=1.4))
    cubi(1.42,4.18,.031,24); impila(1.02,3.80,.031,.95); capibara(1.30,3.78,.028,140,.62)
    # tavolino e sgabelli a fungo sotto la finestra
    rtable(.36,4.36,.52,.42,o,3,.022); fungosgab(.70,4.56,'#cf8276',-60,.25); fungosgab(.36,3.88,'#97a58c',152,.25,'dorme')
    ciotola_mochi(.42,4.30,.42,70); tazzag(.27,4.46,.42,'#d7a598',60); tazzag(.24,4.25,.42,'#a9b59d',80);
    # parete sud: mobile basso con i cesti, libri di faccia, metro
    with at(1.50,3.25,0,180):
        C=shelf(1.06,.62,.30,3,2,o,plinth=.05)
        for i,c in enumerate(('#97a58c','#dcb878','#d7a598')): x0,x1,z0,z1=C[0][i]; box(x0+.012,-.29,z0+.002,x1-.012,-.03,z1-.05,tmat('bin'+c,'rough_linen',.35,gray=True,val=1.7,tint=c),bev=.02,seg=3,smooth=False); box((x0+x1)/2-.045,-.2935,z1-.115,(x0+x1)/2+.045,-.288,z1-.095,g('blackm'))
        x0,x1,z0,z1=C[1][0]; mochi((x0+x1)/2-.06,-.16,z0,0,.15,'rana','#a9b98f'); mochi((x0+x1)/2+.08,-.15,z0,0,.11,'pulcino','#ecd08d'); x0,x1,z0,z1=C[1][1]; train_mini((x0+x1)/2,-.16,z0); x0,x1,z0,z1=C[1][2]; robot(x0+.10,-.16,z0,8,.85); mochi(x1-.09,-.16,z0,0,.13,'gatto','#cbb7a4','dorme')
        gattolamp(.15,-.15,.62,0,1.15,3); dollhouse(.56,-.165,.62); asset('potted_plant_04',.94,-.15,.62,0,.9)
        with at(.04,0,1.12): libretti_fronte(('a_whale','a_coniglio','a_dino'),.98)
        pic(.29,-.001,1.72,0,.40,.32,'k_gatti',o,pas=.0); pic(.76,-.001,1.75,0,.38,.50,'a_livello3',o,pas=.0)
    pic(1.90,3.25,.95,180,.20,1.00,'k_metro3',o,pas=.0,ft=.012,d=.026); pic(2.48,3.60,1.60,-90,.50,.28,'a_moon',o,pas=.0)
    asset('wicker_basket_02',.215,3.47,0,20,.90)
    with at(0,3.27,1.16,90): pioli(.74,2); abitino(.185,-.035,'abito','#dcb878',1.14); abitino(.555,-.035,'body','#a3ae97',1.05)

def neo6():
    """la stessa stanza a 6 anni: letto vero, scrivania sotto la finestra, libreria con le orecchie da gatto"""
    o=g('oak'); bk=g('blackm'); _cameretta()
    with at(.53,5.57): lettogatto(1.90,.88)
    bear(1.88,5.33,.506,160,.80); capibara(1.02,5.12,.510,28,.70); mochi(1.55,5.28,.491,-8,.18,'coniglio','#f3e6d8');
    # scrivania
    with at(0,3.46,0,90):
        W,D,H=1.14,.52,.60; box(0,-D,H-.036,W,-.004,H,o,bev=.008,seg=3); [cyl(x,y,0,H-.026,.017,o,r2=.024) for x in (.06,W-.06) for y in (-D+.06,-.06)]; box(.05,-.05,H-.10,W-.05,-.03,H-.027,o,bev=.002,axis=0); box(W-.42,-D+.03,H-.105,W-.08,-.06,H-.027,o,bev=.002)
        cyl_y(W-.25,-D+.031,H-.066,.011,.016,bk); box(.40,-.43,H+.0004,.74,-.19,H+.0012,mat('foglio','#fbf8f1',.85),bev=0); quad([(.405,-.425,H+.0016),(.735,-.425,H+.0016),(.735,-.195,H+.0016),(.405,-.195,H+.0016)],imat('i_disegno',A('i_disegno'),.85),name='art')
        fungolamp(.13,-.17,H,1.15,p=3.5,r=20); asset('stationery_supplies',.95,-.13,H+.0005,0,1,pick=['pencilcup']); [tube([(.95+.012*math.cos(a),-.13+.012*math.sin(a),H+.01),(.95+.034*math.cos(a),-.13+.034*math.sin(a),H+.135+.012*k)],.0040,g_c(c)) for k,(a,c) in enumerate(((.4,'#cf8276'),(1.5,'#dcb060'),(2.6,'#97a58c'),(3.7,'#8fa6ae'),(4.9,'#b4532f')))]
        for i,(x,y,a,c) in enumerate(((.78,-.36,60,'#cf8276'),(.80,-.28,82,'#8fa6ae'),(.36,-.38,-70,'#dcb060'))):
            with at(x,y,H+.0052,a,ry=90): cyl(0,0,-.055,.055,.0044,g_c(c),seg=10,bev=0)
        mochi(.36,-.11,H,0,.10,'gatto','#efe6da','sorriso'); d20(1.05,-.30,H,.022,g_c('#97a58c'),20); d20(1.02,-.36,H,.015,g_c('#cf8276'),50); boba(.22,-.36,H,.85,20); bookstack(.62,-.10,H,2,5,85)
    with at(.88,4.02,0,-78,s_=.80): chair(0,0,0,seat=rosaf())
    tappetofiore(1.54,4.22,.44,.44,tmat('rgk6','curly_teddy_natural',.5,gray=True,val=1.45,tint='#dfe2d2',sheen=.5,nor=1.4),7,.03); nuvola(1.70,4.34,.028,-24,.72)
    # parete sud: libreria-gatto, metro, zaino
    with at(1.52,3.25,0,180):
        C=libreriagatto(.88,1.16,.28,2,4)
        x0,x1,z0,z1=C[0][0]; games(x0+.17,-.14,z0,[1,8,4],.27,.24); x0,x1,z0,z1=C[0][1]; box(x0+.015,-.265,z0+.002,x1-.015,-.03,z1-.05,tmat('bin#d7a598','rough_linen',.35,gray=True,val=1.7,tint='#d7a598'),bev=.02,seg=3,smooth=False)
        x0,x1,z0,z1=C[1][0]; libretti(x0+.02,x1-.12,z0,-.19,5); mochi(x1-.065,-.15,z0,0,.105,'pulcino','#ecd08d'); x0,x1,z0,z1=C[1][1]; libretti(x0+.01,x1-.02,z0,-.19,8)
        x0,x1,z0,z1=C[2][0]; mochi(x0+.09,-.15,z0,0,.14,'rana','#a9b98f'); robot(x1-.10,-.15,z0,-8,.80); x0,x1,z0,z1=C[2][1]; libretti(x0+.01,x0+.22,z0,-.19,11); d20(x1-.12,-.15,z0,.052,g_c('#cf8276'),20); d20(x1-.05,-.20,z0,.026,g_c('#8fa6ae'),50)
        x0,x1,z0,z1=C[3][0]; libretti(x0+.01,x1-.02,z0,-.19,14); x0,x1,z0,z1=C[3][1]; ship((x0+x1)/2,-.15,z0+.035,64,1.05); tube([((x0+x1)/2,-.15,z0),((x0+x1)/2,-.15,z0+.05)],.003,bk)
        gattolamp(.28,-.14,1.16,0,1.15,3); maneki(.56,-.14,1.16,-8,.95); rocket(.43,-.13,1.16,.52); pic(.22,-.001,1.78,0,.40,.52,'a_livello6',o,pas=.0); pic(.68,-.001,1.72,0,.42,.32,'k_gatti',o,pas=.0)
    pic(1.92,3.25,.95,180,.20,1.00,'k_metro6',o,pas=.0,ft=.012,d=.026)
    with at(2.48,3.85 if KAW else 3.90,1.34,-90): pioli(.58,3); zaino(.10,-.032,0); abitino(.485,-.035,'abito','#97a58c',1.0)
    pic(2.48,3.60,1.86,-90,.50,.28,'a_moon',o,pas=.0)
def train_mini(x,y,z):
    """trenino di legno con tre vagoni"""
    for i,(c,d) in enumerate((('#b4532f','#33483f'),('#dcb878','#efe6d6'),('#8fa6ae','#efe6d6'))):
        with at(x-.085+i*.085,y,z,0): box(-.035,-.022,.014,.035,.022,.024,g('oak'),bev=.002); box(-.032,-.020,.024,.032 if i else .004,.020,.056 if i else .070,g_c(c),bev=.004); [cyl_y(a,b,.013,.0125,.008,g('blackm')) for a in (-.022,.022) for b in (-.022,.022)]
        if i==0:
            with at(x-.085+i*.085,y,z,0): cyl_x(.018,0,.042,.017,.030,g_c(c)); cyl(.022,0,.056,.082,.007,g('blackm'),r2=.010,seg=16)

def corridoio():
    o=g('oak')
    rug(4.05,4.72,9.55,5.36,tmat('runner','hessian_230',.4,gray=True,val=1.55,tint='#cdbb9d',nor=1.4),border=g('ink'),fringe=True,th=.018)
    # mensola espositiva parete nord
    with at(4.1,5.6,0,0):
        box(0,-.15,1.008,4.75,0,1.045,o,bev=.004,seg=3); box(0,-.150,1.040,4.75,-.136,1.067,o,bev=.004,seg=3)
        led_strip(.05,-.03,1.001,4.7,-.02,1.007,6)
        z=1.0455
        asset('carved_wooden_elephant',.28,-.075,z,15,1.25); asset('vintage_spacecraft_instrument',0,0,-9,0,.001); ship(.75,-.078,z,90,.60); [mochi(px,-.078,z,(i*37)%16-8,.088,k_,c_,u_) for i,(px,k_,c_,u_) in enumerate(((1.00,'gatto','#e6b9ad','w'),(1.80,'coniglio','#f3e6d8','dorme'),(2.62,'rana','#a9b98f','w'),(3.02,'orso','#b9977a','w'),(3.40,'pulcino','#ecd08d','w')))]; maneki(4.22,-.078,z,-6,.85); asset('Camera_01',1.27,-.080,z,-4,.55); d20(1.55,-.08,z,.045,g_c('#33483f'),12); d20(1.65,-.09,z,.028,g_c('#b4532f'),40)
        asset('portable_cassette_player',1.98,-.078,z,-6,1.0); robot(2.42,-.08,z,-10,.78); asset('brass_vase_03',2.82,-.078,z,0,.9); rocket(3.2,-.08,z,.58); asset('retro_multimeter',3.6,-.08,z,0,.0001); asset('ceramic_vase_01',3.62,-.08,z,0,.62); asset('potted_plant_04',4.02,-.08,z,0,.7); chessk(4.42,-.08,z)
        for i,(im,w,h) in enumerate((('a_pad',.72,.50),('a_konami',.36,.70),('a_lorenz',.50,.66),('a_rule30',.86,.47),('a_ridge',.50,.66),('a_maze',.54,.54))):
            x=[.42,1.06,1.60,2.42,3.24,3.93][i]; pic(x,0,1.78,0,w,h,im,g('black') if i%2 else o,pas=.045)
    # forziere e fuji in fondo al corridoio
    asset('treasure_chest',3.12,5.30,0,0,.82); pic(3.12,5.6,1.62,0,1.02,.78,'a_fuji',g('black'),pas=.05)
    with at(3.77,3.86,0,-90): pic(.0,0,1.60,0,.50,.66,'a_crane',o,pas=.045)
    asset('dry_branches_medium_01',0,0,-9,0,.001)
    with at(8.15,4.43,0,180): pic(0,0,1.62,0,1.30,.90,'a_topo',o,pas=.05)
    # faretti
    for x in (4.6,5.7,6.8,7.9,9.0,10.1): spot(x,5.05,26)
    for x,y in ((3.15,5.0),(3.15,3.95)): spot(x,y,24)
    switch(3.77,4.36,1.05,-90) if False else None
def chessk(x,y,z):
    asset('chess_set',x,y,z,0,1.7,pick=['piece_king_black']); asset('chess_set',x+.09,y,z,20,1.7,pick=['piece_knight_white_01'])
def camera():
    o,w=g('oak'),g('walnut')
    # testata a parete est
    with at(7.55,4.10,0,-90): slats(4.05,0,1.15,o); box(-.01,-.056,1.142,4.06,0,1.176,o,bev=.005,seg=3); led_strip(.05,-.012,1.178,4.0,-.006,1.182,7,rx=180) 
    with at(6.47,1.97):  # letto, testa +x
        box(-1.12,-.92,.14,1.03,.92,.26,o,bev=.006,seg=3); box(-.98,-.78,0,.95,.78,.14,g('black'),bev=.002)
        box(-1.02,-.81,.255,1.02,.81,.262,g('blackm')); soft(-1.0,-.80,.26,1.0,.80,.50,g('linenw'),r=.06,puff=.008)
        with at(0,0,.0): drape('bed',srgbmat('#f4a6a0') if KAW else g('linen'),.058,puff=.028)
        for s in (-1,1): 
            cush(.80,s*.39,.62,90,-38,g('linenw'),.72,.46,.17); cush(.62,s*.36,.62,90+s*4,-34,srgbmat('#f8d389') if KAW and s>0 else srgbmat('#f7b9b2') if KAW else g('sagef'),.58,.42,.15)
        cush(.44,.02,.60,90,-40,srgbmat('#a9b8ec') if KAW else g('rust'),.50,.30,.12); mochi(.10,-.46,.586,-68,.24,'axolotl','#eab0a6'); mochi(.06,.40,.586,-62,.21,'gatto','#d8d0c6','dorme')
        # plaid piegato in fondo al letto
        for i,(z0,a,c) in enumerate(((.560,3,'#a3ae97'),(.587,2.2,'#a3ae97'),(.614,2.6,'#a3ae97'),(.644,-1.5,'#efe2cf'),(.668,-1.0,'#efe2cf'))):
            q=.012*(i%2)+(.05 if i>2 else 0)
            with at(-.68,-.04,0,a): soft(-.235+q,-.62+q*2,z0,.235-q*.6,.62-q*1.6,z0+.031,(tmat('plaidt' if i<3 else 'vrosa','rough_linen',.3) if KAW else tmat('plaid'+c,'rough_linen',.3,gray=True,val=1.75,tint=c,sheen=.4,spec=.1,nor=1.4)),r=.0148,puff=.006,n=26,wr=.009)
    for y,k in ((.72,0),(3.22,1)):
        with at(7.50,y+.23,0,-90):
            box(-.004,-.404,.291,.464,0,.325,o,bev=.006,seg=3); box(0,-.40,.116,.46,0,.145,o,bev=.004); box(0,-.40,0,.028,0,.320,o,bev=.004); box(.432,-.40,0,.46,0,.320,o,bev=.004)
            if k==0: bookstack(.17,-.20,.325,3,4,10); asset('alarm_clock_01',.35,-.18,.325,-10,.85); d20lamp(.15,-.2,.60,.0001,.01,cord=False) if False else None
            else: tazzag(.13,-.25,.325,'#d7a598',10); gattolamp(.33,-.20,.325,0,1.0,2.5)
            bookstack(.17,-.21,.146,3,31+k,4) if k else asset('wicker_basket_01',.23,-.2,.146,0,.8)
    d20lamp(7.27,.72+.0,1.02,.135,14,True,.0055,10) ; akari(7.27,3.22,1.05,.13,1.0,12)
    pic(7.55-.0,1.97,1.98,-90,1.70,.86,'a_moon',g('black'),pas=.03)
    pic(5.14,4.33,1.62,0,.62,.82,'a_star',o,pas=.05)
    # armadio parete ovest: telai rovere + pannelli washi
    with at(3.87,.42,0,90):
        W_,H_,D_=3.80,2.62,.60; box(0,-D_+.03,0,W_,0,H_,o,bev=.003); n=4; pw=W_/n; pn=mat('shoji','#efe7d8',.85,bump=.25,bscale=60)
        for i in range(n):
            x0=i*pw+.004; x1=(i+1)*pw-.004; y=-D_-(.022 if i%2 else 0); fr=.045
            box(x0+.01,y+.006,.07,x1-.01,y+.02,H_-.04,pn,bev=0)
            boxes([(x0,y,.06,x0+fr,y+.028,H_-.03),(x1-fr,y,.06,x1,y+.028,H_-.03),(x0,y,H_-.03-fr,x1,y+.028,H_-.03),(x0,y,.06,x1,y+.028,.06+fr*1.6)]+[(x0,y+.002,z-.007,x1,y+.02,z+.007) for z in (.62,1.12,1.62,2.12)]+[(x0+(x1-x0)*k/3-.007,y+.003,.06,x0+(x1-x0)*k/3+.007,y+.021,H_-.03) for k in (1,2)],o,bev=.001,name='shojiF')
            box((x0+.052) if i%2==0 else (x1-.07),y-.002,1.0,(x0+.070) if i%2==0 else (x1-.052),y+.004,1.16,g('blackm'),bev=.004) if False else None
        box(0,-D_-.03,0,W_,-D_+.03,.06,g('black')); 
        for x,s in ((.5,.95),(1.25,.95)): asset('wicker_basket_01',x+.1,-.32,H_,0,1.05)
        asset('ceramic_vase_02',2.45,-.3,H_,0,1.15); asset('ceramic_vase_04',2.72,-.34,H_,0,1.1)
    rug(4.85,.55,6.9,3.45,tmat('rgcam','caban',.5) if KAW else g('teddy'),th=.030)
    with at(0,0,.0425): pantofole(5.10,1.62,96)
    with at(5.98,0,0,180): radiator(1.36,.5)
    with at(5.98+.28,0,0,180): curtains(0,1.95,.02,3.12,-.14,side=.28)
    asset('Ukulele_01',7.52,3.90,1.45,-90,1.0,rx=0)
    akari(5.75,2.2,2.42,.36,.62,60)
    pc_=0
    asset('potted_plant_02',7.12,.0001+.42,0,40,.001)
    switch(6.80,4.33,1.05,0)
def salotto():
    o,w,bk=g('oak'),g('walnut'),g('blackm')
    rug(8.0,.55,10.1,3.15,tmat('rgs','caban',.4,gray=True,val=1.9,tint='#d9cdb8',sheen=.4,nor=1.5),border=g('ink'),fringe=False,th=.026)
    with at(7.67,.78,0,90):
        sofa(2.5,.98,g('teddy'),2); cush(.38,-.50,.62,12,62,g('sagef'),.50,.50,.17); cush(.86,-.55,.58,-8,60,g('rust'),.38,.38,.14); cush(2.10,-.50,.62,-14,62,tmat('chk','wool_boucle' if os.path.exists(TEX+'wool_boucle_diff.jpg') else 'poly_wool_herringbone',.3,gray=True,val=1.4,tint='#4c5563',sheen=.3),.50,.50,.17)
        onigiri(1.66,-.46,.466 if KAW else .460,-5,14,.34); capibara(1.26,-.66,.437,16,.78)
        # sopra il divano
        pic(.62,.02,1.72,0,.74,.98,'a_wave',o); pic(1.62,.02,1.72,0,.98,.74,'a_mtn',o)
    with at(7.98,3.80):
        cyl(0,0,0,.025,.15,g('black')); cyl(0,0,.02,1.35,.010,g('black')); 
    akari(7.98,3.80,1.52,.21,1.35,26,cord=False)
    # tavolino
    rtable(9.18,1.98,.92,.36,o,3,.032); rtable(9.72,2.62,.46,.44,w,3,.026)
    asset('chess_set',9.12,1.90,.36,24,.80)
    asset('tea_set_01',9.40,2.26,.36,150,.95,pick=['cup_small_01','saucer_circular_04']) if False else None
    asset('carved_wooden_plate',9.72,2.62,.44,0,.9); asset('croissant',9.70,2.65,.460,30,.85); asset('lemon',9.775,2.57,.463,0,.70,rx=80)
    # parete media
    with at(10.75,2.50,0,-90):
        slats(2.47,0,3.2,o)
        asset('modern_wooden_cabinet',1.18,-.30,0,0,.98,skip=['path'])
        quad([(.45,-.075,.98),(2.01,-.075,.98),(2.01,-.075,1.86),(.45,-.075,1.86)],nosample(imat('s_tv',A('s_tv'),.2,emit=1.5)),lg='lamp',name='tv')
        boxes([(.437,-.078,.967,2.023,-.03,.98),(.437,-.078,1.86,2.023,-.03,1.873),(.437,-.078,.967,.45,-.03,1.873),(2.01,-.078,.967,2.023,-.03,1.873),(.5,-.05,1.0,1.95,-.03,1.84)],bk,bev=.001)
        light('AREA',1.23,-.10,1.42,3.5,'#ffc9a6',1.5,.8,rx=90,spread=150)
        z=.665
        asset('gaming_console',.40,-.28,z,-6,.95); asset('gamepad',.78,-.32,z,10,.8); maneki(2.16,-.28,z,10,1.25); asset('potted_plant_04',.13,-.25,z,0,1.05); zz=bookstack(1.82,-.28,z,3,14,90); d20(1.82,-.28,zz-(.0005 if KAW else .004),.04,g_c('#b4532f'),15)
        led_strip(.05,-.05,3.165,2.42,-.04,3.175,8)
        box(1.0,-.36,z,1.5,-.27,z+.06,bk,bev=.012,seg=3)
    # piante e tende
    plant_p(8.08,.40,.78)
    poltronaorso(8.92,3.80,28)
    with at(10.14+.03,0,0,180): curtains(0,1.52,.02,3.12,-.13,open_=.42,side=.22)
    asset('Ukulele_01',0,0,-9,0,.001)
    akari(9.2,2.0,2.38,.38,.60,64)
    switch(9.50,4.33,1.05,0)
    # scorrevole shoji (lato cucina)
    with at(10.87,2.70,0,-90) if False else at(10.87,1.72,0,90):
        shoji_door(.96,2.32)
    with at(10.87,1.60,0,90): box(0,-.06,2.36,2.12,-.0,2.41,bk,bev=.002)
    # mensola alta parete nord
    with at(8.75,4.33): 
        box(-.95,-.22,1.538,.70,0,1.575,o,bev=.004,seg=3); books(-.93,-.42,1.575,-.18,51); ship(-.18,-.112,1.61,90,.85); tube([(-.18,-.115,1.575),(-.18,-.115,1.62)],.003,bk); mochi(.08,-.11,1.575,6,.15,'gatto','#cbb7a4'); mochi(.25,-.11,1.575,-6,.13,'rana','#a9b98f'); fungolamp(.49,-.115,1.575,1.05,r=8)
        box(-.95,-.22,1.968,.70,0,2.005,o,bev=.004,seg=3); asset('television_02',-.62,-.12,2.005,0,.0001); books(-.2,.68,2.005,-.18,52); asset('ceramic_vase_03',-.80,-.11,2.005,0,.8); asset('ceramic_vase_02',-.52,-.115,2.005,0,.75)
def plant_p(x,y,s=1,p=None):
    m=p or mat('potc','#c9bfae',.75,bump=.5,bscale=120)
    pot(x,y,.19,.36,m)
    with at(x,y,.31,25,s_=s): 
        import lib
        if KAW:
            import cozy; k0=set(bpy.data.objects.keys()); cozy.ficus(1.85)
            for o in [o for o in bpy.data.objects if o.name not in k0]: o.name='pianta'
            return
        if 'pachira_aquatica_01' not in lib._lib: asset_load('pachira_aquatica_01')
        for ob,wm in lib._lib['pachira_aquatica_01']:
            if ob.name.endswith('_d'): n=bpy.data.objects.new('pach',ob.data); n.matrix_world=STACK[-1]@Matrix.Translation((-4.0,0,0))@wm; bpy.context.scene.collection.objects.link(n)
def shoji_door(w,h,y=-.045,t=.032):
    o=g('oak'); p=mat('waship','#f4ecdd',.9); f=.05; box(f*.6,y+.012,.02,w-f*.6,y+.018,h-.02,sheer('washi_t','#f7f0e2',.93),bev=0)
    boxes([(0,y,.01,f,y+t,h),(w-f,y,.01,w,y+t,h),(0,y,h-f,w,y+t,h),(0,y,.01,w,y+t,.13)]+[(0,y+.004,z-.007,w,y+t-.004,z+.007) for z in [.13+(h-.18)*k/6 for k in range(1,6)]]+[(f+(w-2*f)*k/3-.007,y+.005,.02,f+(w-2*f)*k/3+.007,y+t-.005,h-.02) for k in (1,2)],o,bev=.0015,name='shoji')
def cucina():
    o,bk=g('oak'),g('blackm'); fr=tmat('front','black_oak_veneer',1.0,tint='#7d8578',val=1.15,rs=1); top=tmat('top','plastered_wall_04',2.0,gray=True,val=1.32,tint='#e6ddcd',nor=.25,rs=.55)
    with at(11.32,4.15,0,0):  # parete nord
        W_=1.86; box(0,-.55,.10,W_,0,.86,o,bev=0); box(.02,-.52,0,W_,0,.10,bk)
        for i,(a,b) in enumerate(((0,.62),(.62,1.24),(1.24,1.86))): 
            if i==1: boxes([(a+.002,-.572,.105,b-.002,-.552,.36),(a+.002,-.572,.365,b-.002,-.552,.62),(a+.002,-.572,.625,b-.002,-.552,.825)],fr,axis=0)
            else: box(a+.002,-.572,.105,b-.002,-.552,.825,fr,axis=2)
        box(-.012,-.60,.86,W_,0,.90,top,bev=.004)
        wallp(0,W_,.90,1.52,g('tile'))
        # lavello
        box(.10,-.50,.901,.56,-.12,.9025,g('steel'),bev=0); boxes([(.10,-.50,.72,.112,-.12,.903),(.548,-.50,.72,.56,-.12,.903),(.10,-.50,.72,.56,-.488,.903),(.10,-.132,.72,.56,-.12,.903)],g('steel'),bev=.002); box(.112,-.488,.9026,.548,-.132,.9029,mat('sinkin','#56524c',.35,.8),bev=0)
        tap(.33,-.075,.90,.32,.20,bk)
        # piano induzione
        box(.70,-.53,.9005,1.18,-.07,.906,mat('ind','#0d0d0e',.08,coat=1),bev=.002); [lathe([(r-.002,.9062),(r,.9064)],g_c('#6b6b6b'),x,y) for x,y,r in ((.83,-.18,.075),(1.05,-.18,.09),(.83,-.41,.09),(1.05,-.41,.07))]
        asset('ceramic_pot',1.02,-.20,.906,10,.42); onigiri(1.27,-.36,.90,-14,0,.095); asset('vintage_electric_kettle',0,0,-9,0,.001)
        asset('wooden_cutting_board',1.36,-.045,.90,0,.85,rx=80); asset('wooden_bowl_01',1.56,-.30,.90,0,.85); [asset('lemon',1.53+dx,-.30+dy,.925+dz,a,.85,rx=80) for dx,dy,dz,a in ((0,0,-.0065,0),(.058,.025,.020,60),(.03,-.06,-.003,120))]
        cyl(.655,-.10,.90,1.03,.045,mat('cer1','#cdbfa6',.6)); asset('wooden_spoon',.655,-.10,.905,20,.95,rx=78)
        for i in range(3): cyl(1.68+i*.0,-.12+i*.0,.90,.90,.04,bk) if False else None
        # mensole
        for z in (1.510,1.850): box(0,-.24,z,W_,0,z+.038,o,bev=.004,seg=3)
        led_strip(.04,-.20,1.503,W_-.04,-.192,1.509,7)
        for i in range(6): tazzag(.10+i*.118,-.12,1.548,['#efe6d6','#a9b59d','#d7a598','#dcb878','#8fa6ae','#efe6d6'][i],(i*5)%7-3,('w','dorme','sorriso')[i%3])
        for i in range(5): 
            x=.86+i*.12; cyl(x,-.12,1.548,1.548+.135,.042,glass('jar','#eef0ea'),seg=28); cyl(x,-.12,1.551,1.548+.05+.05*((i*7)%3)/2,.038,g_c(['#8a5a34','#d9c08f','#3e2a1c','#a8694a','#e4d9bd'][i]),bev=0,seg=28); cyl(x,-.12,1.683,1.70,.044,o)
        asset('wooden_bowl_02',1.58,-.12,1.548,0,1.0); 
        for k in range(5): lathe([(0,.004+k*.012),(.05,.004+k*.012),(.10,.02+k*.012),(.105,.022+k*.012),(.05,.008+k*.012),(0,.008+k*.012)],g_c('#d8cbb5'),.18,-.12) if False else None
        with at(.20,-.12,1.888): [lathe([(0,k*.0056),(.05,k*.0056),(.095,.012+k*.0056),(.097,.015+k*.0056),(.05,.005+k*.0056),(0,.005+k*.0056)],g_c('#d8cbb5')) for k in range(6)]
        with at(.45,-.12,1.888): [lathe([(0,k*.0085),(.03,k*.0085),(.062,.05+k*.0085),(.064,.05+k*.0085),(.03,.006+k*.0085),(0,.006+k*.0085)],g_c('#8d987f')) for k in range(4)]
        asset('wine_bottles_01',.95,-.12,1.888,0,.92,pick=['01','02','_a','_b']) ; asset('potted_plant_04',1.345,-.12,1.888,0,.78); asset('rubber_duck_toy',1.52,-.12,1.888,0,.0001); boba(1.54,-.12,1.888,.80,5); asset('ceramic_vase_03',1.72,-.12,1.888,0,.65)
    # colonne parete est
    with at(13.78,4.14,0,-90):
        o=srgbmat('#fff0dc') if KAW else o
        W_=1.62; box(0,-.60,.08,W_,0,2.62,o,bev=0); box(.0,-.56,0,W_,0,.08,bk)
        for i,(a,b) in enumerate(((0,.42),(.42,1.02),(1.02,1.62))):
            if i==1: boxes([(a+.002,-.622,.085,b-.002,-.602,.62),(a+.002,-.622,1.82,b-.002,-.602,2.615)],o,axis=2); oven(a,b)
            else: boxes([(a+.002,-.622,.085,b-.002,-.602,1.60),(a+.002,-.622,1.605,b-.002,-.602,2.615)],o,axis=2)
            if i!=1: x=b-.05 if i==0 else a+.05; box(x-.006,-.64,.95,x+.006,-.622,1.35,bk,bev=.003)
    # pranzo
    with sframe():
        with at(.0,3.10,0,-90):
            box(.0,-.46,.12,2.55,-.0,.42,o,bev=.004); box(.03,-.42,0,2.52,0,.12,bk); boxes([(i*.6375+.004,-.473,.13,(i+1)*.6375-.004,-.46,.405) for i in range(4)],o,axis=0)
            soft(.01,-.45,.42,2.54,-.02,.49,g('sagef'),r=.03,puff=.006); 
            for x,c,s in ((.32,'linen',.46),(.80,'rust',.40),(2.2,'linen',.46)): cush(x,-.10,.688,0,74,g(c),s,s,.14)
            pic(.62,0,1.72,0,.80,.54,'a_ramen',o,pas=.025); pic(1.36,0,1.72,0,.42,.70,'a_bonsai',g('black'),pas=.02); pic(1.98,0,1.72,0,.56,.74,'a_knight',o,pas=.04)
        T=(-1.02,1.78)
        rtable(T[0],T[1],1.18,.74,o,4,.034)
        chair(T[0]-.728,T[1]+.408,60); chair(T[0]-.64,T[1]-.50,127); chair(T[0]+.05,T[1]-.86,-182)
        z=.74
        asset('ceramic_vase_02',T[0]+.03,T[1]+.05,z,0,.70); branch(T[0]+.03,T[1]+.05,z+.19,.66)
        asset('tea_set_01',T[0]-.27,T[1]+.14,z,-70,.9,pick=['teapot_01','teapot_01_lid']); tazzag(T[0]-.33,T[1]-.12,z,'#a9b59d',-50); tazzag(T[0]+.30,T[1]-.14,z,'#d7a598',30); ciotola_mochi(T[0]-.12,T[1]-.34,z,-14)
        for i in range(5): d20(T[0]+.05+.05*math.cos(i*1.3),T[1]-.33+.05*math.sin(i*1.3),z,.011+.002*(i%3),g_c(['#b4532f','#3c5a72','#d9b26a','#33483f','#7d3b2a'][i]),i*40)
        d20lamp(T[0],T[1],1.92,.30,60,True,.010,15)
        with at(-.36+.10,.0,0,180): curtains(0,1.32,1.02,3.1,-.10,open_=.12)
        with at(-.36,0,0,180): radiator(1.1,.5)
    # parete ovest: stazione caffè
    with at(10.87,.15,0,90):
        with at(0,0,0,0): box(.05,-.34,.12,1.45,0,.86,fr,bev=.003); box(.03,-.36,.86,1.47,0,.89,o,bev=.004); box(.08,-.30,0,1.42,0,.12,bk); boxes([(.05+i*.4667+.003,-.352,.13,.05+(i+1)*.4667-.003,-.34,.85) for i in range(3)],fr,axis=2)
        coffee(.42,-.17,.89); asset('tea_set_01',.80,-.18,.89,0,.0001); [tazzag(.74+i*.125,-.13,.89,c,(i-1)*6,u_) for i,(c,u_) in enumerate((('#efe6d6','w'),('#d7a598','dorme'),('#a9b59d','sorriso')))]; asset('potted_plant_02',1.22,-.17,.89,0,.52)
        box(.05,-.20,1.438,1.45,0,1.475,o,bev=.004,seg=3); books(.08,.62,1.475,-.17,61); games(.92,-.115,1.475,[4,9,2],.25,.2); asset('Ukulele_01',0,0,-9,0,.001); asset('ceramic_vase_01',1.28,-.10,1.475,0,.75); pic(.75,0,2.16,0,.70,.52,'k_sushi',o,pas=.0)
        led_strip(.08,-.17,1.431,1.42,-.162,1.437,3.5)
    for x,y in ((11.7,3.05),(12.7,3.05),(11.5,1.2)): spot(x,y,26)
def branch(x,y,z,s=1,seed=2):
    rr=random.Random(seed); m=mat('twig','#4a3626',.8); lf=mat('bud','#d8b8a4',.7)
    for k in range(4):
        a=rr.uniform(0,6.28); t=rr.uniform(.12,.32); P=[(x,y,z-.12)]
        for i in range(1,7): f=i/6; P.append((x+math.cos(a)*t*f**1.3+rr.uniform(-.012,.012),y+math.sin(a)*t*f**1.3+rr.uniform(-.012,.012),z-.12+f*(.50+.1*k)*s))
        tube(P,.0028,m,seg=6,smooth_curve=True)
        for i in range(14): p=rr.choice(P[2:]); q=(p[0]+rr.uniform(-.03,.03),p[1]+rr.uniform(-.03,.03),p[2]+rr.uniform(-.04,.04)); r=rr.uniform(.005,.010); lathe([(0,-r),(r*.8,-r*.3),(r*.9,r*.3),(0,r)],lf,q[0],q[1],seg=8).matrix_world@=Matrix.Translation((0,0,q[2]))
def cup(x,y,z,c): 
    with at(x,y,z): lathe([(0,0),(.022,0),(.034,.018),(.037,.055),(.0345,.055),(.031,.02),(0,.012)],mat('cu'+c,c,.35),seg=32,name='cup')
def wallp(x0,x1,z0,z1,m,y=-.004): 
    box(x0,y,z0,x1,0,z1,m,bev=0,name='tilep',axis=0)
def oven(a,b):
    bk=g('blackm'); gl=mat('ovg','#0b0b0c',.06,coat=1); boxes([(a+.002,-.625,.625,b-.002,-.602,1.21),(a+.002,-.625,1.215,b-.002,-.602,1.815)],gl,bev=.003)
    for z in (1.13,1.735): tube([(a+.06,-.66,z),(b-.06,-.66,z)],.008,g('steel')); [tube([(x,-.66,z),(x,-.62,z)],.006,g('steel')) for x in (a+.08,b-.08)]
    quad([(a+.24,-.6262,1.165),(b-.24,-.6262,1.165),(b-.24,-.6262,1.185),(a+.24,-.6262,1.185)],nosample(mat('digi','#000000',.4,emit='#ffd9a0',estr=3)),lg='lamp')
def coffee(x,y,z):
    s,b=g('steel'),g('blackm')
    with at(x,y,z):
        box(-.15,-.13,0,.15,.13,.05,s,bev=.012,seg=3); box(-.15,.02,.05,.15,.13,.33,s,bev=.012,seg=3); box(-.15,-.13,.24,.15,.13,.34,s,bev=.014,seg=3); cyl(0,-.06,.19,.24,.03,s); tube([(0,-.06,.205),(0,-.20,.20)],.011,g('walnut')); box(-.12,-.125,.05,.12,.0,.054,b); cyl(.10,-.131,.29,.29,.01,b) if False else None
        cyl_y(-.08,-.128,.295,.016,.012,g('walnut')); cyl_y(.08,-.128,.295,.016,.012,g('walnut')); cup(0,-.06,.054,'#e7dccb')
def bagno():
    o,bk,br=g('oak'),g('blackm'),g('brass'); cm=g('cement'); t=g('tile')
    # rivestimenti
    box(8.98,8.196,0,10.80,8.2,3.2,t,bev=0,axis=2,name='tN'); box(8.98,7.30,0,8.984,8.2,1.25,t,bev=0,axis=2); box(8.98,7.6,1.25,8.984,8.2,3.2,t,bev=0,axis=2); box(8.98,7.30,2.45,8.984,7.6,3.2,t,bev=0,axis=2); box(10.796,7.30,0,10.80,8.2,3.2,t,bev=0,axis=2)
    box(8.98,5.72,0,8.988,7.30,1.2,cm,bev=0); box(10.792,5.72,0,10.80,7.30,1.2,cm,bev=0); box(8.98,5.72,1.2,8.998,7.30,1.212,o); box(10.782,5.72,1.2,10.80,7.30,1.212,o)
    # doccia
    quad([(8.98,7.28,.02),(10.02,7.28,.02),(10.02,7.28,2.1),(8.98,7.28,2.1)],glass('glshower','#e9f1ee')); boxes([(8.98,7.27,0,10.02,7.29,.02),(8.98,7.27,2.09,10.8,7.29,2.115),(10.008,7.27,0,10.028,7.29,2.1)],bk)
    box(9.0,7.30,.004,10.8,8.19,.009,mat('tray','#cfc6b7',.55,bump=.4,bscale=60),bev=0); box(9.05,8.08,.009,10.75,8.13,.011,g('steel'))
    tube([(10.796,7.75,1.05),(10.76,7.75,1.05),(10.76,7.75,2.18),(10.72,7.75,2.24),(10.42,7.75,2.24)],.010,br,smooth_curve=False); cyl(10.42,7.75,2.217,2.232,.125,br); box(10.74,7.60,1.02,10.79,7.90,1.06,br,bev=.012,seg=3)
    tube([(10.74,7.90,1.04),(10.70,7.95,.80),(10.73,7.98,.62),(10.745,7.96,.95),(10.75,7.95,1.45)],.006,br,smooth_curve=True); cyl(10.73,7.95,1.45,1.62,.012,br)
    # pixel art in mosaico: cuore
    HX=["0110110","1111111","1111111","0111110","0011100","0001000"]; S=.075
    with at(9.62,8.196,1.62): 
        boxes([(x*S+.003,-.014,(5-y)*S+.003,(x+1)*S-.003,0,(6-y)*S-.003,1 if (x,y) in((1,1),(1,0)) else 0) for y,r_ in enumerate(HX) for x,v in enumerate(r_) if v=='1'],[mat('tr','#b4532f',.18,coat=.5),mat('tc','#ffc4ae' if KAW else '#efe2cf',.18,coat=.5)],bev=.004,seg=3)
    box(9.06,8.08,1.040,9.46,8.196,1.07,o,bev=.004,seg=3); [cyl(9.14+i*.09,8.14,1.07,1.07+h,.027,g_c(c)) for i,(h,c) in enumerate(((.17,'#5e6a5b'),(.15,'#c9a58a'),(.19,'#2b2a28')))]
    asset('wooden_stool_02',9.30,7.62,.009,10,1.35)
    # lavabo parete est
    with at(10.80,7.12,0,-90):
        box(0,-.48,.42,1.18,0,.80,o,bev=.004); boxes([(.004+i*.587,-.494,.425,.583+i*.587,-.48,.795) for i in range(2)],o,axis=0); box(-.01,-.50,.80,1.19,0,.825,g('cement'),bev=.003)
        p=mat('basin','#d9cfbf',.5,bump=.2,bscale=60); lathe([(0,.828),(.13,.828),(.185,.87),(.205,.955),(.197,.957),(.175,.875),(.12,.845),(0,.842)],p,.60,-.255); tap(.60,-.045,.825,.30,.17,br)
        with at(.60,-.0,1.62,rx=90): cyl(0,0,.018,.03,.40,mat('mirror','#f2f2f0',.02,1),seg=96); lathe([(.36,.004),(.392,.004),(.392,.016),(.36,.016),(.36,.004)],ledm(),seg=96).lightgroup='lamp'; lathe([(.398,.004),(.420,.004),(.420,.042),(.416,.047),(.402,.047),(.398,.043),(.398,.004)],o,seg=96)
        with at(.60,0,1.62): # lo specchio diventa un gatto
            for q in (-1,1): with_ear(q,o)
        for dx,dz in ((-.42,0),(.42,0)): light('AREA',.60+dx,-.05,1.62+dz,1.3 if KAW else 4,'#ffc98f' if KAW else '#ffdcb8',.1,.7,rx=90)
        asset('rubber_duck_toy',.16,-.26,.825,25,.52); mochi(.30,-.13,.825,8,.10,'rana','#a9b98f'); cyl(.98,-.20,.825,.965,.032,g_c('#8d987f')); cyl(.98,-.20,.965,1.0,.008,bk); asset('potted_plant_04',1.08,-.30,.825,0,.7)
        soft(.30,-.40,.10,.78,-.08,.16,g('waffle'),r=.025) if False else None
        box(.0,-.46,.20,1.18,0,.222,o,bev=.003); [soft(.10+i*.34,-.42,.222+k*.062,.40+i*.34,-.06,.282+k*.062,g(['waffle','sagef','linen'][(i+k)%3]),r=.026,puff=.004) for i in range(3) for k in range(2 if i!=1 else 3) if .222+k*.062<.4]
        boxes([(0,-.46,.0,.022,0,.42),(1.158,-.46,.0,1.18,0,.42)],o,bev=.003)
    tappetofiore(10.02,6.52,.27,.40,tmat('nuvb','curly_teddy_natural',.45,gray=True,val=1.75,tint='#f3ebdf',sheen=.6,nor=1.4),7,.032)
    # sanitari parete ovest
    with at(8.988,6.05,0,90): toilet()
    with at(8.988,6.66,0,90): toilet(True)
    with at(8.988,6.36,0,90): cyl_y(0,-.05,.70,.05,.10,g('white')) if False else None
    tube([(8.986,6.34,.74),(9.06,6.34,.74),(9.06,6.44,.74)],.006,br); 
    with at(9.06,6.345,.74,rx=-90): cyl(0,0,.0,.09,.048,mat('tp','#f4f1ea',.95))
    # scaldasalviette
    with at(9.62,5.72,0,180): 
        pass
    with at(8.99,5.75,0,90): pass
    boxes([(9.12,5.722,.9,9.14,5.76,1.95),(9.56,5.722,.9,9.58,5.76,1.95)],bk); [tube([(9.13,5.765,z),(9.57,5.765,z)],.008,bk) for z in (.95,1.07,1.19,1.45,1.57,1.83)]; 
    with at(9.57,5.72,0,180): towel(.06,.40,1.57,-.05,.62,g('waffle')); towel(.10,.38,1.07,-.05,.5,g('sagef')) if False else None
    with at(8.98,7.60+.02,0,-90): pass
    for x,y in ((9.9,6.2),(9.9,7.0),(9.6,7.75)): spot(x,y,60)
def with_ear(q,o):
    A_=[(q*.409*math.cos(math.radians(a)),.409*math.sin(math.radians(a)),0) for a in range(31,73,3)]; prism(fillet([(q*.342,.505,.045)]+(A_ if q>0 else A_),6),-.043,-.004,o,r=.007,name='orecchio')
def towel(x0,x1,z,y,l,m):
    bm=bmesh.new(); 
    for s,ln in ((-1,l),(1,l*.86)): box(x0,y+s*.015-.0075,z-ln,x1,y+s*.015+.0075,z+.004,m,bev=.0065,seg=4)
    bm.free(); box(x0,y-.0225,z-.004,x1,y+.0225,z+.018,m,bev=.010,seg=4)
def wc():
    o,bk,br=g('oak'),g('blackm'),g('brass'); t=g('tile'); cl=g('clay')
    box(11.02,7.644,0,12.07,7.65,1.35,t,bev=0,axis=2); 
    box(12.17,7.642,0,13.25,7.65,3.2,cl,bev=0); box(13.242,6.5,0,13.25,7.65,3.2,cl,bev=0); box(12.17,6.5,0,13.25,6.508,3.2,cl,bev=0); boxes([(12.17,7.45,0,12.178,7.65,3.2),(12.17,6.5,0,12.178,6.63,3.2),(12.17,6.5,2.2,12.178,7.65,3.2)],cl,bev=0)
    with at(11.30,7.644,0,0):
        box(0,-.36,.72,.76,0,.76,o,bev=.004); p=mat('basin','#d9cfbf',.5,bump=.2,bscale=60); lathe([(0,.762),(.11,.762),(.155,.80),(.17,.87),(.162,.872),(.146,.805),(.10,.778),(0,.775)],p,.38,-.19); tap(.38,-.035,.76,.24,.13,bk)
        with at(.38,0,1.60,rx=90): loft([(0,0,.225,.355,.012,2),(0,0,.225,.355,.024,2)],mat('mirror','#f2f2f0',.02,1)); anello(0,0,.233,.363,.018,.016,o,n=2,seg=96,ts=14)
        cyl(.68,-.10,.76,.89,.028,g_c('#8d987f')); soft(.03,-.30,.40,.40,-.04,.46,g('waffle'),r=.02) if False else None
        asset('potted_plant_04',.09,-.16,.76,0,.62)
    with at(13.242,7.00,0,-90): toilet(); pic(0,0,1.72,0,.44,.44,'a_cat',o,pas=.02)
    asset('wicker_basket_01',12.95,6.66,0,0,.8)
    spot(11.55,7.05,40); spot(12.62,7.0,36); led_strip(11.35,7.636,2.0,12.0,7.642,2.006,2) if False else None
def attesa():
    o,w,bk=g('oak'),g('walnut'),g('blackm')
    # boiserie a doghe parete sud
    with at(13.70,4.27,0,180): slats(1.86,0,3.2,o); led_strip(.05,-.05,3.165,1.82,-.04,3.175,11)
    rug(11.80,4.42,13.78,5.75,tmat('rga','curly_teddy_natural',.5,gray=True,val=1.25,tint='#ddd0ba',sheen=.5,nor=1.4),th=.028)
    asset('modern_arm_chair_01',12.215,4.88,.028,196,.95); asset('modern_arm_chair_01',13.365,4.90,.028,164,.95)
    rtable(12.79,4.64,.36,.516,w,3,.024); bookstack(12.76,4.62,.516,2,9,20); cup(12.88,4.72,.516,'#e7dccb')
    with at(13.70,4.27,0,180): pic(.93,-.039,1.72,0,1.25,.88,'a_mtn',o)
    fungosgab(13.56,6.62,'#cf8276',38,.29); fungosgab(13.56,7.03,'#97a58c',30,.29,'sorriso')
    # scaffale giochi da tavolo contro blocco bagno
    with at(12.70,6.40,0,0):
        asset('wooden_display_shelves_01',0,-.19,0,0,1.0)
        cw=.335; xs=(-.345,0,.345); zz=(.4127,.789,1.164)
        games(xs[0],-.17,zz[0],[1,5,9]); books(xs[1]-.15,xs[1]+.14,zz[0],-.30,71); asset('potted_plant_04',xs[2],-.18,zz[0],0,1.0)
        mochi(xs[0]-.06,-.18,zz[1],6,.17,'orso','#b9977a'); mochi(xs[0]+.10,-.20,zz[1],-8,.11,'pulcino','#ecd08d'); games(xs[1],-.17,zz[1],[6,2,11]); books(xs[2]-.15,xs[2]+.13,zz[1],-.30,72)
        books(xs[0]-.15,xs[0]+.12,zz[2],-.30,73); gattolamp(xs[1],-.18,zz[2],0,1.3,3); games(xs[2],-.17,zz[2],[4,8,10])
        rocket(-.36,-.18,1.56,.0001); asset('ceramic_vase_04',.32,-.18,1.542,0,.95); asset('carved_wooden_elephant',-.3,-.18,1.542,20,1.6); d20(.02,-.18,1.542,.06,g_c('#33483f'),18)
    # angolo ingresso
    with at(13.35,7.65,0,0): 
        slats(1.10,0,2.1,w); box(.02,-.36,.40,1.08,0,.44,o,bev=.004); boxes([(.02,-.36,0,.05,0,.40),(1.05,-.36,0,1.08,0,.40)],o,bev=.003); soft(.03,-.35,.44,1.07,-.03,.50,g('sagef'),r=.025,puff=.006)
        for i in range(5): tube([(.13+i*.21,-.03,1.62),(.13+i*.21,-.11,1.64)],.012,o)
        zaino(.34,-.058,1.638,'#d9a497',0,1.05)
        with at(0,-.03,1.655): abitino(.76,-.035,'abito','#e0b45a',1.55)
        asset('wicker_basket_01',.55,-.18,0,0,.95)
    # tisaneria
    with at(11.02,5.52,0,90) if False else at(11.02,5.62,0,90):
        box(.0,-.30,.12,.74,0,.80,o,bev=.003); box(-.012,-.314,.790,.752,0,.82,g('cement'),bev=.005,seg=3); box(.03,-.27,0,.71,0,.12,bk); boxes([(.003,-.314,.13,.368,-.30,.79),(.372,-.314,.13,.737,-.30,.79)],o,axis=2)
        asset('vintage_electric_kettle',.20,-.155,.82,70,.72); [cup(.42+i*.09,-.10,.82,c) for i,c in enumerate(('#8d987f','#c9a58a','#e7dccb'))]; asset('tea_set_01',.55,-.21,.82,0,.85,pick=['sugar_cup_01'])
        pic(.37,0,1.62,0,.52,.68,'a_lorenz',g('black'),pas=.045)
    plant_c(14.16,5.32,.0001) if False else None
    plant_p(11.42,4.62,.0001) if False else None
    akari(12.75,5.15,2.35,.36,.7,85); akari(13.35,5.75,2.68,.22,1.0,40)
    for x,y in ((11.6,5.9),(12.75,6.0),(13.9,6.3),(13.9,7.1),(11.7,4.8)): spot(x,y,30)
def plant_c(x,y,s): asset('potted_plant_01',x,y,0,0,s)
def sedute():
    """studio di psicologia dell'eta' evolutiva: gioco verso la finestra, colloqui alla scrivania verso l'ingresso"""
    o,w,bk=g('oak'),g('walnut'),g('blackm')
    with sframe():
        # ---- ZONA GIOCO (y < 3.4)
        rug(.24,1.24,1.96,2.96,tmat('rgse2','curly_teddy_natural',.5,gray=True,val=1.3,tint='#e6d8bf',sheen=.5,nor=1.4),rnd=True,th=.032)
        teepee(.66,.68,.50,1.50)
        train(1.24,1.80,.0325)
        bear(.50,1.42,.028,-38,1.0)
        nuvola(1.60,.58,-.003,168,.92)
        # vassoio della sabbia su base bassa
        with at(2.22,.98,0,-90):
            boxes([(-.40,-.27,.40,.40,.27,.424),(-.38,-.25,.10,.38,.25,.118)],o,bev=.003); [cyl(x,y,0,.40,.017,o,r2=.022) for x in (-.36,.36) for y in (-.23,.23)]
            with at(0,0,.424,-18,s_=1.72): zen(0,0,0)
            asset('carved_wooden_elephant',.17,.06,.455,30,1.05); house(-.14,-.08,.452,.055,'#b4532f'); house(-.04,-.13,.452,.042,'#d9b26a')
            asset('wicker_basket_02',0,0,.119,0,.72)
        # lavagna ad altezza bimbo
        with at(2.5,1.52,0,-90):
            W=1.06; quad([(-.0,-.012,.50),(W,-.012,.50),(W,-.012,1.265),(0,-.012,1.265)],imat('i_chalk',A('a_chalk'),.9),name='art')
            boxes([(-.028,-.036,.470,0,0,1.293),(W,-.036,.470,W+.028,0,1.293),(-.0275,-.0355,1.265,W+.0275,0,1.2925),(-.030,-.078,.470,W+.030,0,.50)],o,bev=.004,seg=3)
            for i,c in enumerate(('#e9e4d6','#d9b26a','#b4532f','#86a3ab')): 
                with at(.10+i*.085,-.056,.507,0,ry=90): cyl(0,0,0,.055,.007,g_c(c),seg=14,bev=.001)
        # tavolino da disegno con sgabelli
        rtable(2.02,2.92,.66,.47,o,3,.024)
        asset('office_notepads',1.98,2.84,.4705,-62,1,pick=['a4_stack']); asset('stationery_supplies',2.18,3.06,.4705,0,1,pick=['pencilcup'])
        rr=random.Random(8)
        for i,c in enumerate(('#b4532f','#d9b26a','#5e7f8c','#8d987f','#3c5a72')):
            with at(1.86+rr.uniform(-.05,.08),3.04+rr.uniform(-.05,.05),.4765,rr.uniform(0,180),ry=90): cyl(0,0,-.045,.045,.0045,g_c(c),seg=8,bev=0)
        fungosgab(1.60,2.96,'#97a58c',116,.29); fungosgab(2.12,2.34,'#cf8276',172,.29,'sorriso')
        # i mochi delle emozioni: felice, triste, arrabbiato, sorpreso
        for px,py,c,u_,k_ in ((.56,2.50,'#ecd08d','sorriso','orso'),(.76,2.64,'#9db4bd','triste','gatto'),(.97,2.71,'#d98a78','rabbia','orso'),(1.18,2.70,'#b7c2a4','o','gatto')): mochi(px,py,.032,180-(px-.9)*30,.165,k_,c,u_)
        # libri frontali, parete ovest
        for z,ims in ((.34,('a_whale','a_star','a_dino')),(.74,('a_moon','a_cat','a_bonsai'))):
            with at(.1,1.72,z,90): libretti_fronte(ims)
        pic(.1,2.21,1.55,90,.64,.60,'a_dino',o,pas=.03)
        pic(2.5,2.90,1.62,-90,.86,.62,'a_emo',o,pas=.0)
        # mobile basso fra gioco e colloqui: aperto verso i bambini
        with at(1.16,3.76,0,0):
            C=shelf(1.33,.80,.33,3,2,o,plinth=.05)
            for i,c in enumerate(('#8d987f','#d9b26a','#b4532f')):
                x0,x1,z0,z1=C[0][i]; box(x0+.012,-.315,z0+.002,x1-.012,-.03,z1-.05,tmat('bin'+c,'rough_linen',.35,gray=True,val=1.6,tint=c),bev=.02,seg=3,smooth=False); box((x0+x1)/2-.045,-.3185,z1-.115,(x0+x1)/2+.045,-.313,z1-.095,bk)
            x0,x1,z0,z1=C[1][0]; games((x0+x1)/2,-.17,z0,[1,8,4,11]); x0,x1,z0,z1=C[1][1]; robot(x0+.12,-.17,z0,10,1.05); asset('concrete_cat_statue',x1-.13,-.17,z0,-10,.8)
            x0,x1,z0,z1=C[1][2]
            for ww,c in ((.15,'#3c5a72'),(.12,'#8d987f'),(.09,'#d9b26a'),(.06,'#b4532f')): tube([((x0+x1)/2+ww*math.cos(a),-.17,z0+.0005+ww*math.sin(a)) for a in [math.pi*t/20 for t in range(21)]],.0165,g_c(c),seg=16)
            dollhouse(.98,-.165,.80); gattolamp(.42,-.17,.80,4,1.25,3); mochi(.60,-.17,.80,-8,.15,'coniglio','#f3e6d8'); asset('potted_plant_04',.20,-.17,.80,0,1.0)
        # ---- ZONA COLLOQUI (y > 3.8)
        rug(1.02,4.02,2.44,5.98,tmat('rgse','hessian_230',.4,gray=True,val=1.75,tint='#dccdb2',nor=1.5),border=g('sagef'),fringe=False,th=.022)
        with at(2.46,5.42,0,180):      # scrivania: chi lavora ha la parete alle spalle e vede tutta la stanza
            box(0,0,.703,1.34,.66,.745,o,bev=.008,seg=3); [cyl(x,y,0,.715,.018,o,r2=.026) for x in (.07,1.27) for y in (.07,.59)]; box(.10,.555,.36,1.24,.575,.714,o,bev=.002,axis=0)
            box(.06,.03,.60,.50,.52,.713,o,bev=.003)
            with at(.30,.27,.745,14): laptop()
            asset('office_notepads',.82,.20,.7455,3,1,pick=['a4_stack']); asset('stationery_supplies',.86,.22,.757,60,1,pick=['pen_fancy']); asset('stationery_supplies',1.22,.12,.7455,0,1,pick=['pencilcup'])
            asset('desk_lamp_arm_01',.17,.50,.745,-40,.50); tissue(.98,.50,.745); d20(.66,.55,.745,.034,g_c('#33483f'),20); cup(.62,.13,.745,'#8d987f')
        chair(1.80,5.74,0,seat=g('sagef')); chair(1.44,4.42,176,seat=g('linen')); chair(2.10,4.44,-172,seat=g('linen'))
        with at(1.20,6.09,0,0):
            slats(1.30,0,3.2,o)
            box(.06,-.25,1.588,1.24,-.030,1.625,o,bev=.004,seg=3); books(.10,.62,1.625,-.23,81); asset('potted_plant_04',.76,-.14,1.625,0,.95); asset('marble_bust_01',1.04,-.14,1.625,0,.52)
            led_strip(.09,-.23,1.581,1.21,-.222,1.587,4)
        pic(2.5,4.86,1.86,-90,.72,.94,'a_mtn2',o)
        # libreria nel rientro
        with at(.06,3.46,0,180):
            C=shelf(.88,2.35,.30,1,6,o); 
            for j,sd in ((1,92),(3,93),(4,94)): x0,x1,z0,z1=C[j][0]; books(x0+.01,x1-(.02 if j==3 else .30),z0,-.26,sd)
            x0,x1,z0,z1=C[0][0]; games(x0+.21,-.15,z0,[3,7,9]); games(x1-.21,-.15,z0,[6,10])
            x0,x1,z0,z1=C[2][0]; asset('ceramic_vase_01',x0+.18,-.15,z0,0,.8); hourglass(x0+.45,-.15,z0); d20(x1-.14,-.16,z0,.05,g_c('#3c5a72'),10)
            x0,x1,z0,z1=C[1][0]; asset('carved_wooden_elephant',x1-.15,-.16,z0,-20,1.6); x0,x1,z0,z1=C[4][0]; asset('concrete_cat_statue',x1-.15,-.15,z0,170,.95); x0,x1,z0,z1=C[5][0]; asset('wicker_basket_01',(x0+x1)/2,-.15,z0,0,1.0)
        asset('wall_clock',2.4790,3.98,1.98,-90,.9)
        asset('potted_plant_02',.30,5.82,0,60,.0001) if False else None
        with at(2.39+.10,0,0,180): curtains(.17 if KAW else -.0,1.42,.02,3.1,-.13,side=.0)
        with at(2.39,0,0,180): radiator(1.2,.5)
        akari(1.24,2.02,2.42,.34,.66,58); akari(1.80,4.90,2.42,.27,.8,46)
        for x,y in ((1.8,5.5),(-.5,4.6),(-.6,5.6)): spot(x,y,26)
def cloth(P,m,n=18,bulge=.03,fold=.0,name='telo'):
    """triangolo/quadrilatero di stoffa con pancia e pieghe: P = a,b (base), c (alto) o c,d"""
    a,b,c=[Vector(p) for p in P[:3]]; d=Vector(P[3]) if len(P)>3 else c; nn=(b-a).cross(c-a).normalized(); bm=bmesh.new(); G=[]
    for j in range(n+1):
        v=j/n
        for i in range(n+1):
            u=i/n; p=(a*(1-u)+b*u)*(1-v)+(d*(1-u)+c*u)*v; G.append(bm.verts.new(p+nn*(bulge*math.sin(math.pi*u)*math.sin(math.pi*min(1,v*1.15+.05))+fold*math.sin(u*17)*(1-v))))
    for j in range(n):
        for i in range(n): k=j*(n+1)+i; bm.faces.new((G[k],G[k+1],G[k+n+2],G[k+n+1]))
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); return _fin(bm,name,m,True)
def teepee(x,y,h,H):
    """tenda per leggere: quattro pali, telo di lino, apertura verso la stanza (+y)"""
    m=tmat('tela','rough_linen',.5,gray=True,val=1.75,tint='#efe5d2',sheen=.3,spec=.1); o=g('oak'); ap=.045; T=H*1.14
    with at(x,y):
        q=[(-h,-h),(h,-h),(h,h),(-h,h)]
        for a,b in q: s=1-T/H; tube([(a,b,0),(a*s,b*s,T)],.0125,o,seg=12)
        t=.93; top=[(a*(1-t),b*(1-t),H*t) for a,b in q]; bt=[(a,b,.012) for a,b in q]
        for i,j in ((0,1),(1,2),(3,0)): cloth((bt[i],bt[j],top[j],top[i]),m,bulge=-.035,fold=.006)
        # davanti: due lembi raccolti ai lati
        cloth((bt[2],(h*.62,h*1.0,.012),top[2]),m,n=16,bulge=.03,fold=.012); cloth(((-h*.62,h*1.0,.012),bt[3],top[3]),m,n=16,bulge=.03,fold=.012)
        k=.60; cloth(((h*(1-k),h*(1-k)+.002,H*k),(-h*(1-k),h*(1-k)+.002,H*k),top[3],top[2]),m,n=12,bulge=.012)
        soft(-h+.06,-h+.06,.005,h-.06,h-.08,.075,g('sagef'),r=.03,puff=.012); cush(-.20,-.26,.24,12,58,g('rust'),.36,.36,.13); cush(.17,-.28,.23,-14,58,g('linenw'),.34,.34,.13); cush(.02,-.10,.13,30,16,tmat('cy','rough_linen',.4,gray=True,val=1.5,tint='#d9b26a'),.30,.30,.11)
        for i in range(9):   # lucine sul bordo dell'apertura
            u=i/8; s=-1+2*u; zz=H*(.60-.02*math.cos(s*6)); 
            with at(s*h*.40,h*.40+.022,zz-.012): lathe([(0,-.012),(.012,0),(0,.012)],ledm(),seg=10).lightgroup='lamp'
        warm(5,0,-.05,.85,.12)
def house(x,y,z,s,c):
    with at(x,y,z,20): box(-s*.5,-s*.4,0,s*.5,s*.4,s*.8,g('oak'),bev=.001); poly3([(-s*.6,-s*.45,s*.8),(s*.6,-s*.45,s*.8),(0,-s*.45,s*1.35)],s*.9,g_c(c))
def poly3(T,d,m):
    """prisma triangolare lungo y"""
    bm=bmesh.new(); a=[bm.verts.new(p) for p in T]; b=[bm.verts.new((p[0],p[1]+d,p[2])) for p in T]; bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(3): j=(i+1)%3; bm.faces.new((a[j],a[i],b[i],b[j]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return _fin(bm,'tetto',m)
def dollhouse(x,y,z):
    o=g('oak'); W,D,H,t=.46,.24,.36,.010; wh=mat('dhw','#f1e9da',.7)
    with at(x,y,z):
        boxes([(-W/2,-D/2,0,W/2,D/2,t),(-W/2,-D/2,t,-W/2+t,D/2,H),(W/2-t,-D/2,t,W/2,D/2,H),(-W/2,-D/2,H/2,W/2,D/2,H/2+t),(-W/2-.01,-D/2,H,W/2+.01,D/2,H+t),(.03,-D/2,t,.03+t,D/2,H/2),(-.05,-D/2,H/2+t,-.05+t,D/2,H)],o,bev=.001)
        for (a,b,c,e),q in zip(((-W/2,.03,t,H/2),(.03,W/2,t,H/2),(-W/2,-.05,H/2+t,H),(-.05,W/2,H/2+t,H)),('#8d987f','#e4c9a0','#86a3ab','#d9a58a')): box(a+t,D/2-.006,c,b,D/2,e,g_c(q),bev=0)
        for s in (-1,1):
            with at(s*(W/2+.022),0,H+t-.006,0,ry=0): L=math.hypot(W/2+.022,.17); an=math.degrees(math.atan2(.17,W/2+.022))
            with at(s*(W/2+.022),0,H+t-.004,0 if s<0 else 180,ry=-an): box(0,-D/2-.012,0,L,D/2+.012,.010,g_c('#b4532f'),bev=.001)
        box(-.05,.04,H+t,.05,D/2-.01,H+.09,wh,bev=.001)
        # mobili in miniatura
        box(-.20,-.02,t,-.09,.07,.055,g_c('#efe6d6'),bev=.004); box(-.20,.05,t,-.09,.08,.085,g_c('#5e7f8c'),bev=.004); cyl(-.03,-.03,t,.055,.028,o); box(.07,-.03,t,.19,.06,.05,o,bev=.003); box(.08,-.02,.05,.13,.05,.062,g_c('#d9b26a'),bev=.003)
        box(-.20,-.05,H/2+t,-.08,.09,H/2+.045,g_c('#8d987f'),bev=.006); box(-.20,.04,H/2+.045,-.08,.085,H/2+.06,g_c('#f1e9da'),bev=.004); box(.08,.03,H/2+t,.18,.09,H/2+.12,o,bev=.002)
        for px,c in ((.02,'#3c5a72'),(.055,'#b4532f')): cyl(px,-.05,H/2+t,H/2+.05,.009,g_c(c),r2=.006,seg=14); lathe([(0,H/2+.048),(.009,H/2+.058),(0,H/2+.068)],g_c('#d9b08a'),px,-.05,seg=14)
def train(x,y,z):
    o=g('oak')
    with at(x,y,z):
        lathe([(.330,0),(.330,.011),(.345,.012),(.347,.009),(.355,.009),(.357,.012),(.383,.012),(.385,.009),(.393,.009),(.395,.012),(.410,.011),(.410,0)],o,seg=96,ang=30)
        def car(a,L,c,loco=False):
            with at(.37*math.cos(a),.37*math.sin(a),.009,math.degrees(a)):
                box(-.021,-L/2,.012,.021,L/2,.022,o,bev=.002); [cyl_x(s*.021,t*L*.30,.011,.011,.008,g('blackm')) for s in (-1,1) for t in (-1,1)]
                if loco: box(-.019,-L/2+.004,.022,.019,-.006,.066,g_c(c),bev=.003); box(-.023,-L/2,.066,.023,-.002,.072,g_c('#33483f'),bev=.002); cyl_y(0,-.006,.040,.017,L/2,g_c(c)); cyl(0,L*.32,.052,.080,.007,g('blackm'),r2=.010,seg=16)
                else: box(-.020,-L/2+.006,.022,.020,L/2-.006,.050,g_c(c),bev=.004); [box(-.012+.0,q-.010,.050,.012,q+.010,.070,g_c(d_),bev=.002) for q,d_ in ((-.020,'#d9b26a'),(.020,'#efe6d6'))]
        car(2.62,.10,'#b4532f',True); car(2.27,.09,'#5e7f8c'); car(1.95,.09,'#8d987f')
        # cubi: un castello nel cerchio
        for bx,by,bz,c in ((-.10,.02,0,'#b4532f'),(-.045,.02,0,'#d9b26a'),(.01,.02,0,'#5e7f8c'),(-.073,.02,.05,'#8d987f'),(-.018,.02,.05,'#efe6d6'),(-.045,.02,.10,'#b4532f'),(.12,-.10,0,'#8d987f'),(.15,.09,0,'#d9b26a')):
            with at(bx,by,bz,(bx*900)%9-4 if bz==0 and bx<.1 else bx*400%60): box(-.025,-.025,0,.025,.025,.05,g_c(c),bev=.003)
def cyl_x(x,y,z,r,l,m):
    with at(x,y,z,0,ry=90): cyl(0,0,-l/2,l/2,r,m,seg=18,bev=.0008)
def ball(x,y,z,a,b,c,m,rx=0,ry=0,r=0,seg=28):
    with at(x,y,z,r,rx=rx,ry=ry):
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg if not GEO else 12,v_segments=(seg*2//3) if not GEO else 8,radius=1); 
        for v in bm.verts: v.co=Vector((v.co.x*a,v.co.y*b,v.co.z*c))
        return _fin(bm,'ball',m,True)
def bear(x,y,z,r,s=1):
    """orsacchiotto seduto, guarda verso -y"""
    f=tmat('bearf','curly_teddy_natural',.22,gray=True,val=1.15,tint='#c39a6c',sheen=.6,nor=1.6); l=tmat('bearl','curly_teddy_natural',.22,gray=True,val=1.4,tint='#ead9bb',sheen=.6,nor=1.2); k=mat('bearn','#2a2320',.35)
    with at(x,y,z,r+180,s_=s):
        ball(0,0,.125,.098,.088,.125,f); ball(0,-.052,.115,.062,.045,.080,l); ball(0,-.015,.300,.088,.080,.082,f); ball(0,-.082,.283,.040,.032,.031,l); ball(0,-.112,.292,.013,.008,.009,k)
        for q in (-1,1): ball(q*.066,-.002,.368,.031,.018,.031,f); ball(q*.066,-.014,.368,.019,.010,.019,l); ball(q*.032,-.088,.318,.0085,.006,.0085,k); ball(q*.105,-.045,.165,.033,.036,.078,f,rx=-38,ry=q*24); ball(q*.075,-.115,.045,.040,.090,.040,f,r=q*14); ball(q*.098,-.196,.050,.036,.018,.040,l,r=q*14)
        tube([(-.05,-.062,.222),(0,-.088,.215),(.05,-.062,.222)],.010,g_c('#b4532f'),seg=12,smooth_curve=True); ball(0,-.092,.214,.012,.012,.011,g_c('#b4532f'),seg=14)
def tissue(x,y,z):
    with at(x,y,z,25): box(-.115,-.06,0,.115,.06,.075,g('oak'),bev=.004); lathe([(.010,.075),(.03,.095),(.045,.125),(.03,.135),(.012,.10),(0,.10)],mat('tis','#fbfaf6',.95),seg=9,ang=80)
def zen(x,y,z):
    with at(x,y,z,18):
        o=g('walnut'); boxes([(-.20,-.13,0,.20,-.118,.03),(-.20,.118,0,.20,.13,.03),(-.20,-.13,0,-.188,.13,.03),(.188,-.13,0,.20,.13,.03),(-.19,-.12,0,.19,.12,.006)],o,bev=.001)
        bm=bmesh.new(); n,m_=120,80; G=[]
        for j in range(m_+1):
            for i in range(n+1):
                X=-.187+.374*i/n; Y=-.117+.234*j/m_; d1=math.hypot(X-.07,Y+.02); d2=math.hypot(X+.09,Y-.03); a=.0016*math.sin(d1*620) if d1<.062 else .0016*math.sin(d2*620) if d2<.05 else .0016*math.sin(Y*620); G.append(bm.verts.new((X,Y,.017+a)))
        for j in range(m_):
            for i in range(n): k=j*(n+1)+i; bm.faces.new((G[k],G[k+1],G[k+n+2],G[k+n+1]))
        _fin(bm,'sand',mat('sand','#e6dac2',.95,bump=.8,bscale=900),True)
        for X,Y,r in ((.07,-.02,.024),(-.09,.03,.017),(-.075,.045,.010)): loft([(X,Y,r*.8,r*.7,.012,2),(X,Y,r,r*.85,.02+r*.3,2),(X,Y,r*.6,r*.5,.02+r*.9,2)],mat('stone','#5d5a55',.7,bump=.6,bscale=150),seg=20)
        tube([(.0,.09,.022),(.12,.105,.036)],.003,g('oak'))
def hourglass(x,y,z):
    with at(x,y,z):
        o=g('walnut'); cyl(0,0,0,.012,.045,o); cyl(0,0,.168,.18,.045,o); [cyl(.036*math.cos(a),.036*math.sin(a),.012,.168,.0035,o,bev=0,seg=10) for a in (0,2.09,4.19)]
        lathe([(.004,.09),(.02,.105),(.03,.13),(.028,.168)],glass('gw','#eef3f1')); lathe([(.028,.012),(.03,.05),(.02,.075),(.004,.09)],glass('gw','#eef3f1')); lathe([(0,.04),(.026,.022),(.027,.013),(0,.013)],g_c('#b4532f')); lathe([(0,.10),(.012,.10),(.024,.122),(0,.122)],g_c('#b4532f'))
def laptop():
    s=mat('alu','#b8b6b1',.35,.9); box(-.155,-.11,0,.155,.11,.014,s,bev=.005,seg=3); boxes([(-.135+i*.0226,-.03+j*.022,.0138,-.135+i*.0226+.019,-.03+j*.022+.018,.0152) for i in range(12) for j in range(5)],g('blackm'),bev=.0005); box(-.05,-.10,.0138,.05,-.045,.0144,mat('alu2','#aaa8a3',.3,.9),bev=0)
    with at(0,.108,.012,rx=-18): box(-.155,-.004,0,.155,.004,.21,s,bev=.003); quad([(-.147,-.0046,.008),(.147,-.0046,.008),(.147,-.0046,.202),(-.147,-.0046,.202)],nosample(imat('s_lap',A('s_lap'),.2,emit=1.6)),lg='lamp')
def lampada(x,y):
    bk=g('black')
    with at(x,y):
        for i in range(3): a=2.09*i+.4; tube([(.17*math.cos(a),.17*math.sin(a),0),(.03*math.cos(a),.03*math.sin(a),1.18)],.009,g('oak'))
        lathe([(0,1.17),(.05,1.17),(.05,1.19),(0,1.19)],bk)
    akari(x,y,1.38,.20,1.05,24,cord=False)
ALL=dict(studio=studio,neonata=neonata,neo3=neo3,neo6=neo6,corridoio=corridoio,camera=camera,salotto=salotto,cucina=cucina,bagno=bagno,wc=wc,attesa=attesa,sedute=sedute)

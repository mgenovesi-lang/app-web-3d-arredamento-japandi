from furn import *
from furn import _fin,_fin2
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
        x0,x1,z0,z1=cell(2,0); asset('vintage_spacecraft_instrument',(x0+x1)/2,-.16,z0,6,1); bk_(2,1,5); x0,x1,z0,z1=cell(2,2); ship((x0+x1)/2,-.16,z0+.045,62,1.75); tube([((x0+x1)/2,-.16,z0),((x0+x1)/2,-.16,z0+.06)],.004,bk); bk_(2,3,6,.35,1); x0,_,z0,_=cell(2,3); d20(x0+.1,-.18,z0,.06,g_c('#b4532f'),20)
        bk_(3,0,7,0,.6); x0,x1,z0,z1=cell(3,0); asset('potted_plant_04',x1-.11,-.16,z0,30,.85); x0,x1,z0,z1=cell(3,1); asset('Camera_01',x0+.17,-.17,z0,-14,1.1); asset('binoculars',x1-.17,-.16,z0,20,.95); bk_(3,2,8); x0,x1,z0,z1=cell(3,3); robot(x0+.14,-.17,z0,-12,1.05); bookstack(x1-.16,-.17,z0,4,3)
        x0,x1,z0,z1=cell(4,0); asset('ceramic_vase_02',x0+.16,-.16,z0,0,.95); asset('concrete_cat_statue',x1-.14,-.16,z0,-160,1); bk_(4,1,9); bk_(4,2,10,0,.5); x0,x1,z0,z1=cell(4,2); rocket(x1-.14,-.17,z0,.72); bk_(4,3,11)
        x0,x1,z0,z1=cell(5,0); asset('wicker_basket_01',(x0+x1)/2,-.16,z0,0,.85); bk_(5,1,12,0,.5); x0,x1,z0,z1=cell(5,3); asset('wicker_basket_01',(x0+x1)/2,-.16,z0,0,.85); x0,x1,z0,z1=cell(5,2); games((x0+x1)/2,-.16,z0,[3,8,2])
        for j in (2,3,4): 
            for i in range(4): x0,x1,z0,z1=cell(j,i); led_strip(x0+.03,-.285,z1-.004,x1-.03,-.277,z1,1.1)
    # postazione su parete ovest con doghe
    with at(0,2.78,0,-90): pass
    with at(0,.02,0,90):
        slats(2.76,0,3.2,o); led_strip(.1,-.05,3.17,2.7,-.04,3.18,9)
        # scrivania
        box(.22,-.80,.715,2.42,-.06,.75,o,bev=.006,seg=3)
        for x in (.34,2.30): 
            for y in (-.72,-.14): cyl(x,y,0,.715,.022,o,r2=.030)
            tube([(x,-.72,.62),(x,-.14,.62)],.013,o)
        box(1.72,-.74,.585,2.28,-.12,.712,o,bev=.003); box(1.98,-.745,.60,2.02,-.74,.70,bk)
        box(.72,-.70,.7505,1.62,-.36,.7535,mat('mat_','#3a4038',.9,bump=.6,bscale=700),bev=.0015)
        with at(1.17,-.24,.75): monitor(.82,.345,'ultra',2.0,curve=.035,zc=.33)
        with at(1.80,-.27,.75,-24): monitor(.31,.55,'vert',1.7,zc=.36)
        keyboard(1.10,-.53,.7535); loft([(1.41,-.53,.029,.052,.7535,2.3),(1.41,-.53,.031,.055,.768,2.3),(1.41,-.525,.024,.044,.787,2.2),(1.41,-.52,.008,.016,.792,2)],mat('mouse','#e6dccb',.5))
        pc(.27,-.60,.75,0); headphones(.60,-.23,.75,20); 
        for x in (.60,): pass
        asset('stationery_supplies',2.13,-.22,.7505,20,1,pick=['pencilcup']); [tube([(2.13+.01*math.cos(a),-.22+.01*math.sin(a),.76),(2.13+.035*math.cos(a),-.22+.035*math.sin(a),.76+.13+.02*k)],.0036,g_c(c)) for k,(a,c) in enumerate(((0,'#b4532f'),(1.5,'#262b36'),(2.9,'#d9b26a'),(4.4,'#8d987f')))]
        asset('industrial_microscope',.56,-.62,.7505,-35,.0001)
        asset('potted_plant_04',2.29,-.55,.7505,60,.8); d20(1.60,-.60,.7505,.016,g_c('#b4532f')); d20(1.565,-.635,.7505,.013,g_c('#3c5a72'),30)
        cyl(.66,-.50,.7505,.835,.038,mat('mug','#5e6a5b',.35)); cyl(.66,-.50,.828,.8355,.034,mat('tea','#5a3018',.1),bev=0)
        asset('desk_lamp_arm_01',2.18,-.38,.7505,200,.0001)
    light('AREA',.62,1.2,.98,2.2,'#dfe4ff',.75,.3,ry=90,spread=150)
    # seduta da scrivania
    with at(1.32,1.28,0,100):
        t=g('sagef')
        for i in range(5):
            a=2*math.pi*i/5; tube([(0,0,.09),(.29*math.cos(a),.29*math.sin(a),.065)],.016,bk); 
            with at(.29*math.cos(a),.29*math.sin(a),.03,math.degrees(a),rx=90): cyl(0,0,-.012,.012,.03,bk)
        cyl(0,0,.09,.42,.026,bk); box(-.13,-.13,.41,.13,.13,.43,bk,bev=.005)
        soft(-.25,-.25,.43,.25,.24,.52,t,r=.045,puff=.012)
        with at(0,.235,.80,rx=-10): 
            soft(-.235,-.035,-.27,.235,.045,.24,t,r=.04,puff=.02); box(-.20,.045,-.24,.20,.062,.21,o,bev=.008)
        tube([(0,.18,.43),(0,.30,.52),(0,.295,.72)],.017,bk,smooth_curve=True)
        for s in (-1,1): tube([(s*.24,.10,.43),(s*.30,.10,.50),(s*.30,.10,.655)],.012,bk,smooth_curve=True); box(s*.30-.035,-.12,.655,s*.30+.035,.16,.68,o,bev=.008,seg=3)
    # parete est: madia bassa, CRT, katana
    with at(3.77,2.02,0,-90):
        box(.05,-.42,.14,1.75,0,.56,o,bev=.004); 
        for i in range(3): box(.075+i*.555,-.431,.16,.075+i*.555+.545,-.42,.54,o,bev=.002,axis=2); box(.075+i*.555+.21,-.4325,.505,.075+i*.555+.335,-.429,.519,bk,bev=.001)
        for x in (.14,1.66):
            for y in (-.36,-.06): cyl(x,y,0,.14,.016,o)
        asset('television_02',.48,-.21,.56,0,.98); quad([(.335,-.372,.665),(.63,-.372,.665),(.63,-.362,.898),(.335,-.362,.898)],imat('s_crt',A('s_crt'),.2,emit=1.8),lg='lamp') if False else None
        asset('gamepad',.98,-.24,.5605,25,.9); asset('gaming_console',1.02,-.17,.5605,0,.0001)
        asset('potted_plant_04',1.55,-.2,.56,10,1.15); bookstack(1.25,-.21,.56,3,8,90)
        # katana a muro
        box(.28,-.028,1.62,1.30,0,1.70,w,bev=.004); [box(x,-.085,1.655,x+.022,-.02,1.735,w,bev=.004) for x in (.45,1.10)]
        asset('antique_katana_01',.79,-.062,1.715,0,1.0,ry=90,ground=False)
        pic(.38,-.001,2.25,0,.52,.70,'a_d20',g('black')); pic(1.12,-.001,2.25,0,.52,.70,'a_star',g('black'))
    rug(1.05,.45,3.05,2.45,g('knit'),rnd=True); 
    asset('modern_arm_chair_01',2.72,.62,0,62,.92,mats={'pillow':g('sagef')} if False else None)
    with at(0,0,0,0):
        with at(.62,0,0,0): pass
    with at(1.98,0,0,180): radiator(1.3,.5)
    with at(1.98+.16,.0,0,180): curtains(.0,1.68,.02,3.1,-.13)
    akari(1.95,1.55,2.48,.29,.72,48)
    switch(2.60,3.15,1.1,0) if False else None
def bimbo():
    o=g('oak')
    quad([(0,5.5985,0),(2.48,5.5985,0),(2.48,5.5985,3.2),(0,5.5985,3.2)],imat('mural',A('m_kid'),.85),name='mural')
    with at(.12,5.57,0,0):  # letto casetta: x lungo, y verso -
        L,D=1.80,.86; p=.045; H1,HT=1.42,1.92
        P=[]
        for x in (0,L-p):
            for y in (-D,-p): P.append((x,y,0,x+p,y+p,H1))
        P+=[(0,-D,.12,L,-D+p,.24),(0,-p,.12,L,0,.24),(0,-D,.12,p,0,.24),(L-p,-D,.12,L,0,.24),(0,-D,H1-p,L,-D+p,H1),(0,-p,H1-p,L,0,H1),(0,-D/2-p/2,HT-p,L,-D/2+p/2,HT),(0,-D,.40,p,0,.40+p),(L-p,-D,.40,L,0,.445),(0,-p,.40,L,0,.445)]
        boxes(P,o,bev=.004,seg=2,name='casetta')
        for x in (p/2,L-p/2):
            for s in (-1,1): 
                y0=-D/2; a=(x,y0+s*(D/2-p/2),H1-.01); b=(x,y0+s*.0,HT-.01); 
                ln=math.dist(a,b); ang=math.degrees(math.atan2(HT-H1,-s*(D/2-p/2)))
                with at(x,a[1],H1-.015,0,rx=ang): box(-p/2,0,-p/2,p/2,ln,p/2,o,bev=.004)
        soft(p,-D+p,.17,L-p,-p,.33,g('linenw'),r=.05,puff=.01)
        with at(L/2,-D/2,.035,180,s_=.97): drape('kid',tmat('kidd','waffle_pique_cotton',.3,gray=True,val=1.5,tint='#9aa78f',sheen=.3,spec=.1),.025)
        cush(.33,-D/2,.41,90,-12,g('linenw'),.6,.4,.13); cush(.52,-D/2-.1,.44,70,-35,g('rust'),.32,.32,.12)
        # luci a stella sul tetto
        for i in range(13): 
            x=.12+i*(L-.24)/12; z=HT-.07-.035*math.sin(i*2.1)**2; 
            with at(x,-D/2-.03,z): lathe([(0,-.013),(.013,0),(0,.013)],ledm(),seg=12).lightgroup='lamp'
        tube([(.12+i*(L-.24)/48,-D/2-.03,HT-.055-.035*math.sin(i/4*2.1)**2) for i in range(49)],.0015,g('blackm'),seg=6); warm(4,L/2,-D/2-.12,HT-.25,.3)
    # mobile giochi parete sud
    with at(1.60,3.25,0,180):
        C=shelf(1.42,.78,.34,3,2,o,plinth=.05)
        for i,c in enumerate(('#b4532f','#8d987f','#d9b26a')):
            x0,x1,z0,z1=C[0][i]; box(x0+.012,-.325,z0+.002,x1-.012,-.03,z1-.05,tmat('bin'+c,'rough_linen',.35,gray=True,val=1.6,tint=c),bev=.02,seg=3,smooth=False); box((x0+x1)/2-.045,-.3285,z1-.115,(x0+x1)/2+.045,-.323,z1-.095,g('blackm'))
        x0,x1,z0,z1=C[1][0]; books(x0+.01,x1-.12,z0,-.26,21); x0,x1,z0,z1=C[1][1]; asset('carved_wooden_elephant',x0+.13,-.18,z0,20,1.5); robot(x1-.12,-.17,z0,10,1.0)
        x0,x1,z0,z1=C[1][2]
        for k,(ww,c) in enumerate(((.15,'#3c5a72'),(.12,'#8d987f'),(.09,'#d9b26a'),(.06,'#b4532f'))):
            pts=[(x0+.21+ww*math.cos(a),-.17,z0+.018+ww*math.sin(a)) for a in [math.pi*t/20 for t in range(21)]]; tube(pts,.0165,g_c(c),seg=16)
        rocket(.22,-.17,.78,.95); asset('potted_plant_04',1.22,-.17,.78,0,.95); ship(.72,-.17,.785,30,1.25)
        for i,(x,c) in enumerate(((.95,'#d9b26a'),(1.0,'#8d987f'),(.975,'#b4532f'))): box(x-.024,-.20,.78+(i==2)*.049,x+.024,-.152,.828+(i==2)*.049,g_c(c),bev=.003)
        pic(.42,-.001,1.55,0,.50,.50,'a_cat',o); pic(1.05,-.001,1.55,0,.68,.46,'a_whale',o,pas=.03)
    # tappeto e giochi a terra
    rug(.62,3.72,1.72,4.72,tmat('rgk','curly_teddy_natural',.5,gray=True,val=1.3,tint='#e8dcc6',sheen=.5,nor=1.4),rnd=True,th=.02)
    asset('wicker_basket_02',.30,3.95,0,20,1.0); 
    rr=random.Random(5)
    for i in range(9): 
        x,y=1.3+rr.uniform(-.28,.25),4.1+rr.uniform(-.22,.25); s=.022
        with at(x,y,.021,rr.uniform(0,90)): box(-s,-s,0,s,s,2*s,g_c(rr.choice(['#b4532f','#8d987f','#d9b26a','#3c5a72','#dcc9ab'])),bev=.003)
    with at(0,5.22+.06,0,-90): curtains(-.02,1.23,.02,3.05,-.10,m=g('linenw')) if False else curtains(-.02,1.23,.55,3.05,-.10)
    # nuvola
    with at(1.30,4.35,2.45):
        for x,y,z,r in ((0,0,0,.17),(.17,.02,-.02,.13),(-.17,-.01,-.02,.135),(.07,.06,.09,.12),(-.08,.03,.08,.12)):
            with at(x,y,z): q=lathe([(r*math.cos(a),r*.86*math.sin(a)) for a in [math.radians(t*180/20-90) for t in range(21)]],washi(),seg=32,ang=80); q.visible_shadow=False; q.lightgroup='lamp'
        cyl(0,0,.1,.75,.0025,g('blackm'),seg=8); warm(30,0,0,0,.18)
    switch(2.48,4.86,1.05,-90)
def corridoio():
    o=g('oak')
    rug(4.05,4.72,9.55,5.36,tmat('runner','hessian_230',.4,gray=True,val=1.55,tint='#cdbb9d',nor=1.4),border=g('ink'),fringe=True)
    # mensola espositiva parete nord
    with at(4.1,5.6,0,0):
        box(0,-.15,1.02,4.75,0,1.045,o,bev=.002); box(0,-.15,1.045,4.75,-.142,1.065,o,bev=.002)
        led_strip(.05,-.03,1.012,4.7,-.02,1.018,6)
        z=1.0455
        asset('carved_wooden_elephant',.28,-.075,z,15,1.25); asset('vintage_spacecraft_instrument',0,0,-9,0,.001); ship(.75,-.078,z,78,.95); asset('Camera_01',1.22,-.08,z,-8,.8); d20(1.55,-.08,z,.045,g_c('#33483f'),12); d20(1.65,-.09,z,.028,g_c('#b4532f'),40)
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
    with at(7.55,4.10,0,-90): slats(4.05,0,1.15,o); box(-.01,-.045,1.15,4.06,0,1.175,o,bev=.003); led_strip(.05,-.012,1.178,4.0,-.006,1.182,7,rx=180) 
    with at(6.47,1.97):  # letto, testa +x
        box(-1.12,-.92,.14,1.03,.92,.26,o,bev=.006,seg=3); box(-.98,-.78,0,.95,.78,.14,g('black'),bev=.002)
        box(-1.02,-.81,.255,1.02,.81,.262,g('blackm')); soft(-1.0,-.80,.26,1.0,.80,.50,g('linenw'),r=.06,puff=.008)
        with at(0,0,.0): drape('bed',g('linen'),.045,puff=.022)
        for s in (-1,1): 
            cush(.80,s*.39,.62,90,-38,g('linenw'),.72,.46,.17); cush(.62,s*.36,.62,90+s*4,-34,g('sagef'),.58,.42,.15)
        cush(.44,.02,.60,90,-40,g('rust'),.50,.30,.12)
    with at(5.62,1.97,.02,0): pass
    # plaid in fondo al letto
    with at(6.47,1.97,.008): 
        pass
    for y,k in ((.72,0),(3.22,1)):
        with at(7.50,y+.23,0,-90):
            box(0,-.40,.30,.46,0,.325,o,bev=.004); box(0,-.40,.12,.46,0,.145,o,bev=.004); box(0,-.40,0,.022,0,.325,o,bev=.003); box(.438,-.40,0,.46,0,.325,o,bev=.003)
            if k==0: bookstack(.17,-.20,.325,3,4,10); asset('alarm_clock_01',.35,-.18,.325,-10,.85); d20lamp(.15,-.2,.60,.0001,.01,cord=False) if False else None
            else: d20(.33,-.26,.325,.026,g_c('#3c5a72')); asset('tea_set_01',.14,-.24,.325,40,1,pick=['cup_small_01']); 
            books(.03,.36,.146,-.33,31+k) if k else asset('wicker_basket_01',.23,-.2,.146,0,.8)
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
    rug(4.85,.55,6.9,3.45,g('teddy'),th=.018)
    with at(5.98,0,0,180): radiator(1.36,.5)
    with at(5.98+.28,0,0,180): curtains(0,1.95,.02,3.12,-.14,side=.28)
    asset('Ukulele_01',7.52,3.90,1.45,-90,1.0,rx=0)
    akari(5.75,2.2,2.42,.36,.62,60)
    pc_=0
    asset('potted_plant_02',7.12,.0001+.42,0,40,.001)
    switch(6.80,4.33,1.05,0)
def salotto():
    o,w,bk=g('oak'),g('walnut'),g('blackm')
    rug(8.0,.55,10.1,3.15,tmat('rgs','caban',.4,gray=True,val=1.9,tint='#d9cdb8',sheen=.4,nor=1.5),border=g('ink'),fringe=False,th=.016)
    with at(7.67,.78,0,90):
        sofa(2.5,.98,g('teddy'),2); cush(.42,-.50,.62,12,62,g('sagef'),.50,.50,.17); cush(.66,-.56,.58,-8,60,g('rust'),.40,.40,.15); cush(2.10,-.50,.62,-14,62,tmat('chk','wool_boucle' if os.path.exists(TEX+'wool_boucle_diff.jpg') else 'poly_wool_herringbone',.3,gray=True,val=1.4,tint='#4c5563',sheen=.3),.50,.50,.17)
        with at(2.0,-.50,.018,-90): pass
        # sopra il divano
        pic(.62,0,1.72,0,.74,.98,'a_wave',o); pic(1.62,0,1.72,0,.98,.74,'a_mtn',o)
    with at(7.98,3.80):
        cyl(0,0,0,.025,.15,g('black')); cyl(0,0,.02,1.35,.010,g('black')); 
    akari(7.98,3.80,1.52,.21,1.35,26,cord=False)
    # tavolino
    rtable(9.18,1.98,.92,.36,o,3,.032); rtable(9.72,2.62,.46,.44,w,3,.026)
    asset('chess_set',9.12,1.90,.36,24,.80)
    asset('tea_set_01',9.40,2.26,.36,150,.95,pick=['cup_small_01','saucer_circular_04']) if False else None
    asset('carved_wooden_plate',9.72,2.62,.44,0,.9); asset('croissant',9.70,2.64,.455,30,.9); asset('lemon',9.79,2.58,.462,0,.8,rx=80)
    # parete media
    with at(10.75,2.50,0,-90):
        slats(2.47,0,3.2,o)
        asset('modern_wooden_cabinet',1.23,-.30,0,0,.98,skip=['path'])
        quad([(.45,-.075,.98),(2.01,-.075,.98),(2.01,-.075,1.86),(.45,-.075,1.86)],nosample(imat('s_tv',A('s_tv'),.2,emit=1.5)),lg='lamp',name='tv')
        boxes([(.437,-.078,.967,2.023,-.03,.98),(.437,-.078,1.86,2.023,-.03,1.873),(.437,-.078,.967,.45,-.03,1.873),(2.01,-.078,.967,2.023,-.03,1.873),(.5,-.05,1.0,1.95,-.03,1.84)],bk,bev=.001)
        light('AREA',1.23,-.10,1.42,3.5,'#ffc9a6',1.5,.8,rx=90,spread=150)
        z=.665
        asset('gaming_console',.42,-.28,z,-6,.95); asset('gamepad',.86,-.32,z,10,.9); asset('concrete_cat_statue',2.18,-.28,z,-150,.95); asset('potted_plant_04',.13,-.25,z,0,1.05); bookstack(1.82,-.28,z,3,14,90); d20(1.82,-.28,z+.115,.04,g_c('#b4532f'),15)
        led_strip(.05,-.05,3.165,2.42,-.04,3.175,8)
        box(1.0,-.36,z,1.5,-.27,z+.06,bk,bev=.012,seg=3)
    # piante e tende
    plant_p(8.05,.38,.95)
    with at(10.14+.26,0,0,180): curtains(0,1.92,.02,3.12,-.13,open_=.42,side=.22)
    asset('Ukulele_01',0,0,-9,0,.001)
    akari(9.2,2.0,2.38,.38,.60,64)
    switch(9.50,4.33,1.05,0)
    # scorrevole shoji (lato cucina)
    with at(10.87,2.70,0,-90) if False else at(10.87,1.72,0,90):
        shoji_door(.96,2.32)
    with at(10.87,1.60,0,90): box(0,-.06,2.36,2.12,-.0,2.41,bk,bev=.002)
    # mensola alta parete nord
    with at(8.75,4.33): 
        box(-.95,-.22,1.55,.70,0,1.575,o,bev=.003); books(-.93,-.42,1.575,-.18,51); ship(-.18,-.115,1.61,68,1.15); tube([(-.18,-.115,1.575),(-.18,-.115,1.62)],.003,bk); games(.18,-.13,1.575,[1,6],.24,.2); asset('ceramic_vase_04',.52,-.115,1.575,0,.75)
        box(-.95,-.22,1.98,.70,0,2.005,o,bev=.003); asset('television_02',-.62,-.12,2.005,0,.0001); books(-.2,.68,2.005,-.18,52); asset('ceramic_vase_03',-.80,-.11,2.005,0,.8); asset('ceramic_vase_02',-.52,-.115,2.005,0,.75)
def plant_p(x,y,s=1,p=None):
    m=p or mat('potc','#c9bfae',.75,bump=.5,bscale=120)
    pot(x,y,.19,.36,m)
    with at(x,y,.31,25,s_=s): 
        import lib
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
        asset('ceramic_pot',1.02,-.20,.906,10,.42); asset('vintage_electric_kettle',0,0,-9,0,.001)
        asset('wooden_cutting_board',1.36,-.045,.90,0,.85,rx=80); asset('wooden_bowl_01',1.56,-.30,.90,0,.85); [asset('lemon',1.53+dx,-.30+dy,.925+dz,a,.85,rx=80) for dx,dy,dz,a in ((0,0,0,0),(.07,.03,.005,60),(.03,-.06,.01,120))]
        cyl(.655,-.10,.90,1.03,.045,mat('cer1','#cdbfa6',.6)); asset('wooden_spoon',.655,-.10,.97,20,.95,rx=78)
        for i in range(3): cyl(1.68+i*.0,-.12+i*.0,.90,.90,.04,bk) if False else None
        # mensole
        for z in (1.52,1.86): box(0,-.24,z,W_,0,z+.028,o,bev=.003)
        led_strip(.04,-.20,1.513,W_-.04,-.192,1.519,7)
        for i in range(6): cup(.12+i*.105,-.12,1.548,['#e7dccb','#8d987f','#c9a58a','#e7dccb','#5e6a5b','#c9a58a'][i])
        for i in range(5): 
            x=.86+i*.12; cyl(x,-.12,1.548,1.548+.135,.042,glass('jar','#eef0ea'),seg=28); cyl(x,-.12,1.551,1.548+.05+.05*((i*7)%3)/2,.038,g_c(['#8a5a34','#d9c08f','#3e2a1c','#a8694a','#e4d9bd'][i]),bev=0,seg=28); cyl(x,-.12,1.683,1.70,.044,o)
        asset('wooden_bowl_02',1.58,-.12,1.548,0,1.0); 
        for k in range(5): lathe([(0,.004+k*.012),(.05,.004+k*.012),(.10,.02+k*.012),(.105,.022+k*.012),(.05,.008+k*.012),(0,.008+k*.012)],g_c('#d8cbb5'),.18,-.12) if False else None
        with at(.20,-.12,1.888): [lathe([(0,k*.011),(.05,k*.011),(.095,.012+k*.011),(.097,.015+k*.011),(.05,.005+k*.011),(0,.005+k*.011)],g_c('#d8cbb5')) for k in range(6)]
        with at(.45,-.12,1.888): [lathe([(0,k*.022),(.03,k*.022),(.062,.05+k*.022),(.064,.05+k*.022),(.03,.006+k*.022),(0,.006+k*.022)],g_c('#8d987f')) for k in range(4)]
        asset('wine_bottles_01',.95,-.12,1.888,0,.92,pick=['01','02','_a','_b']) ; asset('potted_plant_04',1.30,-.12,1.888,0,.95); asset('rubber_duck_toy',1.52,-.12,1.888,0,.0001); d20(1.55,-.12,1.888,.05,g_c('#c08a4e'),12); asset('ceramic_vase_03',1.72,-.12,1.888,0,.65)
    # colonne parete est
    with at(13.78,4.14,0,-90):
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
            for x,c,s in ((.32,'linen',.46),(.80,'rust',.40),(2.2,'linen',.46)): cush(x,-.10,.70,0,74,g(c),s,s,.14)
            pic(.62,0,1.72,0,.80,.54,'a_ramen',o,pas=.025); pic(1.36,0,1.72,0,.42,.70,'a_bonsai',g('black'),pas=.02); pic(1.98,0,1.72,0,.56,.74,'a_knight',o,pas=.04)
        T=(-1.02,1.78)
        rtable(T[0],T[1],1.18,.74,o,4,.034)
        chair(T[0]-.68,T[1]+.38,-60); chair(T[0]-.64,T[1]-.50,-125); chair(T[0]+.05,T[1]-.86,-182)
        z=.74
        asset('ceramic_vase_02',T[0]+.03,T[1]+.05,z,0,.70); branch(T[0]+.03,T[1]+.05,z+.19)
        asset('tea_set_01',T[0]-.27,T[1]+.14,z,-70,.9,pick=['teapot_01','teapot_01_lid']); cup(T[0]-.32,T[1]-.12,z,'#8d987f'); cup(T[0]+.28,T[1]-.18,z,'#c9a58a')
        for i in range(5): d20(T[0]+.05+.05*math.cos(i*1.3),T[1]-.33+.05*math.sin(i*1.3),z,.011+.002*(i%3),g_c(['#b4532f','#3c5a72','#d9b26a','#33483f','#7d3b2a'][i]),i*40)
        d20lamp(T[0],T[1],1.92,.30,60,True,.010,15)
        with at(-.36+.10,.0,0,180): curtains(0,1.32,1.02,3.1,-.10,open_=.12)
        with at(-.36,0,0,180): radiator(1.1,.5)
    # parete ovest: stazione caffè
    with at(10.87,.15,0,90):
        with at(0,0,0,0): box(.05,-.34,.12,1.45,0,.86,fr,bev=.003); box(.03,-.36,.86,1.47,0,.89,o,bev=.004); box(.08,-.30,0,1.42,0,.12,bk); boxes([(.05+i*.4667+.003,-.352,.13,.05+(i+1)*.4667-.003,-.34,.85) for i in range(3)],fr,axis=2)
        coffee(.42,-.17,.89); asset('tea_set_01',.80,-.18,.89,0,.0001); [cup(.75+i*.085,-.12,.89,c) for i,c in enumerate(('#e7dccb','#c9a58a','#8d987f'))]; asset('potted_plant_02',1.22,-.17,.89,0,.52)
        box(.05,-.20,1.45,1.45,0,1.475,o,bev=.003); books(.08,.62,1.475,-.17,61); games(.92,-.115,1.475,[4,9,2],.25,.2); asset('Ukulele_01',0,0,-9,0,.001); asset('ceramic_vase_01',1.28,-.10,1.475,0,.75)
        led_strip(.08,-.17,1.442,1.42,-.162,1.448,3.5)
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
    tube([(10.796,7.75,1.05),(10.76,7.75,1.05),(10.76,7.75,2.18),(10.72,7.75,2.24),(10.42,7.75,2.24)],.010,br,smooth_curve=False); cyl(10.42,7.75,2.205,2.22,.125,br); box(10.74,7.60,1.02,10.79,7.90,1.06,br,bev=.012,seg=3)
    tube([(10.74,7.90,1.04),(10.70,7.95,.80),(10.73,7.98,.62),(10.745,7.96,.95),(10.75,7.95,1.45)],.006,br,smooth_curve=True); cyl(10.73,7.95,1.45,1.62,.012,br)
    # pixel art in mosaico: cuore
    HX=["0110110","1111111","1111111","0111110","0011100","0001000"]; S=.075
    with at(9.62,8.196,1.62): 
        boxes([(x*S+.003,-.007,(5-y)*S+.003,(x+1)*S-.003,0,(6-y)*S-.003,1 if (x,y) in((1,1),(1,0)) else 0) for y,r_ in enumerate(HX) for x,v in enumerate(r_) if v=='1'],[mat('tr','#b4532f',.18,coat=.5),mat('tc','#efe2cf',.18,coat=.5)],bev=.0015)
    box(9.06,8.08,1.05,9.46,8.196,1.07,o); [cyl(9.14+i*.09,8.14,1.07,1.07+h,.027,g_c(c)) for i,(h,c) in enumerate(((.17,'#5e6a5b'),(.15,'#c9a58a'),(.19,'#2b2a28')))]
    asset('wooden_stool_02',9.30,7.62,.009,10,1.35)
    # lavabo parete est
    with at(10.80,7.12,0,-90):
        box(0,-.48,.42,1.18,0,.80,o,bev=.004); boxes([(.004+i*.587,-.494,.425,.583+i*.587,-.48,.795) for i in range(2)],o,axis=0); box(-.01,-.50,.80,1.19,0,.825,g('cement'),bev=.003)
        p=mat('basin','#d9cfbf',.5,bump=.2,bscale=60); lathe([(0,.828),(.13,.828),(.185,.87),(.205,.955),(.197,.957),(.175,.875),(.12,.845),(0,.842)],p,.60,-.255); tap(.60,-.045,.825,.30,.17,br)
        with at(.60,-.0,1.62,rx=90): cyl(0,0,.018,.03,.40,mat('mirror','#f2f2f0',.02,1),seg=96); lathe([(.36,.004),(.392,.004),(.392,.016),(.36,.016),(.36,.004)],ledm(),seg=96).lightgroup='lamp'; lathe([(.400,.012),(.412,.012),(.412,.034),(.400,.034),(.400,.012)],o,seg=96)
        for dx,dz in ((-.42,0),(.42,0)): light('AREA',.60+dx,-.05,1.62+dz,4,'#ffdcb8',.1,.7,rx=90)
        asset('rubber_duck_toy',.16,-.26,.825,25,.52); cyl(.98,-.20,.825,.965,.032,g_c('#8d987f')); cyl(.98,-.20,.965,1.0,.008,bk); asset('potted_plant_04',1.08,-.30,.825,0,.7)
        soft(.30,-.40,.10,.78,-.08,.16,g('waffle'),r=.025) if False else None
        box(.0,-.46,.20,1.18,0,.222,o,bev=.003); [soft(.10+i*.34,-.42,.222+k*.062,.40+i*.34,-.06,.282+k*.062,g(['waffle','sagef','linen'][(i+k)%3]),r=.026,puff=.004) for i in range(3) for k in range(2 if i!=1 else 3) if .222+k*.062<.4]
        boxes([(0,-.46,.0,.022,0,.42),(1.158,-.46,.0,1.18,0,.42)],o,bev=.003)
    # sanitari parete ovest
    with at(8.988,6.05,0,90): toilet()
    with at(8.988,6.66,0,90): toilet(True)
    with at(8.988,6.36,0,90): cyl_y(0,-.05,.70,.05,.10,g('white')) if False else None
    tube([(9.0,6.34,.74),(9.06,6.34,.74),(9.06,6.44,.74)],.006,br); 
    with at(9.06,6.345,.74,rx=-90): cyl(0,0,.0,.09,.048,mat('tp','#f4f1ea',.95))
    # scaldasalviette
    with at(9.62,5.72,0,180): 
        pass
    with at(8.99,5.75,0,90): pass
    boxes([(9.12,5.722,.9,9.14,5.76,1.95),(9.56,5.722,.9,9.58,5.76,1.95)],bk); [tube([(9.13,5.765,z),(9.57,5.765,z)],.008,bk) for z in (.95,1.07,1.19,1.45,1.57,1.83)]; 
    with at(9.57,5.72,0,180): towel(.06,.40,1.57,-.05,.62,g('waffle')); towel(.10,.38,1.07,-.05,.5,g('sagef')) if False else None
    with at(8.98,7.60+.02,0,-90): pass
    for x,y in ((9.9,6.2),(9.9,7.0),(9.6,7.75)): spot(x,y,60)
def towel(x0,x1,z,y,l,m):
    bm=bmesh.new(); 
    for s,ln in ((-1,l),(1,l*.86)): box(x0,y+s*.012-.004,z-ln,x1,y+s*.012+.004,z+.004,m,bev=.0035)
    bm.free(); box(x0,y-.016,z,x1,y+.016,z+.012,m,bev=.005,seg=3)
def wc():
    o,bk,br=g('oak'),g('blackm'),g('brass'); t=g('tile'); cl=g('clay')
    box(11.02,7.644,0,12.07,7.65,1.35,t,bev=0,axis=2); 
    box(12.17,7.642,0,13.25,7.65,3.2,cl,bev=0); box(13.242,6.5,0,13.25,7.65,3.2,cl,bev=0); box(12.17,6.5,0,13.25,6.508,3.2,cl,bev=0); boxes([(12.17,7.45,0,12.178,7.65,3.2),(12.17,6.5,0,12.178,6.63,3.2),(12.17,6.5,2.2,12.178,7.65,3.2)],cl,bev=0)
    with at(11.30,7.644,0,0):
        box(0,-.36,.72,.76,0,.76,o,bev=.004); p=mat('basin','#d9cfbf',.5,bump=.2,bscale=60); lathe([(0,.762),(.11,.762),(.155,.80),(.17,.87),(.162,.872),(.146,.805),(.10,.778),(0,.775)],p,.38,-.19); tap(.38,-.035,.76,.24,.13,bk)
        with at(.38,0,1.60,rx=90): loft([(0,0,.23,.36,.012,2),(0,0,.23,.36,.022,2)],mat('mirror','#f2f2f0',.02,1)); loft([(0,0,.24,.37,.002,2),(0,0,.24,.37,.014,2)],o)
        cyl(.68,-.10,.76,.89,.028,g_c('#8d987f')); soft(.03,-.30,.40,.40,-.04,.46,g('waffle'),r=.02) if False else None
        asset('potted_plant_04',.09,-.16,.76,0,.62)
    with at(13.242,7.00,0,-90): toilet(); pic(0,0,1.72,0,.44,.44,'a_cat',o,pas=.02)
    asset('wicker_basket_01',12.95,6.66,0,0,.8)
    spot(11.55,7.05,40); spot(12.62,7.0,36); led_strip(11.35,7.636,2.0,12.0,7.642,2.006,2) if False else None
def attesa():
    o,w,bk=g('oak'),g('walnut'),g('blackm')
    # boiserie a doghe parete sud
    with at(13.70,4.27,0,180): slats(1.86,0,3.2,o); led_strip(.05,-.05,3.165,1.82,-.04,3.175,11)
    rug(11.95,4.42,13.55,5.75,tmat('rga','curly_teddy_natural',.5,gray=True,val=1.25,tint='#ddd0ba',sheen=.5,nor=1.4),th=.016)
    asset('modern_arm_chair_01',12.27,4.86,0,196,.95); asset('modern_arm_chair_01',13.30,4.88,0,164,.95)
    rtable(12.79,4.62,.42,.50,w,3,.024); bookstack(12.76,4.60,.50,2,9,20); cup(12.88,4.70,.50,'#e7dccb')
    with at(13.70,4.27,0,180): pic(.93,-.03,1.72,0,1.25,.88,'a_mtn',o)
    # scaffale giochi da tavolo contro blocco bagno
    with at(12.70,6.40,0,0):
        asset('wooden_display_shelves_01',0,-.19,0,0,1.0)
        cw=.335; xs=(-.345,0,.345); zz=(.455,.83,1.20)
        games(xs[0],-.17,zz[0],[1,5,9]); books(xs[1]-.15,xs[1]+.14,zz[0],-.30,71); asset('potted_plant_04',xs[2],-.18,zz[0],0,1.0)
        asset('concrete_cat_statue',xs[0],-.18,zz[1],-170,.9); games(xs[1],-.17,zz[1],[6,2,11]); books(xs[2]-.15,xs[2]+.13,zz[1],-.30,72)
        books(xs[0]-.15,xs[0]+.12,zz[2],-.30,73); asset('ceramic_vase_02',xs[1],-.18,zz[2],0,.85); games(xs[2],-.17,zz[2],[4,8,10])
        rocket(-.36,-.18,1.56,.0001); asset('ceramic_vase_04',.32,-.18,1.56,0,.95); asset('carved_wooden_elephant',-.3,-.18,1.56,20,1.6); d20(.02,-.18,1.56,.06,g_c('#33483f'),18)
    # angolo ingresso
    with at(13.35,7.65,0,0): 
        slats(1.10,0,2.1,w); box(.02,-.36,.40,1.08,0,.44,o,bev=.004); boxes([(.02,-.36,0,.05,0,.40),(1.05,-.36,0,1.08,0,.40)],o,bev=.003); soft(.03,-.35,.44,1.07,-.03,.50,g('sagef'),r=.025,puff=.006)
        for i in range(5): tube([(.13+i*.21,-.03,1.62),(.13+i*.21,-.11,1.64)],.012,o)
        coat(.34,-.09,1.63); asset('wicker_basket_01',.55,-.18,0,0,.95)
    # tisaneria
    with at(11.02,5.52,0,90) if False else at(11.02,5.62,0,90):
        box(.0,-.30,.12,.74,0,.80,o,bev=.003); box(-.01,-.31,.80,.75,0,.82,g('cement'),bev=.003); box(.03,-.27,0,.71,0,.12,bk); boxes([(.003,-.314,.13,.368,-.30,.79),(.372,-.314,.13,.737,-.30,.79)],o,axis=2)
        asset('vintage_electric_kettle',.20,-.155,.82,70,.72); [cup(.42+i*.09,-.10,.82,c) for i,c in enumerate(('#8d987f','#c9a58a','#e7dccb'))]; asset('tea_set_01',.55,-.21,.82,0,.85,pick=['sugar_cup_01'])
        pic(.37,0,1.62,0,.52,.68,'a_lorenz',g('black'),pas=.045)
    plant_c(14.16,5.32,.0001) if False else None
    plant_p(11.42,4.62,.0001) if False else None
    akari(12.75,5.15,2.35,.36,.7,85); akari(13.35,5.75,2.68,.22,1.0,40)
    for x,y in ((11.6,5.9),(12.75,6.0),(13.9,6.3),(13.9,7.1),(11.7,4.8)): spot(x,y,30)
def coat(x,y,z):
    m=tmat('coatm','poly_wool_herringbone',.3,gray=True,val=1.3,tint='#6f685c',sheen=.4); loft([(x,y-.05,.03,.04,z,2),(x,y-.05,.17,.055,z-.12,2.4),(x,y-.05,.19,.07,z-.45,2.2),(x,y-.05,.21,.085,z-.85,2.2),(x,y-.05,.20,.08,z-.93,2.2)],m,seg=48)
    for s in (-1,1): tube([(x+s*.15,y-.05,z-.13),(x+s*.215,y-.055,z-.40),(x+s*.215,y-.06,z-.68)],.046,m,seg=20,smooth_curve=True)
def plant_c(x,y,s): asset('potted_plant_01',x,y,0,0,s)
def sedute():
    """studio di psicologia dell'eta' evolutiva: gioco verso la finestra, colloqui alla scrivania verso l'ingresso"""
    o,w,bk=g('oak'),g('walnut'),g('blackm')
    with sframe():
        # ---- ZONA GIOCO (y < 3.4)
        rug(.24,1.24,1.96,2.96,tmat('rgse2','curly_teddy_natural',.5,gray=True,val=1.3,tint='#e6d8bf',sheen=.5,nor=1.4),rnd=True,th=.022)
        teepee(.66,.68,.50,1.50)
        train(1.24,1.80,.022)
        bear(.50,1.42,.022,-38,1.0)
        with at(1.62,.56): lathe([(0,0),(.20,0),(.235,.03),(.245,.15),(.235,.27),(.20,.30),(0,.305)],tmat('pouf','rough_linen',.4,gray=True,val=1.5,tint='#c08163',sheen=.3),seg=64,ang=80)
        # vassoio della sabbia su base bassa
        with at(2.22,.98,0,-90):
            boxes([(-.40,-.27,.40,.40,.27,.424),(-.38,-.25,.10,.38,.25,.118)],o,bev=.003); [cyl(x,y,0,.40,.017,o,r2=.022) for x in (-.36,.36) for y in (-.23,.23)]
            with at(0,0,.424,-18,s_=1.72): zen(0,0,0)
            asset('carved_wooden_elephant',.17,.06,.455,30,1.05); house(-.14,-.08,.452,.055,'#b4532f'); house(-.04,-.13,.452,.042,'#d9b26a')
            asset('wicker_basket_02',0,0,.119,0,.72)
        # lavagna ad altezza bimbo
        with at(2.5,1.52,0,-90):
            W=1.06; quad([(-.0,-.012,.50),(W,-.012,.50),(W,-.012,1.265),(0,-.012,1.265)],imat('i_chalk',A('a_chalk'),.9),name='art')
            boxes([(-.022,-.024,.478,0,0,1.287),(W,-.024,.478,W+.022,0,1.287),(-.022,-.024,1.265,W+.022,0,1.287),(-.022,-.055,.478,W+.022,0,.50)],o,bev=.002)
            for i,c in enumerate(('#e9e4d6','#d9b26a','#b4532f','#86a3ab')): 
                with at(.10+i*.085,-.040,.505,0,ry=90): cyl(0,0,0,.055,.005,g_c(c),seg=10,bev=0)
        # tavolino da disegno con sgabelli
        rtable(2.02,2.92,.66,.47,o,3,.024)
        asset('office_notepads',1.98,2.84,.4705,-62,1,pick=['a4_stack']); asset('stationery_supplies',2.18,3.06,.4705,0,1,pick=['pencilcup'])
        rr=random.Random(8)
        for i,c in enumerate(('#b4532f','#d9b26a','#5e7f8c','#8d987f','#3c5a72')):
            with at(1.86+rr.uniform(-.05,.08),3.04+rr.uniform(-.05,.05),.4765,rr.uniform(0,180),ry=90): cyl(0,0,-.045,.045,.0045,g_c(c),seg=8,bev=0)
        for x,y,c in ((1.52,2.80,'#8d987f'),(1.95,2.33,'#c89b7b')): 
            with at(x,y): lathe([(0,.255),(.13,.255),(.148,.262),(.152,.275),(.145,.288),(0,.290)],g_c(c),seg=64); [tube([(.125*math.cos(a),.125*math.sin(a),0),(.095*math.cos(a),.095*math.sin(a),.257)],.012,o,seg=14) for a in (.4,1.97,3.54,5.11)]
        # libri frontali, parete ovest
        for z,ims in ((.34,('a_whale','a_star','a_dino')),(.74,('a_moon','a_cat','a_bonsai'))):
            with at(.1,1.72,z,90):
                box(0,-.085,0,.98,0,.016,o,bev=.002); box(0,-.085,.016,.98,-.075,.062,o,bev=.002)
                for i,im in enumerate(ims):
                    with at(.17+i*.32,-.050,.017,0,rx=-10): ww=.245 if im not in('a_star','a_bonsai') else .19; box(-ww/2,0,0,ww/2,.012,.25,mat('lcov','#e9dfca',.6),bev=.002); quad([(-ww/2+.003,-.0007,.003),(ww/2-.003,-.0007,.003),(ww/2-.003,-.0007,.247),(-ww/2+.003,-.0007,.247)],imat('i_'+im,A(im),.45),name='art')
        pic(.1,2.21,1.55,90,.64,.60,'a_dino',o,pas=.03)
        pic(2.5,2.90,1.62,-90,.86,.62,'a_emo',o,pas=.0)
        # mobile basso fra gioco e colloqui: aperto verso i bambini
        with at(1.16,3.76,0,0):
            C=shelf(1.33,.80,.33,3,2,o,plinth=.05)
            for i,c in enumerate(('#8d987f','#d9b26a','#b4532f')):
                x0,x1,z0,z1=C[0][i]; box(x0+.012,-.315,z0+.002,x1-.012,-.03,z1-.05,tmat('bin'+c,'rough_linen',.35,gray=True,val=1.6,tint=c),bev=.02,seg=3,smooth=False); box((x0+x1)/2-.045,-.3185,z1-.115,(x0+x1)/2+.045,-.313,z1-.095,bk)
            x0,x1,z0,z1=C[1][0]; games((x0+x1)/2,-.17,z0,[1,8,4,11]); x0,x1,z0,z1=C[1][1]; robot(x0+.12,-.17,z0,10,1.05); asset('concrete_cat_statue',x1-.13,-.17,z0,-10,.8)
            x0,x1,z0,z1=C[1][2]
            for ww,c in ((.15,'#3c5a72'),(.12,'#8d987f'),(.09,'#d9b26a'),(.06,'#b4532f')): tube([((x0+x1)/2+ww*math.cos(a),-.17,z0+.018+ww*math.sin(a)) for a in [math.pi*t/20 for t in range(21)]],.0165,g_c(c),seg=16)
            dollhouse(.98,-.165,.80); rocket(.60,-.17,.80,.80); asset('potted_plant_04',.20,-.17,.80,0,1.0)
        # ---- ZONA COLLOQUI (y > 3.8)
        rug(1.02,4.02,2.44,5.98,tmat('rgse','hessian_230',.4,gray=True,val=1.75,tint='#dccdb2',nor=1.5),border=g('sagef'),fringe=False,th=.012)
        with at(2.46,5.42,0,180):      # scrivania: chi lavora ha la parete alle spalle e vede tutta la stanza
            box(0,0,.715,1.34,.66,.745,o,bev=.005,seg=3); [cyl(x,y,0,.715,.018,o,r2=.026) for x in (.07,1.27) for y in (.07,.59)]; box(.10,.555,.36,1.24,.575,.714,o,bev=.002,axis=0)
            box(.06,.03,.60,.50,.52,.713,o,bev=.003)
            with at(.30,.27,.745,14): laptop()
            asset('office_notepads',.82,.20,.7455,3,1,pick=['a4_stack']); asset('stationery_supplies',.86,.22,.757,60,1,pick=['pen_fancy']); asset('stationery_supplies',1.22,.12,.7455,0,1,pick=['pencilcup'])
            asset('desk_lamp_arm_01',.11,.50,.745,-40,.60); tissue(.98,.50,.745); d20(.66,.55,.745,.034,g_c('#33483f'),20); cup(.62,.13,.745,'#8d987f')
        chair(1.80,5.74,0,seat=g('sagef')); chair(1.44,4.42,176,seat=g('linen')); chair(2.10,4.44,-172,seat=g('linen'))
        with at(1.20,6.09,0,0):
            slats(1.30,0,3.2,o)
            box(.06,-.25,1.60,1.24,-.024,1.625,o,bev=.003); books(.10,.62,1.625,-.23,81); asset('potted_plant_04',.76,-.14,1.625,0,.95); asset('marble_bust_01',1.04,-.14,1.625,0,.52)
            led_strip(.09,-.23,1.592,1.21,-.222,1.598,4)
        pic(2.5,4.86,1.62,-90,.84,1.10,'a_mtn2',o)
        # libreria nel rientro
        with at(.06,3.46,0,180):
            C=shelf(.88,2.35,.30,1,6,o); 
            for j,sd in ((1,92),(3,93),(4,94)): x0,x1,z0,z1=C[j][0]; books(x0+.01,x1-(.02 if j==3 else .30),z0,-.26,sd)
            x0,x1,z0,z1=C[0][0]; games(x0+.21,-.15,z0,[3,7,9]); games(x1-.21,-.15,z0,[6,10])
            x0,x1,z0,z1=C[2][0]; asset('ceramic_vase_01',x0+.18,-.15,z0,0,.8); hourglass(x0+.45,-.15,z0); d20(x1-.14,-.16,z0,.05,g_c('#3c5a72'),10)
            x0,x1,z0,z1=C[1][0]; asset('carved_wooden_elephant',x1-.15,-.16,z0,-20,1.6); x0,x1,z0,z1=C[4][0]; asset('concrete_cat_statue',x1-.15,-.15,z0,170,.95); x0,x1,z0,z1=C[5][0]; asset('wicker_basket_01',(x0+x1)/2,-.15,z0,0,1.0)
        asset('wall_clock',2.46,3.98,1.98,-90,.9)
        asset('potted_plant_02',.30,5.82,0,60,.0001) if False else None
        with at(2.39+.10,0,0,180): curtains(-.0,1.42,.02,3.1,-.13,side=.0)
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
ALL=dict(studio=studio,bimbo=bimbo,corridoio=corridoio,camera=camera,salotto=salotto,cucina=cucina,bagno=bagno,wc=wc,attesa=attesa,sedute=sedute)

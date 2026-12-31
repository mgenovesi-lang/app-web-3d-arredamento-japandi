"""grafica per la stanza della neonata e per l'angolo ricamo"""
exec(open('art2.py').read().split('# Lorenz')[0])
import random
from percorsi import S as _S
O=_S+'art/'; F2x=lambda s,b=True,m=False: font(s,b,m)
def hx(c): c=c.lstrip('#'); return tuple(int(c[i:i+2],16) for i in(0,2,4))
IN=(38,36,33); CR=(243,234,220); RO=hx('#d9a497'); RD=hx('#b9705f'); SG=hx('#97a58c'); YE=hx('#dcb878'); LN=hx('#e4d8c4')
rr=random.Random(21); rg=np.random.default_rng(21)
AA=2
def star(d,x,y,s,c,n=4,k=.32):
    d.polygon([(x+(s if i%2==0 else s*k)*math.sin(math.pi*i/n),y-(s if i%2==0 else s*k)*math.cos(math.pi*i/n)) for i in range(2*n)],fill=c)
# ---- murale: colline cipria e salvia, luna, orsa minore, un pianeta con l'anello
def murale():
    W,H=1984,2560; im=Image.new('RGB',(W*AA,H*AA)); a=np.zeros((H*AA,W*AA,3),np.float32); t=np.linspace(0,1,H*AA)[:,None,None]; a[:]=np.array(hx('#efe5d8'))*(1-t)+np.array(hx('#f0d9cc'))*t; im=Image.fromarray(a.astype(np.uint8)); d=ImageDraw.Draw(im); k=AA
    # luna grande con alone
    for r,c in ((330,'#f0ddcd'),(270,'#f1d8c4')): d.ellipse(((1330-r)*k,(760-r)*k,(1330+r)*k,(760+r)*k),fill=hx(c))
    d.ellipse((1120*k,550*k,1540*k,970*k),fill=hx('#edc7a0'))
    for x,y,r in ((1250,690,34),(1400,820,48),(1330,900,22),(1440,680,20),(1220,820,20)): d.ellipse(((x-r)*k,(y-r)*k,(x+r)*k,(y+r)*k),fill=hx('#e4b88f'))
    # pianeta con anello
    d.ellipse((330*k,620*k,470*k,760*k),fill=hx('#a9b59d')); 
    ring=Image.new('L',(420*k,420*k),0); q=ImageDraw.Draw(ring); q.ellipse((60*k,165*k,360*k,255*k),outline=255,width=11*k); ring=ring.rotate(18,Image.BICUBIC); m=np.array(ring); yy,xx=np.mgrid[0:420*k,0:420*k]; b=(np.hypot(xx-210*k,yy-210*k)<70*k)&((yy-210*k)+(xx-210*k)*math.tan(math.radians(18))<0); m[b]=0
    im.paste(Image.new('RGB',ring.size,hx('#c98f7e')),((400-210)*k,(690-210)*k),Image.fromarray(m)); d=ImageDraw.Draw(im)
    # orsa minore
    U=[(620,300),(700,390),(740,500),(760,640),(890,700),(940,570),(820,520)]; U=[(x+30,y-40) for x,y in U]
    d.line([(x*k,y*k) for x,y in U[:4]]+[(x*k,y*k) for x,y in U[4:]]+[(U[2][0]*k,U[2][1]*k)],fill=hx('#d8b3a3'),width=5*k)
    for i,(x,y) in enumerate(U): star(d,x*k,y*k,(34 if i==0 else 22)*k,hx('#c07f6c'))
    for i in range(34):
        x,y=rr.randint(60,W-60),rr.randint(70,1060)
        if math.hypot(x-1330,y-760)<360 or math.hypot(x-400,y-690)<190 or min(math.hypot(x-u,y-v) for u,v in U)<90: continue
        star(d,x*k,y*k,rr.choice((9,12,16))*k,hx(rr.choice(('#d9a497','#c9b08a','#a9b59d'))))
    for i,(c,b,h_) in enumerate((('#ecd0c2',1390,170),('#e0b7a6',1590,150),('#c9c3ab',1790,140),('#acb6a0',1990,110),('#93a089',2210,80))):
        p=[(x*k,(b-h_*math.sin(x*.0036+i*1.7+.4)-h_*.33*math.sin(x*.0102+i*2.6))*k) for x in range(0,W+1,6)]; d.polygon(p+[(W*k,H*k),(0,H*k)],fill=hx(c))
    # coniglietti sulle colline
    def bun(x,y,s,c,f=1):
        e=lambda a,b,u,v,col=c: d.ellipse(((x+f*a*s-u*s)*k,(y+b*s-v*s)*k,(x+f*a*s+u*s)*k,(y+b*s+v*s)*k),fill=col)
        e(0,0,38,28); e(34,-30,20,18); e(28,-62,6.5,22); e(42,-60,6.5,22); e(-36,2,11,11,hx('#f5ece1')); e(18,22,16,8); e(-18,24,18,7); e(41,-33,2.6,2.6,hx('#4a3a35'))
    bun(560,1510,1.5,hx('#c98f7e')); bun(1560,1840,1.9,hx('#f3e6da'),-1); bun(980,2075,1.3,hx('#d9a497'))
    im=im.resize((W,H),Image.LANCZOS); sv(im,'m_neonata')
# ---- quadri a pixel
def pxl(rows,K,u,pad):
    w=max(map(len,rows)); a=np.zeros((len(rows)+2*pad[1],w+2*pad[0],3),np.uint8); a[:]=K['.']
    for j,r in enumerate(rows):
        for i,c in enumerate(r): a[j+pad[1],i+pad[0]]=K.get(c,K['.'])
    return Image.fromarray(a).resize((a.shape[1]*u,a.shape[0]*u),Image.NEAREST)
def quadri():
    B=["...ww...ww....","...wpw..wpw...","...wpw..wpw...","...wpw..wpw...","...wwwwwwww...","..wwwwwwwwww..","..wwkwwwwkww..","..wwwwppwwww..","..wrwwwwwwrw..","...wwwwwwww...","...wwwwwwwww..","..wwwwwwwwwww.","..wwwwwwwwwwww","..wwwwwwwwwwww","..www.www.www."]
    sv(pxl(B,{'.':hx('#dcb5a8'),'w':(250,243,233),'p':hx('#d08a7e'),'r':hx('#e8b7aa'),'k':(58,44,42)},44,(5,4)),'a_coniglio')
    W,H=900,1200; im=Image.new('RGB',(W,H),CR); d=ImageDraw.Draw(im); u=34
    HR=[".rr...rr.","rwrr.rrrr","rwrrrrrrr","rrrrrrrrr",".rrrrrrr.","..rrrrr..","...rrr...","....r...."]
    for j,r in enumerate(HR):
        for i,c in enumerate(r):
            if c!='.': x=W/2-4.5*u+i*u; y=210+j*u; d.rectangle([x,y,x+u-1,y+u-1],fill={'r':hx('#cf7f72'),'w':(252,240,232)}[c])
    d.text((W/2,650),'LIVELLO 1',font=font(112),fill=IN,anchor='mm'); d.text((W/2,765),'nuova giocatrice',font=font(56,False),fill=RD,anchor='mm')
    for i in range(10): d.rectangle([150+i*61,880,150+i*61+50,924],fill=hx('#97a58c') if i<1 else hx('#e2d5c2'))
    d.text((150,975),'esperienza',font=font(32,False),fill=(120,108,96),anchor='lm'); sv(im,'a_livello1')
    # libretto ad alto contrasto: nei primi mesi si vedono soprattutto bianco e nero
    im=Image.new('RGB',(1600,440),(247,245,240)); d=ImageDraw.Draw(im); K=(22,21,20)
    for r in range(180,0,-36): d.ellipse((200-r,220-r,200+r,220+r),fill=K if (r//36)%2 else (247,245,240))
    for i in range(6): d.rectangle((420+i*62,30,450+i*62,410),fill=K)
    for i in range(5):
        for j in range(5):
            if (i+j)%2==0: d.rectangle((815+i*74,35+j*74,815+i*74+73,35+j*74+73),fill=K)
    d.ellipse((1250,70,1550,370),fill=K); [d.ellipse((1330+x-22,190-22,1330+x+22,190+22),fill=(247,245,240)) for x in (0,140)]; d.arc((1320,180,1480,320),20,160,fill=(247,245,240),width=16)
    for x in (400,800,1200): d.line((x,0,x,440),fill=(200,196,188),width=3)
    sv(im,'i_bn')
# ---- ricami: punto pieno, filo per filo
def lino(W,H,c=LN):
    y,x=np.mgrid[0:H,0:W]; n=rg.normal(0,1,(H,W)); w=np.sin(x*1.15)*.5+np.sin(y*1.15)*.5; lx=np.repeat(rg.normal(0,1,(1,W)),H,0); ly=np.repeat(rg.normal(0,1,(H,1)),W,1)
    a=np.array(c,np.float32)[None,None]+(w*5+n*3.5+lx*3+ly*3)[...,None]; return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def punti(im,P,ang,c,lw=3,step=2.6,cont=None):
    """riempie il poligono P con fili paralleli (angolo in gradi), ognuno di tono un po' diverso"""
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon([tuple(p) for p in P],fill=255); L=im.copy(); d=ImageDraw.Draw(L); cx=sum(p[0] for p in P)/len(P); cy=sum(p[1] for p in P)/len(P); R=max(math.dist(p,(cx,cy)) for p in P)*1.1; a=math.radians(ang); u=(math.cos(a),math.sin(a)); v=(-u[1],u[0]); t=-R
    sh=Image.new('L',im.size,0); ImageDraw.Draw(sh).polygon([(p[0]+4,p[1]+6) for p in P],fill=120); im.paste(Image.new('RGB',im.size,(120,100,84)),(0,0),sh.filter(ImageFilter.GaussianBlur(5)))
    L=im.copy(); d=ImageDraw.Draw(L)
    while t<R:
        q=rr.uniform(.80,1.13)*(1.0+.10*math.sin(t*.09)); d.line((cx+u[0]*-R+v[0]*t,cy+u[1]*-R+v[1]*t,cx+u[0]*R+v[0]*t,cy+u[1]*R+v[1]*t),fill=tuple(int(min(255,z*q)) for z in c),width=lw); t+=step
    im.paste(L,(0,0),m)
    if cont: corda(im,P+[P[0]],cont)
def corda(im,P,c,w=5):
    d=ImageDraw.Draw(im); o=[]
    for a,b in zip(P,P[1:]):
        n=max(1,int(math.dist(a,b)/7))
        for i in range(n): x,y=a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n; q=rr.uniform(.8,1.15); g=math.atan2(b[1]-a[1],b[0]-a[0])+.5; d.line((x-6*math.cos(g),y-6*math.sin(g),x+6*math.cos(g),y+6*math.sin(g)),fill=tuple(int(min(255,z*q)) for z in c),width=w)
def petalo(cx,cy,a,r0,r1,w,n=14):
    o=[]
    for i in range(n+1): t=i/n; r=r0+(r1-r0)*t; s=w*math.sin(math.pi*min(1,t**.8*.96+.04)); o.append((r,s))
    P=[(r,s) for r,s in o]+[(r,-s) for r,s in o[::-1]]; c,s_=math.cos(a),math.sin(a); return [(cx+x*c-y*s_,cy+x*s_+y*c) for x,y in P]
def fiore(im,cx,cy,R,A,B,C,n=13,cont=None):
    for i in range(n): a=2*math.pi*i/n+.12; punti(im,petalo(cx,cy,a,R*.25,R,R*.17),math.degrees(a)+62,A if i%3 else B,cont=cont)
    for i in range(n-3): a=2*math.pi*i/(n-3); punti(im,petalo(cx,cy,a,R*.12,R*.60,R*.13),math.degrees(a)+62,B if i%2 else A,cont=cont)
    circ=[(cx+R*.2*math.cos(t),cy+R*.2*math.sin(t)) for t in [2*math.pi*i/30 for i in range(30)]]; punti(im,circ,30,C); d=ImageDraw.Draw(im)
    for i in range(70): t=rr.uniform(0,6.28); r=R*.17*math.sqrt(rr.random()); x,y=cx+r*math.cos(t),cy+r*math.sin(t); d.ellipse((x-4,y-4,x+4,y+4),fill=tuple(int(z*rr.uniform(.7,1.4)) if z*1.4<255 else z for z in C))
def foglia(im,x,y,a,L,c,w=.3): punti(im,petalo(x,y,a,0,L,L*w*.6),math.degrees(a)+40,c,cont=tuple(int(z*.72) for z in c))
def ricami():
    # nel telaio della macchina (16x26 cm): peonia, ancora in lavorazione
    W,H=960,1560; im=lino(W,H); cx,cy=500,740
    for a,L in ((2.3,330),(2.75,300),(.75,320),(.35,290),(4.1,300),(5.35,290)): foglia(im,cx+190*math.cos(a),cy+190*math.sin(a),a,L*.8,SG)
    corda(im,[(cx,cy+250),(cx-20,cy+420),(cx-70,cy+560)],hx('#7f8f74'),6)
    fiore(im,cx,cy,285,hx('#cf8276'),hx('#e6b1a2'),hx('#dcb060'),cont=hx('#a9584c'))
    fiore(im,cx-190,cy+430,110,hx('#e6b1a2'),hx('#f0cdbf'),hx('#c98f4e'),10); d=ImageDraw.Draw(im)
    im.save(O+'r_telaio.png')
    S=900 # tondi per la parete
    im=lino(S,S,hx('#efe6d6')); c=S/2; V=[(c+300*math.sin(math.radians(60*i)),c-20-300*math.cos(math.radians(60*i))) for i in range(6)]; T=[(c+186*math.sin(math.radians(120*i)),c-20-186*math.cos(math.radians(120*i))) for i in range(3)]
    pal=[hx('#6e8794'),hx('#87a0ab'),hx('#9fb5bd'),hx('#5d7683')]
    punti(im,T,15,hx('#b8c8cc'))
    for i in range(3):
        punti(im,[T[i],T[(i+1)%3],V[(2*i+1)%6]],40+60*i,pal[i]); punti(im,[T[i],V[2*i],V[(2*i+1)%6]],100+50*i,pal[(i+1)%4]); punti(im,[T[i],V[2*i],V[(2*i-1)%6]],10+50*i,pal[(i+2)%4])
        for q in (V[2*i],V[(2*i+1)%6],V[(2*i-1)%6],T[(i+1)%3]): corda(im,[T[i],q],hx('#3d5058'))
    for i in range(6): corda(im,[V[i],V[(i+1)%6]],hx('#3d5058'))
    ImageDraw.Draw(im).text((c,c-6),'20',font=font(120),fill=hx('#3d5058'),anchor='mm')
    for a in (.5,1.0,2.15,2.65): foglia(im,c+250*math.cos(a),c+230*math.sin(a),a,130,SG)
    im.save(O+'r_d20.png')
    im=lino(S,S,hx('#efe6d6')); punti(im,[(c+150+118*math.cos(t),c-150+118*math.sin(t)) for t in [2*math.pi*i/40 for i in range(40)]],20,hx('#cf8276'))
    for i,(b,h_,k,q) in enumerate(((560,120,.011,'#c9b79a'),(640,90,.013,'#97a58c'),(730,60,.012,'#6f8270'))): P=[(x,b-h_*math.sin(x*k+i*2.2)) for x in range(60,S-59,10)]; punti(im,P+[(S-60,S),(60,S)],[70,110,85][i],hx(q),lw=4,step=3.2); corda(im,P,tuple(int(z*.75) for z in hx(q)))
    im.save(O+'r_monti.png')
    im=lino(S,S,hx('#efe6d6'))
    for a,L in ((2.6,210),(.5,210),(1.55,230),(3.9,180),(5.5,180)): foglia(im,c+130*math.cos(a),c+130*math.sin(a),a,L,SG)
    fiore(im,c,c-20,230,hx('#e0a08f'),hx('#efc9ba'),hx('#dcb060'),12,cont=hx('#b9705f')); im.save(O+'r_fiore.png')
# ---- schermo e pannello della Brother Innov-is NV880E
def macchina():
    k=2; W,H=1070*k,600*k; im=Image.new('RGB',(W,H),hx('#cdd9ee')); d=ImageDraw.Draw(im); T=(34,40,58)
    f=Image.open(O+'r_telaio.png').crop((150,390,850,1300)).resize((400*k,520*k)); d.rounded_rectangle((18*k,18*k,440*k,582*k),10*k,fill=(247,248,252)); im.paste(f,(29*k,40*k))
    d.rounded_rectangle((458*k,18*k,1052*k,140*k),10*k,fill=(247,248,252)); d.text((490*k,50*k),'12480 / 42027',font=font(40*k),fill=T,anchor='lm'); d.text((490*k,106*k),'28 min / 68 min',font=font(34*k,False),fill=T,anchor='lm'); d.text((1020*k,78*k),'2/6',font=font(52*k),fill=hx('#c24b43'),anchor='rm')
    for i,(n,t,c) in enumerate((('812 Rosa',24,'#cf8276'),('085 Cipria',7,'#e6b1a2'),('124 Oro',4,'#dcb060'),('804 Salvia',9,'#97a58c'))):
        y=(156+i*106)*k; d.rounded_rectangle((458*k,y,900*k,y+96*k),10*k,fill=(247,248,252) if i else hx('#fbe9e2')); d.rounded_rectangle((480*k,y+20*k,526*k,y+76*k),8*k,fill=hx(c),outline=T,width=2*k); d.text((548*k,y+48*k),n,font=font(36*k,False),fill=T,anchor='lm'); d.text((884*k,y+48*k),str(t)+"'",font=font(38*k),fill=T,anchor='rm')
        d.rounded_rectangle((914*k,y,1052*k,y+96*k),12*k,fill=hx('#e6eefb'),outline=hx('#8b9cc2'),width=3*k); cx,cy=983*k,y+48*k
        if i==0: d.text((cx,cy),'+ / −',font=font(38*k),fill=T,anchor='mm')
        elif i==1: [d.ellipse((cx-34*k,cy+q*k-12*k,cx-10*k,cy+q*k+12*k),outline=T,width=5*k) for q in (-16,16)]; d.line((cx-12*k,cy-12*k,cx+36*k,cy+18*k),fill=T,width=5*k); d.line((cx-12*k,cy+12*k,cx+36*k,cy-18*k),fill=T,width=5*k)
        elif i==2: d.rectangle((cx-28*k,cy-28*k,cx+28*k,cy+28*k),outline=T,width=5*k); d.line((cx-28*k,cy,cx+28*k,cy),fill=T,width=3*k); d.line((cx,cy-28*k,cx,cy+28*k),fill=T,width=3*k)
        else: d.polygon([(cx-22*k,cy-28*k),(cx-22*k,cy+28*k),(cx+30*k,cy)],fill=hx('#5d9a6a'))
    im.resize((W//k,H//k),Image.LANCZOS).save(O+'s_nv880.png')
    # pannello 168 x 176 mm, 8 px/mm
    k=2; W,H=1344*k,1408*k; im=Image.new('RGB',(W,H),hx('#eeedee')); d=ImageDraw.Draw(im); G=(88,86,92); L1=hx('#cfcdd2'); L2=hx('#b7b4bb')
    def flo(x,y,r,c,n=5):
        for i in range(n): a=2*math.pi*i/n+r; d.ellipse(((x+r*.62*math.cos(a)-r*.42)*k,(y+r*.62*math.sin(a)-r*.42)*k,(x+r*.62*math.cos(a)+r*.42)*k,(y+r*.62*math.sin(a)+r*.42)*k),fill=c)
        d.ellipse(((x-r*.24)*k,(y-r*.24)*k,(x+r*.24)*k,(y+r*.24)*k),fill=hx('#eeedee'))
    for i in range(70):
        y=rr.uniform(30,1380); lim=70+120*(abs(y-700)/700)**1.4; x=rr.uniform(18,lim+60); flo(x,y,rr.uniform(14,46),rr.choice((L1,L1,L2)),rr.choice((5,6,8)))
    for i in range(16): y=rr.uniform(20,1390); d.arc(((-60)*k,(y-90)*k,(150)*k,(y+90)*k),-70,60,fill=L1,width=4*k)
    d.text((700*k,118*k),'Innov-ís',font=font(92*k,False),fill=G,anchor='mm'); d.text((700*k,1322*k),'NV880E',font=font(40*k,False),fill=G,anchor='mm')
    d.rounded_rectangle((196*k,206*k,1266*k,826*k),16*k,fill=(52,52,58))
    def bt(x,y,w,h_): d.rounded_rectangle(((x-w/2)*k,(y-h_/2)*k,(x+w/2)*k,(y+h_/2)*k),34*k,fill=(248,247,248),outline=(120,118,124),width=5*k)
    for x,y,w in ((400,980,150),(640,980,150),(1010,980,340),(400,1160,150),(880,1160,150),(1120,1160,150)): bt(x,y,w,112)
    I=(60,60,66)
    d.polygon([(925*k,980*k),(975*k,948*k),(975*k,1012*k)],fill=I); d.polygon([(1095*k,980*k),(1045*k,948*k),(1045*k,1012*k)],fill=I)
    d.arc((370*k,955*k,436*k,1010*k),-90,90,fill=I,width=9*k); d.line((370*k,956*k,404*k,956*k),fill=I,width=9*k); d.polygon([(350*k,956*k),(376*k,934*k),(376*k,978*k)],fill=I)
    d.line((610*k,950*k,610*k,1000*k),fill=I,width=9*k); d.line((596*k,1004*k,646*k,1004*k),fill=I,width=9*k); d.arc((646*k,942*k,686*k,982*k),0,300,fill=I,width=7*k)
    d.ellipse((378*k,1132*k,422*k,1176*k),outline=I,width=7*k); d.line((400*k,1176*k,400*k,1196*k),fill=I,width=7*k)
    d.rectangle((856*k,1126*k,904*k,1194*k),outline=I,width=7*k); [d.line((868*k,y*k,892*k,y*k),fill=I,width=5*k) for y in (1146,1162,1178)]
    d.text((1096*k,1160*k),'?',font=font(64*k),fill=I,anchor='mm'); d.rectangle((1122*k,1140*k,1160*k,1156*k),fill=I); d.rectangle((1146*k,1156*k,1160*k,1184*k),fill=I); d.rectangle((1122*k,1178*k,1160*k,1188*k),fill=I)
    im.resize((W//k,H//k),Image.LANCZOS).save(O+'p_nv880.png')
# ---- schermo dell'iMac: il programma da ricamo con lo stesso disegno
def imac():
    W,H=2560,1440; t=np.linspace(0,1,W)[None,:,None]; u=np.linspace(0,1,H)[:,None,None]; a=np.array(hx('#f3b9b4'),np.float32)*(1-t*.6-u*.4)+np.array(hx('#d9657a'),np.float32)*(t*.6+u*.4); im=Image.fromarray(np.broadcast_to(a,(H,W,3)).astype(np.uint8)); d=ImageDraw.Draw(im)
    for i,c in enumerate(('#efa3a4','#e58b95','#d8748a','#c25a78')): d.polygon([(x,H*(.45+.14*i)-130*math.sin(x*.0021+i*1.3)-40*math.sin(x*.006+i)) for x in range(0,W+1,10)]+[(W,H),(0,H)],fill=hx(c))
    im=im.filter(ImageFilter.GaussianBlur(3)); d=ImageDraw.Draw(im); d.rectangle((0,0,W,44),fill=(250,236,234)); T=(58,44,48)
    x=40
    for s,b in (('Ricamo',True),('File',False),('Modifica',False),('Punti',False),('Colori',False),('Vista',False)): d.text((x,22),s,font=font(24,b),fill=T,anchor='lm'); x+=d.textlength(s,font=font(24,b))+38
    d.text((W-40,22),'gio 10:24',font=font(24,False),fill=T,anchor='rm')
    x0,y0,x1,y1=190,110,2370,1270; d.rounded_rectangle((x0,y0,x1,y1),26,fill=(252,248,245)); d.rounded_rectangle((x0,y0,x1,y0+70),26,fill=(244,234,230)); d.rectangle((x0,y0+40,x1,y0+70),fill=(244,234,230))
    for i,c in enumerate(('#ed6a5e','#f4bf4f','#61c554')): d.ellipse((x0+30+i*40,y0+22,x0+56+i*40,y0+48),fill=hx(c))
    d.text(((x0+x1)/2,y0+35),'peonia per la copertina.pes',font=font(28),fill=T,anchor='mm')
    cx0,cy0,cx1,cy1=x0+110,y0+90,1690,y1-24; d.rectangle((cx0,cy0,cx1,cy1),fill=(255,255,255))
    for i in range(cx0,cx1,40): d.line((i,cy0,i,cy1),fill=(238,230,226),width=2)
    for i in range(cy0,cy1,40): d.line((cx0,i,cx1,i),fill=(238,230,226),width=2)
    f=Image.open(O+'r_telaio.png'); f=f.resize((int(1000*f.width/f.height),1000),Image.LANCZOS); m=Image.new('L',f.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,f.width-1,f.height-1),130,fill=255); f=f.rotate(90,expand=True); m=m.rotate(90,expand=True); X=(cx0+cx1)//2-f.width//2; Y=(cy0+cy1)//2-f.height//2; im.paste(f,(X,Y),m); d=ImageDraw.Draw(im); d.rounded_rectangle((X-12,Y-12,X+f.width+12,Y+f.height+12),140,outline=(150,140,138),width=7)
    for i in range(9): d.rounded_rectangle((x0+24,y0+100+i*104,x0+92,y0+168+i*104),14,fill=(236,222,217) if i!=2 else hx('#d9657a')); d.ellipse((x0+44,y0+120+i*104,x0+72,y0+148+i*104),outline=T if i!=2 else (255,255,255),width=5)
    d.text((1730,y0+120),'Fili',font=font(36),fill=T,anchor='lm')
    for i,(n,c,q) in enumerate((('812 Rosa','#cf8276',9120),('085 Cipria','#e6b1a2',7340),('124 Oro','#dcb060',2210),('804 Salvia','#97a58c',11480),('Contorno','#a9584c',8300),('Stelo','#7f8f74',3577))): y=y0+165+i*84; d.rounded_rectangle((1730,y,2340,y+70),14,fill=(246,238,234)); d.rounded_rectangle((1746,y+12,1792,y+58),10,fill=hx(c)); d.text((1814,y+35),n,font=font(28,False),fill=T,anchor='lm'); d.text((2320,y+35),f'{q} punti',font=font(24,False),fill=(140,120,120),anchor='rm')
    d.text((1730,y0+720),'Telaio 260 × 160 mm',font=font(28,False),fill=T,anchor='lm'); d.text((1730,y0+770),'42 027 punti, 68 minuti',font=font(28,False),fill=T,anchor='lm'); d.rounded_rectangle((1730,y0+840,2340,y0+930),20,fill=hx('#d9657a')); d.text((2035,y0+885),'Invia alla macchina',font=font(34),fill=(255,255,255),anchor='mm')
    d.rounded_rectangle((880,1310,1680,1420),30,fill=(250,226,224)); [d.rounded_rectangle((905+i*96,1326,983+i*96,1404),20,fill=hx(c)) for i,c in enumerate(('#7f9fb6','#dcb060','#97a58c','#cf8276','#f7f3ee','#5e6b86','#b98a6a','#e6b1a2'))]
    im.save(O+'s_imac.png')
if __name__=='__main__':
    murale(); quadri(); ricami(); macchina(); imac(); print('ok')

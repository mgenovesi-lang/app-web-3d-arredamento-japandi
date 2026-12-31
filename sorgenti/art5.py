"""grafica per la cameretta a 3 e 6 anni e per gli oggetti kawaii (personaggi originali)"""
exec(open('art4.py').read().split('# ---- ricami')[0].replace("O=_S+'art/'","O=_S+'art/'"))
K0=(58,44,42)
def faccina(d,x,y,s,m='w',c=K0,g='#e8a79b',gap=1.0):
    """occhi, guance e bocca; s = distanza fra gli occhi / 2"""
    r=s*.26
    for q in (-1,1):
        X=x+q*s*gap
        if m=='dorme': d.arc((X-r*1.5,y-r*1.6,X+r*1.5,y+r*1.1),20,160,fill=c,width=max(2,int(s*.13)))
        else: d.ellipse((X-r,y-r*1.15,X+r,y+r*1.15),fill=c); d.ellipse((X-r*.55,y-r*.8,X+r*.05,y-r*.2),fill=(255,255,255))
        X=x+q*s*(gap+.62); d.ellipse((X-s*.30,y+s*.30,X+s*.30,y+s*.66),fill=hx(g))
    w=max(2,int(s*.13)); yy=y+s*.30
    if m in 'w dorme': [d.arc((x+q*s*.20-s*.20,yy-s*.18,x+q*s*.20+s*.20,yy+s*.20),0,180,fill=c,width=w) for q in (-1,1)]
    elif m=='o': d.ellipse((x-s*.14,yy-s*.02,x+s*.14,yy+s*.30),fill=c)
    else: d.arc((x-s*.34,yy-s*.34,x+s*.34,yy+s*.26),20,160,fill=c,width=w)
def livello(n,sub,barre,nome,cuori):
    W,H=900,1200; im=Image.new('RGB',(W,H),CR); d=ImageDraw.Draw(im); HR=[".rr...rr.","rwrr.rrrr","rwrrrrrrr","rrrrrrrrr",".rrrrrrr.","..rrrrr..","...rrr...","....r...."]; u=34 if cuori==1 else 20
    for k in range(cuori):
        cx=W/2+(k-(cuori-1)/2)*(11*u)
        for j,r in enumerate(HR):
            for i,c in enumerate(r):
                if c!='.': x=cx-4.5*u+i*u; y=(210 if cuori==1 else 290)+j*u; d.rectangle([x,y,x+u-1,y+u-1],fill={'r':hx('#cf7f72'),'w':(252,240,232)}[c])
    d.text((W/2,650),f'LIVELLO {n}',font=font(112),fill=IN,anchor='mm'); d.text((W/2,765),sub,font=font(56,False),fill=RD,anchor='mm')
    for i in range(10): d.rectangle([150+i*61,880,150+i*61+50,924],fill=hx('#97a58c') if i<barre else hx('#e2d5c2'))
    d.text((150,975),'esperienza',font=font(32,False),fill=(120,108,96),anchor='lm'); sv(im,nome)
def metro(fino,nome):
    """misura-altezza da 40 a 140 cm: torre di animaletti; gli anni gia' compiuti sono segnati"""
    W,H=520,2600; im=Image.new('RGB',(W*2,H*2),CR); d=ImageDraw.Draw(im); Y=lambda cm:(H-(cm-40)/100*H)*2; f1=font(40); f2=font(64)
    for cm in range(41,140):
        L=150 if cm%10==0 else 90 if cm%5==0 else 50; d.line((0,Y(cm),L,Y(cm)),fill=IN,width=8 if cm%10==0 else 5)
        if cm%10==0: d.text((170,Y(cm)),str(cm),font=f1,fill=(120,108,96),anchor='lm')
    y=H*2-10
    for w,h_,c,e,m in ((620,560,'#b9977a','orso','w'),(560,500,'#a9b59d','rana','u'),(500,450,'#f6efe4','coniglio','w'),(430,400,'#e6b1a2','gatto','dorme'),(360,340,'#dcb878','orso','w'),(300,280,'#8fa6ae','gatto','u'),(240,230,'#efd9a0','pulcino','o')):
        cx=690; x0,x1=cx-w/2,cx+w/2; k=hx(c); q=h_*.62; ow=w*.16
        if e=='orso': [d.ellipse((cx+s*w*.34-ow,y-h_-ow*.55,cx+s*w*.34+ow,y-h_+ow*1.45),fill=k) for s in (-1,1)]
        if e=='gatto': [d.polygon([(cx+s*w*.14,y-h_*.95),(cx+s*w*.42,y-h_*1.24),(cx+s*w*.47,y-h_*.72)],fill=k) for s in (-1,1)]
        if e=='coniglio': [d.ellipse((cx+s*w*.18-w*.07,y-h_*1.42,cx+s*w*.18+w*.07,y-h_*.8),fill=k) for s in (-1,1)]
        if e=='rana': [d.ellipse((cx+s*w*.27-ow*.8,y-h_-ow*.7,cx+s*w*.27+ow*.8,y-h_+ow),fill=k) for s in (-1,1)]
        if e=='pulcino': d.ellipse((cx-14,y-h_-40,cx+14,y-h_+20),fill=k)
        d.rounded_rectangle((x0,y-h_,x1,y),radius=int(min(w,h_)*.46),fill=k); faccina(d,cx,y-h_*.56,w*.17,m); y-=h_*.94 if e!='coniglio' else h_*.96
    for a,cm in ((1,75),(2,87),(3,96),(4,103),(5,110),(6,116)):
        if a<=fino: yy=Y(cm); d.line((330,yy,1000,yy),fill=hx('#b9705f'),width=10); d.rounded_rectangle((780,yy-86,1010,yy-14),radius=30,fill=hx('#b9705f')); d.text((895,yy-50),f'{a} ann{"o" if a==1 else "i"}',font=font(44),fill=(255,248,240),anchor='mm')
    sv(im.resize((W,H),Image.LANCZOS),nome)
def sushi():
    W,H=2400,1760; im=Image.new('RGB',(W,H),hx('#f0e2d2')); d=ImageDraw.Draw(im); B=(252,248,240); N=(52,60,56)
    def ombra(x,y,w): d.ellipse((x-w,y-22,x+w,y+30),fill=hx('#e2d0bb'))
    # onigiri
    x,y=470,760; ombra(x,y+8,250); q=[(x,y-350),(x+200,y-75),(x-200,y-75)]; d.polygon(q,fill=B); d.line(q+q[:2],fill=B,width=150); [d.ellipse((u-75,v-75,u+75,v+75),fill=B) for u,v in q]
    d.rounded_rectangle((x-100,y-140,x+100,y+2),radius=16,fill=N); faccina(d,x,y-225,66)
    # nigiri al salmone
    x,y=1200,760; ombra(x,y+8,330); d.rounded_rectangle((x-300,y-190,x+300,y),radius=90,fill=B); d.pieslice((x-345,y-390,x+345,y+20),180,360,fill=hx('#e79a78')); d.rounded_rectangle((x-345,y-215,x+345,y-140),radius=36,fill=hx('#e79a78')); [d.arc((x-300+i*130,y-370,x-120+i*130,y-120),200,280,fill=hx('#f6cdb6'),width=14) for i in range(4)]; faccina(d,x,y-95,66,'u')
    # maki
    x,y=1920,760; ombra(x,y+8,230); d.rounded_rectangle((x-215,y-370,x+215,y),radius=110,fill=N); d.ellipse((x-190,y-355,x+190,y-15),fill=B); d.ellipse((x-60,y-320,x+60,y-215),fill=hx('#dc8f7f')); faccina(d,x,y-140,62,'dorme')
    # te' con le perle
    x,y=520,1500; ombra(x,y+8,170); d.polygon([(x-185,y-430),(x+185,y-430),(x+140,y),(x-140,y)],fill=hx('#d9b592')); [d.ellipse((x+a-22,y-b-22,x+a+22,y-b+22),fill=hx('#5b4035')) for a,b in ((-90,40),(-40,34),(10,40),(62,36),(105,50),(-66,86),(-14,82),(40,86),(86,96),(-110,92))]; d.rounded_rectangle((x-205,y-470,x+205,y-415),radius=24,fill=B); d.line((x+40,y-690,x+10,y-440),fill=hx('#cf8276'),width=34); faccina(d,x,y-250,70)
    # mochi di tre colori
    x,y=1200,1500; ombra(x,y+8,400); [ (d.pieslice((x+q-190,y-250,x+q+190,y+140),180,360,fill=hx(c)),d.rounded_rectangle((x+q-190,y-62,x+q+190,y),radius=44,fill=hx(c)),faccina(d,x+q,y-105,48,m)) for q,c,m in ((-275,'#e6b1a2','dorme'),(275,'#a9b59d','u'),(0,'#f8f1e6','w'))]
    # ramen
    x,y=1920,1500; ombra(x,y+8,230); d.pieslice((x-300,y-560,x+300,y+10),0,180,fill=hx('#b9705f')); d.rectangle((x-300,y-300,x+300,y-268),fill=hx('#a35f50')); d.ellipse((x-270,y-345,x+270,y-240),fill=hx('#ecc98c')); d.ellipse((x-190,y-350,x-40,y-270),fill=B); d.ellipse((x-140,y-330,x-90,y-292),fill=hx('#e6a54e')); d.ellipse((x+40,y-346,x+190,y-268),fill=(250,240,236)); d.arc((x+80,y-330,x+150,y-284),0,300,fill=hx('#d98a80'),width=12); [d.line((x+a,y-560,x+a-120,y-300),fill=hx('#9a744f'),width=16) for a in (250,300)]; faccina(d,x,y-160,72,'u')
    d.text((W/2,1650),'itadakimasu!',font=font(84),fill=RD,anchor='mm'); sv(im.resize((W//2,H//2),Image.LANCZOS),'k_sushi')
def gatti():
    """parata di gatti a pixel"""
    G=["ww.....ww","www...www","wwwwwwwww","wwwwwwwww","wwkwwwkww","wrwwpwwrw",".wwwwwww."]; W,H=47,34; a=np.zeros((H,W,3),np.uint8); a[:]=hx('#e9dfcf'); C=['#d9a497','#97a58c','#dcb878','#8fa6ae','#f8f1e6','#b9977a','#6e6660','#e6b1a2','#a9b59d','#c98f7e','#f0d9a8','#8b7d74']
    for n in range(12):
        x0,y0=3+(n%4)*11,3+(n//4)*10
        for j,r in enumerate(G):
            for i,c in enumerate(r):
                if c!='.': a[y0+j,x0+i]={'w':hx(C[n]),'k':K0,'p':hx('#9c5a50'),'r':hx('#eebcae')}[c]
    sv(Image.fromarray(a).resize((W*26,H*26),Image.NEAREST),'k_gatti')
def disegno():
    """disegno a pastello di una bambina: la casa, il gatto, il razzo"""
    W,H=1400,1000; im=Image.new('RGB',(W,H),(250,247,240)); d=ImageDraw.Draw(im); q=random.Random(5)
    def tr(P,c,w=11):
        for k in range(2): d.line([(x+q.uniform(-4,4),y+q.uniform(-4,4)) for x,y in P],fill=hx(c),width=w,joint='curve')
    def sc(P,c,st=17):
        m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(P,fill=255); L=im.copy(); e=ImageDraw.Draw(L)
        for t in range(-H,W,st): e.line((t+q.uniform(-3,3),H,t+H+q.uniform(-3,3),0),fill=hx(c),width=9)
        im.paste(L,(0,0),m)
    sc([(330,520),(700,520),(700,850),(330,850)],'#ecc98c'); tr([(330,520),(700,520),(700,850),(330,850),(330,520)],'#8a5a34'); sc([(290,520),(515,300),(740,520)],'#cf7f72'); tr([(290,520),(515,300),(740,520),(290,520)],'#a9584c'); sc([(480,680),(570,680),(570,850),(480,850)],'#8fa6ae'); tr([(480,850),(480,680),(570,680),(570,850)],'#3c5a72')
    tr([(40,860)]+[(x,860-14*math.sin(x*.03)) for x in range(60,1360,20)],'#7f9a6a',16); sc([(980,420),(1080,420),(1080,700),(980,700)],'#e6e0d6'); tr([(980,420),(1030,280),(1080,420),(1080,700),(980,700),(980,420)],'#6e6660'); tr([(980,640),(920,740),(980,710)],'#b4532f'); tr([(1080,640),(1140,740),(1080,710)],'#b4532f'); [tr([(1000+i*22,720),(990+i*24,790+q.uniform(-10,30))],'#e39a3c') for i in range(4)]
    cx,cy=850,790; d.ellipse((cx-62,cy-50,cx+62,cy+60),outline=hx('#5d5148'),width=11); tr([(cx-56,cy-24),(cx-52,cy-96),(cx-14,cy-50)],'#5d5148'); tr([(cx+56,cy-24),(cx+52,cy-96),(cx+14,cy-50)],'#5d5148'); faccina(d,cx,cy-4,26)
    d.ellipse((1150,90,1290,230),outline=hx('#e3ab3c'),width=13); [tr([(1220+92*math.cos(a),160+92*math.sin(a)),(1220+130*math.cos(a),160+130*math.sin(a))],'#e3ab3c') for a in [math.pi*i/5 for i in range(10)]]
    for x,y in ((140,140),(260,230),(420,120),(760,150),(900,230)): star(d,x,y,30,hx('#dcb060'),5,.42)
    sv(im,'i_disegno')
if __name__=='__main__':
    livello(3,'esploratrice',3,'a_livello3',2); livello(6,'maga apprendista',6,'a_livello6',3); metro(3,'k_metro3'); metro(6,'k_metro6'); sushi(); gatti(); disegno()

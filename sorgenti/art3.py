exec(open('art2.py').read().split('# Lorenz')[0])
import random
IN=(38,36,33); CR=(241,233,217); RU=(180,83,47); SG=(141,152,127); BL=(60,90,114); YE=(217,178,106); PK=(214,150,120)
def px(rows,K,u,pad): 
    w=max(map(len,rows)); a=np.zeros((len(rows)+2*pad[1],w+2*pad[0],3),np.uint8); a[:]=K['.']
    for j,r in enumerate(rows):
        for i,c in enumerate(r): a[j+pad[1],i+pad[0]]=K.get(c,K['.'])
    return Image.fromarray(a).resize((a.shape[1]*u,a.shape[0]*u),Image.NEAREST)
# dinosauro a pixel
D=["..............gggggg.","..............gggggggg".replace(' ',''),".............ggwkgggg.",".............gggggggg.",".............gggggggg.",".............gggg.....","r............ggggggg..","gr..........ggggg.....","ggr........ggggggg....","gggr..r..rgggyyg.g....",".gggrgggrggggyyg......","..gggggggggggyyg......","...ggggggggggyg.......","....gggggggggg........",".....ggg..ggg.........",".....gg....gg.........",".....g.....g..........",".....gg....gg........."]
sv(px(D,{'.':CR,'g':(104,126,96),'r':RU,'y':(214,203,160),'w':(255,250,240),'k':IN},36,(5,6)),'a_dino')
# come ti senti oggi?
W,H=1400,1000; im=Image.new('RGB',(W,H),CR); d=ImageDraw.Draw(im); d.text((W/2,92),'COME TI SENTI OGGI?',font=font(58),fill=IN,anchor='mm')
F=dict(
 Felice=(YE,["..k....k..","..k....k..","..........","..........",".k......k.","..k....k..","...kkkk..."]),
 Triste=((122,152,172),["..k....k..","..k....k..","..b.......","..b.......","...kkkk...","..k....k..",".k......k."]),
 Arrabbiato=((203,104,72),[".kk....kk.","..kk..kk..","..k....k..","..........","..kkkkkk..",".k......k.",".........."]),
 Spaventato=((168,150,184),["..ww..ww..","..wk..wk..","..........","..........",".k.kk.kk..","..k..k..k.",".........."]),
 Sorpreso=((226,160,132),[".kk....kk.","..........","..k....k..","..k....k..","....kk....","...k..k...","....kk...."]),
 Calmo=((150,170,140),["..........",".k.k..k.k.","..k....k..","..........","..k....k..","...kkkk...",".........."]))
u=23
for n,(k,(c,rows)) in enumerate(F.items()):
    cx=270+430*(n%3); cy=315+385*(n//3); 
    for j in range(12):
        for i in range(14):
            if (i in(0,13) and j in(0,1,10,11)) or (j in(0,11) and i in(1,12)): continue
            x0=cx-7*u+i*u; y0=cy-6*u+j*u; d.rectangle([x0,y0,x0+u-1,y0+u-1],fill=c)
    for j,r in enumerate(rows):
        for i,q in enumerate(r):
            if q!='.': x0=cx-5*u+i*u; y0=cy-3.5*u+j*u; d.rectangle([x0,y0,x0+u-1,y0+u-1],fill={'k':IN,'w':(255,252,245),'b':(60,96,130)}[q])
    d.text((cx,cy+6*u+36),k,font=font(36,False),fill=IN,anchor='mm')
sv(im,'a_emo')
# lavagna con disegni a gessetto
W,H=1800,1300; rg=np.random.default_rng(3); rr=random.Random(4); im=Image.new('RGB',(W,H),(62,80,68)); d=ImageDraw.Draw(im)
hz=Image.fromarray((rg.random((13,18))*255).astype(np.uint8)).resize((W,H),Image.BICUBIC); im=Image.blend(im,Image.merge('RGB',[hz]*3),.05); L=Image.new('L',(W,H),0)
cols=[]
def ch(pts,c,w=9,cl=False):
    global im
    m=Image.new('L',(W,H),0); q=ImageDraw.Draw(m); P=pts+[pts[0]] if cl else pts; o=[]
    for a,b in zip(P,P[1:]):
        n=max(2,int(math.dist(a,b)/18)); o+=[(a[0]+(b[0]-a[0])*t/n+rr.uniform(-2.2,2.2),a[1]+(b[1]-a[1])*t/n+rr.uniform(-2.2,2.2)) for t in range(n)]
    o.append(P[-1]); q.line(o,fill=235,width=w,joint='curve'); a=np.array(m).astype(float)*(rg.random((H,W))*.75+.4); m=Image.fromarray(np.clip(a,0,235).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)); im.paste(Image.new('RGB',(W,H),c),(0,0),m)
circ=lambda x,y,r,n=26,a0=0,a1=360:[(x+r*math.cos(math.radians(a0+(a1-a0)*i/n)),y+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
w_,y_,r_,b_,g_=(240,236,226),(240,214,130),(232,140,110),(150,190,214),(170,204,150)
ch([(120,1130),(1680,1118)],g_,10); [ch([(x,1130),(x+rr.uniform(-14,14),1095)],g_,6) for x in range(140,1680,46)]
ch([(260,1120),(260,800),(620,800),(620,1120)],w_); ch([(220,810),(440,590),(660,810)],r_,11); ch([(400,1120),(400,950),(490,950),(490,1120)],b_); ch([(300,860),(370,860),(370,930),(300,930)],y_,8,True); ch([(335,860),(335,930)],y_,6); ch([(300,895),(370,895)],y_,6)
ch(circ(1530,220,92),y_,11); [ch([(1530+118*math.cos(a),220+118*math.sin(a)),(1530+175*math.cos(a),220+175*math.sin(a))],y_,9) for a in [math.pi*i/6 for i in range(12)]]
def man(x,h_,c,dress=False):
    y=1115; ch(circ(x,y-h_,h_*.17,18),c,8); ch([(x,y-h_*.83),(x,y-h_*.36)],c,8); ch([(x-h_*.2,y-h_*.55),(x,y-h_*.72),(x+h_*.2,y-h_*.55)],c,8); ch([(x-h_*.13,y),(x,y-h_*.36),(x+h_*.13,y)],c,8)
    ch(circ(x,y-h_*1.0,h_*.08,8,20,160),c,5)
    if dress: ch([(x,y-h_*.78),(x-h_*.17,y-h_*.3),(x+h_*.17,y-h_*.3)],c,7,True)
man(830,330,b_); man(1000,310,r_,True); man(1130,200,y_); 
ch([(1330,1000),(1330,700),(1400,560),(1470,700),(1470,1000)],w_,9,True); ch(circ(1400,770,36),b_,9); ch([(1330,900),(1260,1010),(1330,1000)],r_,9); ch([(1470,900),(1540,1010),(1470,1000)],r_,9); [ch([(1360+i*40,1010),(1352+i*44,1075)],y_,10) for i in range(3)]
for x,y in ((180,190),(420,130),(720,260),(1010,170),(1220,330),(560,420),(1650,560)): s=26; ch([(x+s*(1 if i%2==0 else .42)*math.sin(math.pi*i/5),y-s*(1 if i%2==0 else .42)*math.cos(math.pi*i/5)) for i in range(10)],y_,6,True)
im.save(O+'a_chalk.png'); print('a_chalk',im.size)

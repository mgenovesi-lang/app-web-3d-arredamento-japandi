from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np, math, random, glob
from percorsi import S as _S; O=_S+'art/'; R=random.Random(3)
C=dict(cream='#efe6d6',ink='#262b36',rust='#b4532f',sage='#8d987f',clay='#c89b7b',sand='#dcc9ab',night='#1c2433',blue='#3c5a72',lb='#86a3ab',wood='#8a6a4c')
def h(c): c=c.lstrip('#'); return tuple(int(c[i:i+2],16) for i in(0,2,4))
C={k:h(v) for k,v in C.items()}
def _f(n): return glob.glob('/usr/**/'+n,recursive=True)[0]
F1,F2,F3=_f('Inter-Bold.otf'),_f('Inter-Regular.otf'),_f('DejaVuSansMono.ttf')
def font(sz,bold=True,mono=False): return ImageFont.truetype(F3 if mono else F1 if bold else F2,sz)
def grain(im,a=6,seed=0):
    r=np.random.default_rng(seed); x=np.asarray(im.convert('RGB')).astype(float); n=r.normal(0,a,x.shape[:2])[...,None]; return Image.fromarray(np.clip(x+n,0,255).astype('uint8'))
def pix(w,hh,f,k=1000):
    im=Image.new('RGB',(w,hh)); p=im.load()
    for y in range(hh):
        for x in range(w): p[x,y]=tuple(int(v) for v in f(x,y))
    s=max(1,k//w); return im.resize((w*s,hh*s),Image.NEAREST)
def mix(a,b,t): return tuple(a[i]+(b[i]-a[i])*t for i in range(3))
# 1 pixel wave
def wave(W=84,H=112):
    im=Image.new('RGB',(W,H),C['cream']); d=ImageDraw.Draw(im)
    d.ellipse((46,12,70,36),fill=C['rust'])
    p=im.load()
    for y in range(H):
        for x in range(W):
            crest=58+10*math.sin(x*.075+2.2)+ (18*math.exp(-((x-22)/15)**2))*-1.6
            if y>crest:
                t=y-crest; band=int((t+3*math.sin(x*.22+y*.1))/5)
                p[x,y]=[C['cream'],C['lb'],C['blue'],C['ink'],C['blue'],C['ink'],C['blue'],C['ink'],C['ink'],C['blue'],C['ink'],C['ink'],C['ink'],C['ink'],C['ink'],C['ink'],C['ink']][min(band,16)]
    # curl
    for k in range(150):
        a=k/150*4.3-2.6; r=15-k*.055; cx,cy=33,34
        x,y=cx+r*math.cos(a),cy+r*math.sin(a)*.9
        for q,c in ((0,C['cream']),(2,C['lb']),(4,C['blue']),(6,C['ink'])):
            xx,yy=int(cx+(r-q)*math.cos(a)),int(cy+(r-q)*.9*math.sin(a))
            if 0<=xx<W and 0<=yy<H: d.rectangle((xx,yy,xx+1,yy+1),fill=c)
    for k in range(60):
        x,y=R.randint(38,64),R.randint(26,56); d.point((x,y),C['cream'] if R.random()<.5 else C['lb'])
    for x in range(W):
        for y in range(H-6,H): p[x,y]=C['ink']
    return im.resize((W*14,H*14),Image.NEAREST)
wave().save(O+'a_wave.png')
# 2 D20 blueprint
im=Image.new('RGB',(1200,1600),C['blue']); im=Image.new('RGB',(1200,1600),h('#2c4456')); d=ImageDraw.Draw(im)
for i in range(0,1600,40):
    c=h('#355064') if i%200 else h('#45647a')
    d.line((0,i,1200,i),fill=c); d.line((i,0,i,1600),fill=c)
cx,cy,r=600,700,400; L=h('#e9e0cf')
hexa=[(cx+r*math.sin(math.radians(60*i)),cy-r*math.cos(math.radians(60*i))) for i in range(6)]
tri=[(cx+r*.62*math.sin(math.radians(120*i)),cy-r*.62*math.cos(math.radians(120*i))) for i in range(3)]
w=5
for i in range(6): d.line((hexa[i],hexa[(i+1)%6]),fill=L,width=w+2)
for i in range(3):
    d.line((tri[i],tri[(i+1)%3]),fill=L,width=w)
    for j in (2*i-1,2*i,2*i+1): d.line((tri[i],hexa[j%6]),fill=L,width=w)
f=font(190); d.text((cx,cy+20),'20',font=f,fill=L,anchor='mm')
d.ellipse((cx-r-40,cy-r-40,cx+r+40,cy+r+40),outline=h('#7f9aab'),width=2); d.line((cx-r-90,cy,cx+r+90,cy),fill=h('#7f9aab'),width=1); d.line((cx,cy-r-90,cx,cy+r+90),fill=h('#7f9aab'),width=1)
d.text((90,1330),'ICOSAEDRO',font=font(58),fill=L); d.text((90,1410),'tav. 20 · facce 20 · spigoli 30 · vertici 12',font=font(30,False),fill=h('#a9bccb')); grain(im,4).save(O+'a_d20.png')
# 3 moons
im=Image.new('RGB',(1600,800),C['sand']); d=ImageDraw.Draw(im); n=7
for i in range(n):
    x=140+i*220; y=400; r=80; yy,xx=np.mgrid[-r:r+1:8,-r:r+1:8]; ph=(i-3)/3
    for a,b in zip(yy.ravel(),xx.ravel()):
        if a*a+b*b<r*r:
            lim=math.sqrt(r*r-a*a)*(1-2*abs(ph)); lit=(b<lim) if ph<=0 and False else (b*(1 if ph>0 else -1)<lim)
            d.rectangle((x+b-4,y+a-4,x+b+3,y+a+3),fill=C['cream'] if lit else C['ink'])
grain(im,5).save(O+'a_moon.png')
# 4 enso
im=Image.new('RGB',(1200,1200),C['cream']); a=np.asarray(im).astype(float).copy(); yy,xx=np.mgrid[0:1200,0:1200]; ang=np.arctan2(yy-600,xx-600); rr=np.hypot(yy-600,xx-600); rg=np.random.default_rng(1)
t=((ang+math.pi*1.62)%(2*math.pi))/(2*math.pi); wd=70*(1-.55*t); nz=np.interp((rr*1.0)%1200,np.arange(1200),rg.normal(0,1,1200)); ink=(np.abs(rr-390-12*np.sin(ang*2))<wd)&(t<.93)&~((nz>1.25-1.6*t)&(t>.3)&(np.abs(nz)>.1))
a[ink]=C['ink']; im=Image.fromarray(a.astype('uint8')).filter(ImageFilter.GaussianBlur(1.6)); d=ImageDraw.Draw(im); d.rectangle((930,930,1010,1010),fill=C['rust'])
k=['01110','11111','10101','11111','01010']; [d.rectangle((945+x*10,945+y*10,954+x*10,954+y*10),fill=C['cream']) for y,r_ in enumerate(k) for x,v in enumerate(r_) if v=='1']
grain(im,4).save(O+'a_enso.png')
# 5 konami
im=Image.new('RGB',(700,1500),C['cream']); d=ImageDraw.Draw(im); seq='UUDDLRLR'
def arrow(cx,cy,s,di,c):
    g=['0001000','0011100','0111110','1111111','0011100','0011100','0011100']
    A=np.array([[int(v) for v in r_] for r_ in g]); A=np.rot90(A,{'U':0,'L':1,'D':2,'R':3}[di]); 
    for y in range(7):
        for x in range(7):
            if A[y,x]: d.rectangle((cx+(x-3.5)*s,cy+(y-3.5)*s,cx+(x-2.5)*s-1,cy+(y-2.5)*s-1),fill=c)
for i,q in enumerate(seq): arrow(250 if i%2==0 else 450,170+(i//2)*230,20,q,C['ink'])
for x,c in ((250,'B'),(450,'A')):
    d.ellipse((x-80,1090-80,x+80,1090+80),fill=C['rust']); d.text((x,1090),c,font=font(100),fill=C['cream'],anchor='mm')
d.text((350,1350),'+30 vite',font=font(56),fill=C['ink'],anchor='mm'); grain(im,4).save(O+'a_konami.png')
# 6 mountains
def mtn(W=1600,H=1100,pal=('#e7dcc8','#d9c3a4','#c29b7c','#97a08a','#6c7a6c','#3f4d4b'),sun='#b4532f',seed=2):
    im=Image.new('RGB',(W,H),h(pal[0])); d=ImageDraw.Draw(im); rg=np.random.default_rng(seed); d.ellipse((W*.62,H*.16,W*.62+H*.24,H*.40),fill=h(sun))
    for i,c in enumerate(pal[1:]):
        b=H*(.42+.12*i); ph=rg.uniform(0,9,4); p=[(x,b-90*math.sin(x/W*3+ph[0])-46*math.sin(x/W*8+ph[1])-16*math.sin(x/W*21+ph[2])) for x in range(0,W+1,6)]; d.polygon(p+[(W,H),(0,H)],fill=h(c))
    return grain(im,6)
mtn().save(O+'a_mtn.png'); mtn(1100,1500,('#efe6d6','#dcc9ab','#c89b7b','#a8694a','#5d4338','#2a2524'),'#e9b872',8).save(O+'a_mtn2.png')
# 7 star map
im=Image.new('RGB',(1200,1600),C['night']); d=ImageDraw.Draw(im); L=h('#d9cdb6')
for r in (480,360,240,120): d.ellipse((600-r,680-r,600+r,680+r),outline=h('#4c5a72') if r<480 else L,width=2 if r<480 else 4)
for i in range(12): a_=math.radians(i*30); d.line((600,680,600+480*math.cos(a_),680+480*math.sin(a_)),fill=h('#33405a'),width=2)
S=[]
while len(S)<260:
    x,y=R.uniform(-470,470),R.uniform(-470,470)
    if x*x+y*y<470**2: S.append((600+x,680+y,R.choice([1,1,2,2,3,5])))
for x,y,s in S: d.ellipse((x-s,y-s,x+s,y+s),fill=L)
big=[s for s in S if s[2]>=5]
for i in range(0,len(big)-1):
    j=min((k for k in range(len(big)) if k!=i),key=lambda k:math.dist(big[i][:2],big[k][:2])+ (0 if k>i else 60)); d.line((big[i][:2],big[j][:2]),fill=h('#8d99ad'),width=2)
d.text((600,1330),'NON SMARRIRTI, ESPLORA',font=font(46),fill=L,anchor='mm'); d.text((600,1400),'carta del cielo d’inverno, 45° N',font=font(30,False),fill=h('#8d99ad'),anchor='mm'); im.save(O+'a_star.png')
# 8 pad blueprint
im=Image.new('RGB',(1600,1100),C['cream']); d=ImageDraw.Draw(im); K=C['ink']
d.rounded_rectangle((250,300,1350,760),230,outline=K,width=7); d.rounded_rectangle((280,330,1320,730),200,outline=C['clay'],width=2)
d.rectangle((420,505,600,565),outline=K,width=6); d.rectangle((480,445,540,625),outline=K,width=6)
for x,y,c in ((1160,470,C['rust']),(1160,610,C['sage']),(1080,540,C['blue']),(1240,540,C['clay'])): d.ellipse((x-42,y-42,x+42,y+42),fill=c,outline=K,width=5)
for x in (740,840): d.rounded_rectangle((x,545,x+75,575),14,outline=K,width=5)
for x0,y0,x1,y1,t in ((510,430,420,200,'croce direzionale'),(1160,420,1200,200,'azioni'),(790,590,790,900,'select / start')):
    d.line((x0,y0,x1,y1),fill=C['rust'],width=3); d.text((x1,y1+(-30 if y1<y0 else 30)),t,font=font(34,False),fill=K,anchor='mm')
grain(im,4).save(O+'a_pad.png')
# 9 fuji + torii pixel
def fuji(W=96,H=72):
    im=Image.new('RGB',(W,H)); p=im.load()
    for y in range(H):
        for x in range(W): 
            t=y/H; q=int(t*7)/7; p[x,y]=tuple(int(v) for v in mix(h('#e9c9a4'),h('#c97b5a'),q))
    d=ImageDraw.Draw(im); d.ellipse((58,10,74,26),fill=h('#f6ead2'))
    d.polygon([(8,52),(40,18),(48,18),(82,52)],fill=h('#4a5568')); d.polygon([(34,25),(40,18),(48,18),(54,25),(50,28),(47,24),(43,30),(39,25),(36,28)],fill=h('#f1ece0'))
    d.rectangle((0,50,W,H),fill=h('#5c7472')); 
    for i in range(80): x,y=R.randint(0,W-6),R.randint(51,H-1); d.line((x,y,x+R.randint(1,5),y),fill=h('#7f9a95') if R.random()<.7 else h('#e9c9a4'))
    r_=h('#a83c26'); d.rectangle((20,38,22,62),fill=r_); d.rectangle((36,38,38,62),fill=r_); d.rectangle((16,35,42,37),fill=r_); d.rectangle((14,33,44,34),fill=h('#2a2524')); d.rectangle((19,41,39,42),fill=r_)
    for i in range(14): 
        x=R.randint(66,95); d.rectangle((x,46-R.randint(0,4),x+2,52),fill=h('#33443f'))
    return im.resize((W*16,H*16),Image.NEAREST)
fuji().save(O+'a_fuji.png')
# 10 cat pixel
g=["0000000000000000","0010000000100000","0111000001110000","0111111111110000","0111111111110000","0110111110110000","0111110111110000","0011111111100000","0001111111000010","0011111111100011","0111111111110011","0111111111111111","0111111111111110","0110110110110000","0110110110110000","0000000000000000"]
im=Image.new('RGB',(24,24),C['sand']); p=im.load()
for y,r_ in enumerate(g):
    for x,v in enumerate(r_):
        if v=='1': p[x+4,y+4]=C['ink']
im.resize((960,960),Image.NEAREST).save(O+'a_cat.png')
# screens
code='''fn abitare(casa: &mut Casa) -> Quiete {
    // meno cose, scelte meglio
    let luce = casa.finestra(Sud).apri();
    for stanza in casa.stanze_mut() {
        stanza.riordina();
        stanza.aggiungi(Legno::Rovere);
        stanza.aggiungi(Lino::naturale());
        if stanza.angolo_libero() {
            stanza.aggiungi(Pianta::pachira());
        }
    }
    let tiro = d20();
    match tiro {
        20 => Quiete::Critica,
        1  => casa.metti_su_il_te(),
        _  => luce.filtra(Shoji::washi()),
    }
}

#[test]
fn si_sta_bene() {
    let mut casa = Casa::terzo_piano();
    assert!(abitare(&mut casa).basta());
}'''.split('\n')
def codeimg(W,H,fs=26,x0=60,lines=code,bg='#20242c'):
    im=Image.new('RGB',(W,H),h(bg)); d=ImageDraw.Draw(im); f=font(fs,False,True); d.rectangle((0,0,W,46),fill=h('#181b21')); d.text((20,10),'quiete.rs',font=font(22,False),fill=h('#cfc6b4')); y=70; i=0
    while y<H-40:
        l=lines[i%len(lines)]; d.text((14,y),str(i+1).rjust(2),font=f,fill=h('#4b5260')); x=x0+14
        import re
        for tok in re.findall(r'//.*|"[^"]*"|\w+|\s+|[^\w\s]',l):
            c='#d8d2c4'
            if tok.startswith('//'): c='#6f7f6c'
            elif tok in('fn','let','for','in','if','match','mut'): c='#d98a62'
            elif tok[0].isupper(): c='#d9b26a'
            elif tok.isdigit(): c='#9cc0a8'
            elif tok[0]=='#': c='#7b8797'
            d.text((x,y),tok,font=f,fill=h(c)); x+=d.textlength(tok,font=f)
        y+=int(fs*1.45); i+=1
    return im
u=Image.new('RGB',(2580,1080)); u.paste(codeimg(1290,1080),(0,0)); fj=Image.open(O+'a_fuji.png').resize((1440,1080),Image.NEAREST).crop((0,0,1290,1080)); u.paste(fj,(1290,0)); d=ImageDraw.Draw(u); d.rounded_rectangle((1360,70,1780,330),14,fill=h('#20242c')); d.text((1390,95),'~ $ stato',font=font(24,False,True),fill=h('#9cc0a8'))
for i,(a_,b_) in enumerate((('tè','caldo'),('build','ok'),('punti vita','20/20'),('salvataggi','3'))): d.text((1390,145+i*42),a_,font=font(24,False,True),fill=h('#cfc6b4')); d.text((1600,145+i*42),b_,font=font(24,False,True),fill=h('#d9b26a'))
u.save(O+'s_ultra.png'); codeimg(1080,1920,28).save(O+'s_vert.png')
# tv
def tv(W=240,H=135):
    im=Image.new('RGB',(W,H)); p=im.load()
    for y in range(H):
        for x in range(W): q=int(y/H*12)/12; p[x,y]=tuple(int(v) for v in mix(h('#27334a'),h('#d98a5e'),q**1.3))
    d=ImageDraw.Draw(im)
    for i in range(60): d.point((R.randint(0,W),R.randint(0,45)),h('#f1e6cf'))
    d.ellipse((28,22,60,54),fill=h('#f6dfae'))
    for k,(c,b,a_) in enumerate((('#8f5f56',84,14),('#5b4a56',98,10),('#33384a',112,7),('#1d2433',124,4))):
        pts=[(x,b-a_*math.sin(x*.03+k*2)-a_*.5*math.sin(x*.09+k)) for x in range(0,W+1,2)]; d.polygon(pts+[(W,H),(0,H)],fill=h(c))
    c=h('#14161f'); d.rectangle((60,94,64,124),fill=c); d.rectangle((86,94,90,124),fill=c); d.rectangle((54,90,96,93),fill=c); d.rectangle((50,87,100,89),fill=c); d.rectangle((58,99,92,101),fill=c)
    d.rectangle((118,113,122,122),fill=c); d.rectangle((119,109,121,112),fill=h('#e8b27c')); d.line((123,108,127,101),fill=h('#f1e6cf'))
    im=im.resize((W*8,H*8),Image.NEAREST); d=ImageDraw.Draw(im); d.text((1180,250),'KAZE',font=font(210),fill=h('#f6ead2')); f=font(52)
    for i,t in enumerate(('Continua','Nuova partita','Due giocatori')): d.text((1210,520+i*78),t,font=f,fill=h('#f6ead2') if i else h('#ffcf7d'))
    d.polygon([(1160,530),(1160,575),(1192,552)],fill=h('#ffcf7d')); return im
tv().save(O+'s_tv.png')
def crt(W=64,H=52):
    im=Image.new('RGB',(W,H),h('#16323a')); d=ImageDraw.Draw(im)
    for x in range(W): 
        y=36+int(3*math.sin(x*.2)); d.line((x,y,x,H),fill=h('#2f6b57')); d.point((x,y),h('#8fd08a'))
    for x,y in ((10,22),(14,22),(18,22),(38,16),(42,16)): d.rectangle((x,y,x+3,y+3),fill=h('#c9703f'),outline=h('#7a3a22'))
    for x,y in ((11,17),(19,17),(40,11)): d.rectangle((x,y,x+1,y+2),fill=h('#ffd766'))
    d.rectangle((26,29,30,35),fill=h('#e9dcc2')); d.rectangle((26,29,30,30),fill=h('#b4532f')); d.point((29,32),h('#16323a'))
    im=im.resize((W*14,H*14),Image.NEAREST); d=ImageDraw.Draw(im); d.text((30,20),'1UP 004210',font=font(50),fill=h('#f6ead2')); d.text((590,20),'VITE 3',font=font(50),fill=h('#f6ead2'))
    a_=np.asarray(im).astype(float).copy(); a_[::4]*=.55; return Image.fromarray(a_.astype('uint8'))
crt().save(O+'s_crt.png')
im=Image.new('RGB',(1200,800),h('#ece5d8')); d=ImageDraw.Draw(im); d.rectangle((0,0,1200,60),fill=h('#d9cfbd')); d.text((30,14),'Agenda, mercoledì',font=font(28),fill=C['ink'])
for i,(a_,c) in enumerate((('09:00  Prima seduta',C['sage']),('10:30  Pausa tè',C['sand']),('11:00  Colloquio',C['clay']),('15:00  Supervisione',C['lb']))): d.rounded_rectangle((60,110+i*160,1140,240+i*160),18,fill=c); d.text((100,155+i*160),a_,font=font(38),fill=C['ink'])
im.save(O+'s_lap.png')
# kid mural 2.48 x 2.35 -> transparent not needed
W,H=1984,2560; im=Image.new('RGB',(W,H),h('#e9dfcd')); d=ImageDraw.Draw(im); d.ellipse((1350,420,1650,720),fill=h('#e2b877'))
for i,(c,b,a_) in enumerate((('#c9cdbd',1350,190),('#a9b3a0',1560,170),('#87957f',1800,130),('#66776a',2080,90))):
    pts=[(x,b-a_*math.sin(x*.0038+i*1.9)-a_*.35*math.sin(x*.011+i*2.3)) for x in range(0,W+1,8)]; d.polygon(pts+[(W,H),(0,H)],fill=h(c))
for i in range(26):
    x,y=R.randint(60,W-60),R.randint(80,900); s=R.choice((5,7,9)); d.polygon([(x,y-2*s),(x+s*.5,y-s*.5),(x+2*s,y),(x+s*.5,y+s*.5),(x,y+2*s),(x-s*.5,y+s*.5),(x-2*s,y),(x-s*.5,y-s*.5)],fill=h('#c89b7b'))
im.save(O+'m_kid.png')
# board-game boxes atlas (12 spines 8:2) 
T=['NOVE LANTERNE','IL TÈ DEL DRAGO','ORBITA 7','MICELIO','CARTOGRAFI DI LUNA','ISOLA DEI NEBBIAI','LA VOLPE E IL TORII','DADI & DINASTIE','SOTTO IL MONTE','KAIJU GENTILI','L’ULTIMO FARO','RAMEN QUEST']
B_=['#7d3b2a','#33483f','#22304a','#8c7a54','#2f2d45','#4e6a70','#b4532f','#3b2a26','#66776a','#c08a4e','#1f3d4d','#a8443a']
for i,(t,b) in enumerate(zip(T,B_)):
    im=Image.new('RGB',(1200,280),h(b)); d=ImageDraw.Draw(im); 
    for k in range(5): d.ellipse((960-k*26,140-120+k*20,1180-k*26,140+100-k*14),outline=tuple(int(v) for v in mix(h(b),C['cream'],.25+.1*k)),width=8)
    fs=92
    while d.textlength(t,font=font(fs))>740: fs-=4
    d.text((60,140),t,font=font(fs),fill=C['cream'],anchor='lm'); grain(im,4,i).save(O+f'g_{i:02d}.png')
print('ok')

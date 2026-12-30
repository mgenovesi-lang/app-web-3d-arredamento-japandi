import numpy as np, math, random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import importlib.util,sys
src=open('art.py').read().split('# 1 pixel wave')[0]; exec(src)
from numpy.random import default_rng
def sv(im,n): grain(im,4,1).save(O+n+'.png'); print(n,im.size)
def base(w,h_,c='cream'): im=Image.new('RGB',(w*2,h_*2),C[c]); return im,ImageDraw.Draw(im)
fin=lambda im:im.resize((im.width//2,im.height//2),Image.LANCZOS)
def lab(d,W,H,t,s=None,c='ink'):
    d.text((W/2,H*.915),t,font=font(int(W*.036)),fill=C[c],anchor='mm')
    if s: d.text((W/2,H*.945),s,font=font(int(W*.022),False),fill=C[c],anchor='mm')
# Lorenz
im,d=base(750,1000); W,H=im.size; x,y,z=.1,0,0; P=[]
for i in range(26000):
    dt=.0035; x,y,z=x+10*(y-x)*dt,y+(x*(28-z)-y)*dt,z+(x*y-8/3*z)*dt; P.append((W/2+x*30,H*.80-z*26))
for i in range(0,len(P)-60,58): d.line(P[i:i+60],fill=tuple(int(v) for v in mix(C['rust'],C['blue'],i/len(P))),width=3)
lab(d,W,H,'ATTRATTORE','sensibile alle condizioni iniziali'); sv(fin(im),'a_lorenz')
# Rule 30
n=180; m=94; g=np.zeros((m,n),int); g[0,n//2]=1
for r in range(1,m):
    l,c_,q=np.roll(g[r-1],1),g[r-1],np.roll(g[r-1],-1); g[r]=l^(c_|q)
a=np.zeros((m,n,3),np.uint8); a[:]=C['cream']; a[g==1]=C['ink']
for r in range(m):
    for k in range(n):
        if g[r,k] and (r*7+k*3)%41==0: a[r,k]=C['rust']
sv(Image.fromarray(a).resize((n*8,m*8),Image.NEAREST),'a_rule30')
# Ridgeline
im,d=base(750,1000,'night'); W,H=im.size; rg=default_rng(5); X=np.linspace(-3,3,320)
for k in range(46):
    yb=H*.20+k*H*.0140; e=np.exp(-(X/1.05)**4); f=sum(np.exp(-((X-rg.normal(0,.75))/rg.uniform(.08,.25))**2)*rg.uniform(.2,1) for _ in range(9))
    yy=yb-e*f*H*.032-rg.random(320)*4; xs=W*.14+(X+3)/6*W*.72; pts=list(zip(xs,yy)); d.polygon(pts+[(xs[-1],yb+40),(xs[0],yb+40)],fill=C['night']); d.line(pts,fill=C['cream'] if k%9 else C['clay'],width=5)
lab(d,W,H,'SEGNALE 1967',None,'cream'); sv(fin(im),'a_ridge')
# Maze (circular)
im,d=base(900,900); W,H=im.size; R2=random.Random(12); N=13; cx=cy=W/2; dr=W*.40/N; cnt=[1]+[max(6,6*2**int(math.log2(max(1,k*1.02)))) for k in range(1,N)]
seen={(0,0)}; op=set(); st=[(0,0)]
def nb(k,i):
    o=[]; c0=cnt[k]
    if k>0: o+=[(k,(i+1)%c0),(k,(i-1)%c0),(k-1,i*cnt[k-1]//c0)]
    if k<N-1:
        q=cnt[k+1]//c0; o+=[(k+1,i*q+j) for j in range(q)]
    return o
while st:
    u=st[-1]; v=[q for q in nb(*u) if q not in seen]
    if not v: st.pop(); continue
    w=R2.choice(v); seen.add(w); op.add((u,w)); op.add((w,u)); st.append(w)
for k in range(1,N):
    for i in range(cnt[k]):
        a0=360/cnt[k]*i; a1=360/cnt[k]*(i+1); r=dr*k
        if ((k,i),(k-1,i*cnt[k-1]//cnt[k])) not in op: d.arc((cx-r,cy-r,cx+r,cy+r),a0,a1,fill=C['ink'],width=10)
        if ((k,i),(k,(i+1)%cnt[k])) not in op: t=math.radians(a1); d.line((cx+r*math.cos(t),cy+r*math.sin(t),cx+(r+dr)*math.cos(t),cy+(r+dr)*math.sin(t)),fill=C['ink'],width=10)
r=dr*N; d.arc((cx-r,cy-r,cx+r,cy+r),8,360,fill=C['ink'],width=10); d.ellipse((cx-22,cy-22,cx+22,cy+22),fill=C['rust']); sv(fin(im),'a_maze')
# origami crane
im,d=base(750,1000); W,H=im.size; d.ellipse((W*.22,H*.18,W*.78,H*.18+W*.56),fill=C['rust'])
S=W/100; O_=(W*.0,H*.24)
def pl(p,c): d.polygon([(O_[0]+x*S,O_[1]+y*S) for x,y in p],fill=h(c) if isinstance(c,str) else c)
pl([(50,58),(20,12),(44,46)],'#f8f1e4'); pl([(50,58),(20,12),(37,62)],'#ded2bd'); pl([(50,58),(82,8),(56,44)],'#fffaf0'); pl([(50,58),(82,8),(64,62)],'#cfc2ab')
pl([(37,62),(50,46),(64,62),(50,76)],'#efe6d6'); pl([(37,62),(50,76),(50,58)],'#d3c7b1'); pl([(41,64),(12,40),(37,58)],'#e8dec9'); pl([(12,40),(5,47),(15,43)],'#b4a78f'); pl([(60,64),(95,42),(63,57)],'#dccfb8')
lab(d,W,H,'千羽鶴' if False else 'GRU','piega 22 di 22'); sv(fin(im),'a_crane')
# whale pixel
B=["................................",".....................a..a.......","......................aa........","......................a.........","........bbbbbbbbbbb...a.........","......bbbbbbbbbbbbbbbb.......bb.",".....bbbbbbbbbbbbbbbbbbb...bbbb.","....bbbbbbbbbbbbbbbbbbbbb.bbbb..","....bbkbbbbbbbbbbbbbbbbbbbbb....","....bbbbbbbbbbbbbbbbbbbbbbb.....","....wwwwwwbbbbbbbbbbbbbbb.......",".....wwwwwwwwwbbbbbbbbb.........","......wwwwwwwwwwwwbbb...........",".........wwwwbbwww..............",".............bb.................","................................"]
K={'.':C['cream'],'a':C['lb'],'b':C['blue'],'k':C['ink'],'w':h('#dfe5df')}
def spr(B,K,pad=4,py=4):
    w=max(map(len,B)); f=lambda x,y:K[B[y-py][x-pad]] if 0<=y-py<len(B) and 0<=x-pad<len(B[y-py]) else K['.']
    return pix(w+2*pad,len(B)+2*py,f,1000)
sv(spr(B,K),'a_whale')
# ramen pixel
B=["..........s....s....s...........","...........s....s....s..........","..........s....s....s...........","................................",".....................cc.cc......","....................cc.cc.......","......nnnnnnnnnnnnncccccnnn.....","....nnyynnyynnyynnccnccnnynnn...","...nnyoooynnpwpnnynngggnnyynnn..","...rnyoyoynnwpwnyynngggnynnnnr..","...rrnnnnnynnnnyynnynnnnynnnrr..","...rrrrrrrrrrrrrrrrrrrrrrrrrrr..","....rwwrrrwwrrrwwrrrwwrrrwwrr...","....rrwwrrrwwrrrwwrrrwwrrrwwr...",".....rrrrrrrrrrrrrrrrrrrrrrr....","......rrrrrrrrrrrrrrrrrrrrr.....","........rrrrrrrrrrrrrrrrr.......","...........rrrrrrrrrrr..........","...........wwwwwwwwwww.........."]
K={'.':C['cream'],'s':h('#cfc3b0'),'c':C['wood'],'n':h('#b98548'),'y':h('#e7c37a'),'o':h('#f1a24b'),'p':h('#d98a94'),'w':h('#f8f1e4'),'g':h('#5f7a55'),'r':C['rust']}
sv(spr(B,K,5,4),'a_ramen')
# bonsai
B=["................","......ggg.......","....gghggg......","...gghhgggg.....","....ggggg.ggg...",".....tt..gghgg..","......tt.gggggg.",".......tt.tt....","..ggg...ttt.....",".gghgg...tt.....","ghhgggg.tt......",".ggggg.ttt......","....ttttt.......","......ttt.......",".......ttt......","........ttt.....","....mmmtttmmm...","..kkkkkkkkkkkk..","..kkkkkkkkkkkk..","...kkkkkkkkkk...","....k......k....","................"]
K={'.':C['cream'],'g':h('#6d8060'),'h':h('#94a680'),'t':h('#6b4a34'),'m':h('#a5ad82'),'k':C['ink']}
sv(spr(B,K,2,6),'a_bonsai')
# knight's tour
im,d=base(750,1000); W,H=im.size; n=8; s=W*.80/n; ox,oy=W*.10,H*.14
mv=[(1,2),(2,1),(2,-1),(1,-2),(-1,-2),(-2,-1),(-2,1),(-1,2)]
def tour():
    for seed in range(400):
        r=random.Random(seed); p=(0,0); v=[p]; s_={p}
        while len(v)<64:
            c=[(p[0]+a,p[1]+b) for a,b in mv if 0<=p[0]+a<8 and 0<=p[1]+b<8 and (p[0]+a,p[1]+b) not in s_]
            if not c: break
            p=min(c,key=lambda q:(sum((q[0]+a,q[1]+b) not in s_ and 0<=q[0]+a<8 and 0<=q[1]+b<8 for a,b in mv),r.random())); v.append(p); s_.add(p)
        if len(v)==64: return v
for i in range(8):
    for j in range(8):
        if (i+j)%2: d.rectangle((ox+i*s,oy+j*s,ox+(i+1)*s,oy+(j+1)*s),fill=h('#dccdb3'))
T=[(ox+(i+.5)*s,oy+(j+.5)*s) for i,j in tour()]; d.line(T,fill=C['ink'],width=9,joint='curve'); [d.ellipse((x-11,y-11,x+11,y+11),fill=C['ink']) for x,y in T]; [d.ellipse((x-24,y-24,x+24,y+24),fill=C['rust']) for x,y in (T[0],T[-1])]
lab(d,W,H,'IL GIRO DEL CAVALLO','64 caselle, 63 mosse'); sv(fin(im),'a_knight')
# contour map
W,H=1400,960; yy,xx=np.mgrid[0:H,0:W]/H; rg=default_rng(11); f=np.zeros((H,W))
for _ in range(16): f+=rg.uniform(.3,1)*np.exp(-(((xx-rg.uniform(0,1.46))/rg.uniform(.12,.35))**2+((yy-rg.uniform(0,1))/rg.uniform(.12,.3))**2))
f=f/f.max(); lv=f*17; gy,gx=np.gradient(lv); ln=np.abs(lv-np.round(lv))/np.maximum(np.hypot(gx,gy),1e-5); big=(np.round(lv)%5==0); al=np.clip((1.0+big*1.1)-ln+.5,0,1)[...,None]
pal=np.array([C['cream'],h('#e6dcc3'),h('#d3cfb0'),h('#b9bf9b'),h('#cda985'),h('#b4532f')],float); t=np.clip(f*5,0,4.999); i0=t.astype(int); q=(t-i0)[...,None]; q=(np.round(q*3)/3); bg=pal[i0]*(1-q)+pal[i0+1]*q
sv(Image.fromarray((bg*(1-al*.75)+np.array(C['ink'])*al*.75).astype('uint8')),'a_topo')

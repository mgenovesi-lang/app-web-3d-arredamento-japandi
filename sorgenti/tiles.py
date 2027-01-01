"""merge lighting pano (A) with 6 detail faces (B) -> graded webp cube faces day/evening"""
from comb import *
import subprocess,pickle
FACES=dict(px=((1,0,0),(0,0,-1),(0,1,0)),nx=((-1,0,0),(0,0,1),(0,1,0)),py=((0,1,0),(1,0,0),(0,0,-1)),ny=((0,-1,0),(1,0,0),(0,0,1)),pz=((0,0,1),(1,0,0),(0,1,0)),nz=((0,0,-1),(-1,0,0),(0,1,0)))
OV=32; EPS=.012; from percorsi import KAW
@njit(parallel=True,fastmath=True,cache=True)
def jbf(E,aL,nL,zL,MX,MY,aH,nH,zH,out):
    h,w,c=E.shape; H,W,_=out.shape
    for Y in prange(H):
        for X in range(W):
            fy=MY[Y,X]; fx=MX[Y,X]; y0=int(np.floor(fy)); x0=int(np.floor(fx)); ws=1e-12; acc=np.zeros(c,np.float32); lz=np.log(zH[Y,X]+1e-3)
            for j in range(-1,3):
                yy=min(max(y0+j,0),h-1); dy=fy-(y0+j)
                for i in range(-1,3):
                    xx=(x0+i)%w; dx=fx-(x0+i); dn=0.;da=0.
                    for k in range(3): dn+=(nL[yy,xx,k]-nH[Y,X,k])**2; da+=(aL[yy,xx,k]-aH[Y,X,k])**2
                    dz=np.log(zL[yy,xx]+1e-3)-lz; g=np.exp(-(dx*dx+dy*dy)*.9)
                    q=g*(np.exp(-dn*9.-da*14.-dz*dz*500.)+1e-6); ws+=q
                    for k in range(c): acc[k]+=q*E[yy,xx,k]
            for k in range(c): out[Y,X,k]=acc[k]/ws
    return out
def dirs(k,N):
    f,r,u=[np.array(v,np.float32) for v in FACES[k]]; a=((np.arange(N)+.5)/N*2-1)*N/(N-2*OV); U,V=np.meshgrid(a,a); U=U.astype(np.float32);V=V.astype(np.float32)
    return f+U[...,None]*r-V[...,None]*u
def lowmap(d,W,H):
    th=np.arctan2(d[...,1],d[...,0]); ph=np.arctan2(d[...,2],np.hypot(d[...,0],d[...,1]))
    return ((-(th-np.pi/2)/(2*np.pi)+.5)%1*W-.5).astype(np.float32),((.5-ph/np.pi)*H-.5).astype(np.float32)
def kabsch(P,Q):  # R minimizing |P R - Q|
    U,_,Vt=np.linalg.svd(P.T@Q); return (U@Vt).astype(np.float32)
def node(name,base=None):   # base: punto da cui riprendere esposizione e rotazioni (varianti della stessa vista)
    t=time.time(); A=load(S+f'exr/{name}_A.exr'); aA=np.clip(F(A['Denoising Albedo']),0,1); nA=np.clip(F(A['N']),-1,1); env=F(A['Environment']); em=F(A['Emission'])
    aAd=denoise(aA,quality='high'); d=denoise(np.maximum(F(A['Combined_day'])-env,0),albedo=aA,normal=nA,hdr=True); l=denoise(np.maximum(F(A['Combined_lamp'])-em,0),albedo=aA,normal=nA,hdr=True)
    zA=np.minimum(A['Denoising Depth.Z'],60).astype(np.float32); E=np.concatenate([d/(aAd+EPS),l/(aAd+EPS)],-1).astype(np.float32); h,w=zA.shape
    mem=S+f'exr/mem_{base or name}.pkl'; M=pickle.load(open(mem,'rb')) if base else dict(R={}); G=M['G'] if base else stats(d,l+em,env); M['G']=G; out={}
    for k in FACES:
        if not os.path.exists(S+f'exr/{name}_{k}.exr'): continue
        b=load(S+f'exr/{name}_{k}.exr'); g=lambda a:np.ascontiguousarray(a[:,::-1])
        aB=g(np.clip(F(b['Denoising Albedo']),0,1)); nB=g(np.clip(F(b['N']),-1,1)); zB=g(np.minimum(b['Denoising Depth.Z'],60).astype(np.float32)); eB=g(F(b['Emission'])); vB=g(F(b['Environment'])); vB=denoise(np.maximum(vB,0),albedo=aB,hdr=True) if vB.max()>0 else vB; N=aB.shape[0]
        mx,my=lowmap(dirs(k,N),w,h); ss=slice(8,None,23 if base is None else 7); nl=cv2.remap(nA,mx[ss,ss],my[ss,ss],cv2.INTER_NEAREST,borderMode=cv2.BORDER_WRAP).reshape(-1,3); nh=nB[ss,ss].reshape(-1,3)
        ok=(np.linalg.norm(nl,axis=1)>.95)&(np.linalg.norm(nh,axis=1)>.95); R=kabsch(nh[ok],nl[ok]); 
        for _ in range(4): e=np.linalg.norm(nh@R-nl,axis=1); o2=ok&(e<max(.2,np.median(e[ok])*2)); R=kabsch(nh[o2],nl[o2])
        R=M['R'].get(k,R) if base else R; M['R'][k]=R; nB=(nB.reshape(-1,3)@R).reshape(nB.shape).astype(np.float32)
        aBd=denoise(aB,albedo=aB,normal=np.clip(nB,-1,1),quality='high') if DN else aB
        o=np.zeros((N,N,6),np.float32); jbf(E,aAd,nA,zA,mx,my,aBd,nB,zB,o)
        q=ombra(coperto({c:g(v) for c,v in b.items() if c.startswith(('Ambient','AO'))},aBd,np.clip(nB,-1,1)),nB); D=np.maximum(o[...,:3]*(aBd+EPS),0)*q; L=np.maximum(o[...,3:]*(aBd+EPS),0)*q+eB
        c=slice(OV,N-OV); out[k]=[im[c,c] for im in finish(D,L,vB,G)]
        if k=='px': print(name,'fit',round(float(np.median(np.linalg.norm(nh@R-nl,axis=1)[ok])),3),'e',[round(float(v),2) for v in G['e']])
    if not base: pickle.dump(M,open(mem,'wb'))
    print(name,'tiles',round(time.time()-t,1),flush=True); return out
DN=True
DL=np.array([.50,.52,.56],np.float32) if KAW else np.array([.94,1.0,1.08],np.float32)   # quanto contano le lampade di giorno: nello stile kawaii poco, il giorno e' chiaro e fresco e la sera calda
def stats(D,L,V):
    day=D*WBI+L*KL*DL; e,g=expo(day+V*.02,.52,.82,2.2,18); ev=D*np.array([.010,.016,.034],np.float32)+L; e2,g2=expo(ev,.22,.75,.3,6)
    return dict(e=(e,g,e2,g2),w1=awb(day*e,.52 if KAW else .42),w2=awb(ev*e2,.36 if KAW else .22),ex=min(1.,.55+.45*e/9)*KE)
def coperto(A,al,nn):
    """ombre di contatto dalla passata AO, ripulite"""
    k=[c for c in A if c.startswith('Ambient Occlusion') or c.startswith('AO')]; o=A[k[0]]; o=np.ascontiguousarray((o if o.ndim==2 else o[...,0]).astype(np.float32)); o=np.clip(np.nan_to_num(o,nan=1),0,1); return np.clip(denoise(np.repeat(o[...,None],3,2),albedo=al,normal=nn,hdr=True)[...,0],0,1)   # hdr: senza, i punti bui vengono schiariti
OMB=((.74,.88,.80),.16,1.10) if KAW else ((.80,.82,.84),.05,1.05)   # forza dell'ombra per r,g,b (nel kawaii un filo rosata), luce in piu' sulle facce rivolte in alto, compenso della luminosita'
def ombra(o,n):
    a=np.clip(o,.12,1)[...,None]**np.array(OMB[0],np.float32); return (a*OMB[2]*(1+OMB[1]*np.clip(n[...,2:3],-1,1)*.5)).astype(np.float32)
def morb(x,k,sat,g,w=3.4):
    """sviluppo kawaii: curva morbida, ombre sollevate, bianchi pieni, tinta conservata"""
    lum=np.array([.2126,.7152,.0722],np.float32); f=lambda v:v*(1+v/(w*w))/(1+v); x=np.maximum(x,0)*k; lu=(x@lum)[...,None]+1e-6
    y=x/lu*f(lu)*.45+f(x)*.55; l2=(y@lum)[...,None]; y=np.clip(l2+(y-l2)*sat,0,1); return np.where(y<.0031,y*12.92,1.055*np.maximum(y,1e-9)**(1/2.4)-.055)**g
# sviluppo kawaii: luce del giorno, panorama fuori, tinta, punto di bianco, bianco color panna del giorno; luce e bianco della sera
GK=[1.55,(1.13,1.45,1.68),(1.03,1.,.985),12.,(.985,.963,.927),.98,(.985,.955,.90)]
def finish(D,L,V,G):
    e,_,e2,_=G['e']; nt=np.array([.010,.016,.034],np.float32)
    day=(D*WBI+L*KL*DL)*e*G['w1']; ev=(D*nt+L)*e2*G['w2']
    if KAW: r=[morb((day*GK[0]+V*np.array(GK[1],np.float32))*np.array(GK[2],np.float32),2.0,1.10,1.13,GK[3])*np.array(GK[4],np.float32),morb((ev*GK[5]+V*np.array([.22,.17,.30],np.float32))*np.array([1.01,1.,1.13],np.float32),2.0,1.10,1.16,6.)*np.array(GK[6],np.float32)]; nit=.16
    else: r=[agx((day+V*G['ex'])*WBD,1.2,1.12),agx((ev+V*nt*min(e2,1.6))*WBE,1.2,1.08)]; nit=.45
    o=[]
    for x in r:
        x=x.astype(np.float32); bl=cv2.GaussianBlur(x,(0,0),1.1); o.append(u8(np.clip(x+(x-bl)*nit,0,1)))
    return o
def casetta(D,L):
    """viste isometriche: esposizione fissa, uguale per tutte le stanze"""
    day=D+L*.05; ev=D*np.array([.11,.078,.062],np.float32)+L*np.array([1.,.94,.82],np.float32); return [u8(morb(x*np.array(c,np.float32),2.0,1.08,g,6.)) for x,g,c in ((day,1.10,(1.,1.,1.04)),(ev,1.13,(1.03,1.,.99)))]
def save(name,out,q=85):
    from PIL import Image
    v,n=name.split('_'); v=v[1:]; os.makedirs(S+'tiles',exist_ok=True); tot=0   # v: '' = casa di oggi, '3' e '6' = cameretta fra qualche anno
    import percorsi; sys.path.insert(0,percorsi.H); import varianti
    for k,(a,b) in out.items():
        for m,im in (('d',a),('e',b)):
            if im.shape[0]!=2048: im=cv2.resize(im,(2048,2048),interpolation=cv2.INTER_CUBIC)
            if n in varianti.VEDE:
                c=S+f'tiles/crudo-{m}-{n}-{k}.png'; Q=varianti.maschera(n,k,2048)
                if not v and Q.any(): cv2.imwrite(c,im[...,::-1],[16,1])
                if v: mz=cv2.GaussianBlur(Q.astype(np.float32),(0,0),1.2)[...,None]; im=np.clip(cv2.imread(c)[...,::-1]*(1-mz)+im*mz+.5,0,255).astype(np.uint8)
            p=S+f'tiles/{m}{v}-{n}-{k}.webp'; Image.fromarray(im).save(p,quality=q,method=5); tot+=os.path.getsize(p)
            lo=cv2.resize(im,(256,256),interpolation=cv2.INTER_AREA); cv2.imwrite(S+f'tiles/lo-{m}{v}-{n}-{k}.png',lo[...,::-1])
    print(name,'MB',round(tot/1e6,2),flush=True)
def view(out,yaw,pitch,fov,w,h,i=0):
    f=w/2/np.tan(np.radians(fov/2)); u,v=np.meshgrid(np.arange(w)-w/2+.5,h/2-.5-np.arange(h)); p=np.radians(pitch); yw=np.radians(yaw)
    X=f*np.ones_like(u); Z=v*np.cos(p)+X*np.sin(p); X=X*np.cos(p)-v*np.sin(p); Y=-u; x=X*np.cos(yw)-Y*np.sin(yw); y=X*np.sin(yw)+Y*np.cos(yw); P=np.stack([x,y,Z],-1); R=np.zeros((h,w,3),np.uint8)
    for k,(ff,r,uu) in FACES.items():
        m=P@np.array(ff,float); a=P@np.array(r,float)/np.maximum(m,1e-9); b=-(P@np.array(uu,float))/np.maximum(m,1e-9); M=(m>0)&(abs(a)<=1)&(abs(b)<=1); N=out[k][i].shape[0]
        im=cv2.remap(out[k][i],((a+1)/2*N-.5).astype(np.float32),((b+1)/2*N-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); R[M]=im[M]
    return R
if __name__=='__main__':
    if sys.argv[1]=='watch':
        import percorsi; sys.path.insert(0,percorsi.H); import nodes,varianti; todo=['f_'+n for n in nodes.N]+[f'f{e}_{n}' for e in varianti.ETA for n in ('bi1',*varianti.VEDE)]
        while todo:
            for q in list(todo):
                b=S+'exr/'+q; n=q.split('_')[1]
                if os.path.exists(b+'.tiled'): todo.remove(q)
                elif os.path.exists(b+'.done'):
                    try:
                        o=node(q,None if q[1]=='_' else 'f_'+n); save(q,o)
                        if len(o)==6: cv2.imwrite(S+f'out/v{q[1:-len(n)-1]}_{n}.jpg',np.concatenate([np.concatenate([view(o,y,-8,90,700,525,i) for y in (0,90,180,270)],1) for i in (0,1)],0)[...,::-1],[1,88])
                    except Exception as e: print('ERR',q,repr(e),flush=True); time.sleep(5); continue
                    open(b+'.tiled','w').write('1'); [os.remove(b+x) for x in ['_A.exr','.done']+[f'_{k}.exr' for k in FACES] if os.path.exists(b+x)]; todo.remove(q)
            time.sleep(2)
        print('ALL DONE')
    else:
        n=sys.argv[1]; o=node(n); save(n,o); y,p,f=map(float,sys.argv[2:5]); a=[view(o,y,p,f,1400,900,i) for i in (0,1)]; cv2.imwrite(S+f'out/{n}_v.jpg',np.concatenate(a,0)[...,::-1],[1,93])

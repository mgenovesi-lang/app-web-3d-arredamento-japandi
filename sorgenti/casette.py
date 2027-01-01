"""sviluppo delle viste casetta: exr/cas_<stanza><lato> -> c/<d|e>-<stanza><lato>.webp     python casette.py [prova] [nomi]"""
from comb import *; import glob
from tiles import jbf,coperto,ombra,EPS; import tiles as T
from percorsi import O
def sviluppa(n,prova=False):
    f=S+f'exr/cas_{n}'; A=load(f+'_A.exr'); a=np.clip(F(A['Denoising Albedo']),0,1); nn=np.clip(F(A['N']),-1,1); em=F(A['Emission']); env=F(A['Environment'])
    d=denoise(np.maximum(F(A['Combined_day'])-env,0),albedo=a,normal=nn,hdr=True); l=denoise(np.maximum(F(A['Combined_lamp'])-em,0),albedo=a,normal=nn,hdr=True)
    if prova: B_,aB,nB=A,a,nn
    else:
        B_=load(f+'_B.exr'); aB=np.clip(F(B_['Denoising Albedo']),0,1); nB=np.clip(F(B_['N']),-1,1); N=aB.shape[0]; h=a.shape[0]; aA=denoise(a,quality='high'); aB=denoise(aB,albedo=aB,normal=nB,quality='high'); E=np.concatenate([d/(aA+EPS),l/(aA+EPS)],-1).astype(np.float32); o=np.zeros((N,N,6),np.float32); m=((np.arange(N)+.5)*h/N-.5).astype(np.float32); MX,MY=np.meshgrid(m,m)
        jbf(E,aA,nn,np.minimum(A['Denoising Depth.Z'],60).astype(np.float32),MX,MY,aB,nB,np.minimum(B_['Denoising Depth.Z'],60).astype(np.float32),o); d,l=np.maximum(o[...,:3]*(aB+EPS),0),np.maximum(o[...,3:]*(aB+EPS),0); em=F(B_['Emission'])
    q=ombra(coperto({k:v for k,v in B_.items() if k.startswith(('Ambient','AO'))},aB,nB),nB); D,E_=T.casetta(d*q,l*q+em); z=np.asarray(B_['Denoising Depth.Z'],np.float32).reshape(aB.shape[:2]); y=np.arange(len(z)); p=np.polyfit(np.r_[y[:20],y[-20:]],np.r_[np.median(z[:20],1),np.median(z[-20:],1)],1)
    m=cv2.GaussianBlur((abs(z-np.polyval(p,y)[:,None])<.02).astype(np.float32),(0,0),.8); return tuple(piano(i,m,FONDO[k]) for i,k in ((D,'d'),(E_,'e')))
FONDO=dict(d=(232,208,181),e=(111,80,57))   # lo stesso colore e' lo sfondo di #cas in index.html
def piano(im,m,c):
    """il pavimento attorno prende la tinta della pagina: via la sfumatura lenta (misurata sul bordo), restano le ombre"""
    n=im.shape[0]; x,y=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)); B=np.stack([x*0+1,x,y,x*x,y*y,x*y],-1).astype(np.float32); b=(np.maximum(abs(x),abs(y))>.93)&(m>.99); f=im.astype(np.float32); o=f.copy()
    for k in range(3):
        v=f[...,k][b]; X=B[b]; w=np.ones(len(v),bool)
        for _ in range(6): q=np.linalg.lstsq(X[w],v[w],rcond=None)[0]; w=v>X@q*.985   # le ombre non contano
        o[...,k]=f[...,k]*c[k]/np.maximum(B@q,1)
    w=np.clip((1-np.maximum(abs(x),abs(y)))/.4,0,1); w=(w*w*(3-2*w))[...,None]; o=np.minimum(o,np.array(c)*1.12)*w+np.array(c)*(1-w)   # e verso il bordo si spegne piano
    return f*(1-m[...,None])+o*m[...,None]
def sfuma(im,c):
    """il bordo dell'immagine diventa lo sfondo della pagina, senza stacco"""
    n=im.shape[0]; t=np.minimum(np.arange(n),np.arange(n)[::-1])/n; w=np.minimum(t[:,None],t[None]); w=np.clip(w/.042,0,1); w=(w*w*(3-2*w))[...,None]; return np.clip(im*w+np.array(c)*(1-w)+.5,0,255).astype(np.uint8)
if __name__=='__main__':
    from PIL import Image; av=sys.argv[1:]; prova=av[:1]==['prova']; av=av[1:] if prova else av
    for n in av or [os.path.basename(x)[4:-5] for x in sorted(glob.glob(S+'exr/cas_*.done'))]:
        D,E_=sviluppa(n,prova)
        if prova: cv2.imwrite(S+f'out/cas_{n}.jpg',np.concatenate([D,E_],1)[...,::-1],[1,93]); continue
        os.makedirs(O+'c',exist_ok=True)
        for m,im in (('d',D),('e',E_)): Image.fromarray(sfuma(im,FONDO[m])).save(O+f'c/{m}-{n}.webp',quality=86,method=6)
        print(n,flush=True)

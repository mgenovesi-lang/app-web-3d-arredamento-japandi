import OpenEXR,numpy as np,cv2,time,sys,json,os
from numba import njit,prange
from pyoidn import denoise
from percorsi import S
def load(p):
    f=OpenEXR.File(p); d={}
    for q in f.parts:
        for k,v in q.channels.items(): d[k.replace('ViewLayer.','')]=v.pixels
    n=np.stack([d['Denoising Normal.'+a] for a in 'XYZ'],-1).astype(np.float32); d['N']=n
    return d
F=lambda a:np.ascontiguousarray(np.nan_to_num(a[...,:3].astype(np.float32),posinf=1e3,neginf=0))
@njit(parallel=True,fastmath=True,cache=True)
def jbu(E,aL,nL,zL,aH,nH,zH,out):
    h,w,c=E.shape; H,W,_=out.shape; sy,sx=h/H,w/W
    for Y in prange(H):
        fy=(Y+.5)*sy-.5; y0=int(np.floor(fy))
        for X in range(W):
            fx=(X+.5)*sx-.5; x0=int(np.floor(fx)); ws=1e-12; acc=np.zeros(c,np.float32); lz=np.log(zH[Y,X]+1e-3)
            for j in range(-1,3):
                yy=min(max(y0+j,0),h-1); dy=fy-(y0+j)
                for i in range(-1,3):
                    xx=(x0+i)%w; dx=fx-(x0+i)
                    dn=0.;da=0.
                    for k in range(3): dn+=(nL[yy,xx,k]-nH[Y,X,k])**2; da+=(aL[yy,xx,k]-aH[Y,X,k])**2
                    dz=np.log(zL[yy,xx]+1e-3)-lz
                    q=np.exp(-(dx*dx+dy*dy)*1.1-dn*9.-da*26.-dz*dz*500.)+1e-9*np.exp(-(dx*dx+dy*dy))
                    ws+=q
                    for k in range(c): acc[k]+=q*E[yy,xx,k]
            for k in range(c): out[Y,X,k]=acc[k]/ws
    return out
def merge(name,eps=.03):
    t=time.time(); A,B_=load(S+f'exr/{name}_A.exr'),load(S+f'exr/{name}_B.exr')
    aA,nA=F(A['Denoising Albedo']),F(A['N']); aB,nB=F(B_['Denoising Albedo']),F(B_['N'])
    aAd=denoise(np.clip(aA,0,1),quality='balanced'); nAd=denoise(np.clip(nA,-1,1),quality='balanced') if False else nA
    day=F(A['Combined_day']); lamp=F(A['Combined_lamp']); env=F(A['Environment']); em=F(A['Emission'])
    d=denoise(np.maximum(day-env,0),albedo=np.clip(aA,0,1),normal=np.clip(nA,-1,1),hdr=True,quality='high'); l=denoise(np.maximum(lamp-em,0),albedo=np.clip(aA,0,1),normal=np.clip(nA,-1,1),hdr=True,quality='high')
    zA,zB=np.minimum(A['Denoising Depth.Z'],60).astype(np.float32),np.minimum(B_['Denoising Depth.Z'],60).astype(np.float32)
    aBd=denoise(np.clip(aB,0,1),quality='balanced')
    E=np.concatenate([d/(aAd+eps),l/(aAd+eps)],-1).astype(np.float32); out=np.zeros(aB.shape[:2]+(6,),np.float32)
    jbu(E,aAd,nA,zA,aBd,nB,zB,out)
    envB=F(B_['Environment']); emB=F(B_['Emission']); 
    D=np.maximum(out[...,:3]*(aBd+eps),0); L=np.maximum(out[...,3:]*(aBd+eps),0)+emB
    print(name,'merge',round(time.time()-t,1),flush=True); return D,L,envB,zB
M1=np.array([[0.842479062253094,0.0423282422610123,0.0423756549057051],[0.0784335999999992,0.878468636469772,0.0784336],[0.0792237451477643,0.0791661274605434,0.879142973793104]],np.float32)
M2=np.linalg.inv(M1).astype(np.float32)
def agx(x,power=1.12,sat=1.14):
    s=x.shape; v=np.maximum(x.reshape(-1,3),1e-10)@M1; v=np.clip((np.log2(np.maximum(v,1e-10))+12.47393)/(4.026069+12.47393),0,1)
    v2=v*v; v4=v2*v2; v=15.5*v4*v2-40.14*v4*v+31.96*v4-6.868*v2*v+.4298*v2+.1191*v-.00232
    v=np.maximum(v,0)**power; lu=(v@np.array([.2126,.7152,.0722],np.float32))[:,None]; v=lu+(v-lu)*sat
    return np.clip(v@M2,0,1).reshape(s)
def expo(x,target,k,lo,hi):
    h=x.shape[0]; b=x[int(h*.28):int(h*.78)]; lu=b@np.array([.2126,.7152,.0722],np.float32); lu=np.minimum(lu,np.percentile(lu,96)); g=np.exp(np.mean(np.log(lu+1e-3))); return float(np.clip((target/g)**k,lo,hi)),float(g)
WBI=np.array([.90,1.0,1.15],np.float32); WBD=np.array([1.0,1.0,1.03],np.float32); WBE=np.array([.96,1.0,1.10],np.float32)
KL=.13; KE=3.0
def awb(x,k):
    h=x.shape[0]; b=np.minimum(x[int(h*.25):int(h*.8)],1.5); m=b.reshape(-1,3).mean(0); g=(m.mean()/m)**k; return (g/(g@np.array([.2126,.7152,.0722]))).astype(np.float32)
def grade(D,L,V):
    day=D*WBI+L*KL*np.array([.94,1.0,1.08],np.float32); e,g=expo(day+V*.02,.52,.82,2.2,18)
    ev=D*np.array([.010,.016,.034],np.float32)+L; e2,g2=expo(ev,.22,.75,.3,6)
    DD=day*e; EE=ev*e2; DD=DD*awb(DD,.42); EE=EE*awb(EE,.22)
    ex=min(1.,.55+.45*e/9)*KE
    return agx((DD+V*ex)*WBD),agx((EE+V*np.array([.010,.016,.034],np.float32)*min(e2,1.6))*WBE,1.16,1.10),(e,g,e2,g2)
def u8(x): 
    r=np.random.default_rng(0).random(x.shape[:2],np.float32)[...,None]-.5; return np.clip(x*255+.5+r*.6,0,255).astype(np.uint8)
def face_maps(N):
    a=(np.arange(N)+.5)/N*2-1; u,v=np.meshgrid(a,a); o=np.ones_like(u)
    # world axes: x right(east) y north z up ; faces in our own order px,nx,py,ny,pz,nz ; image v goes down
    return dict(px=(o,-u,-v),nx=(-o,u,-v),py=(u,o,-v),ny=(-u,-o,-v),pz=(u,v,o),nz=(u,-v,-o))
def cube(img,N):
    H,W=img.shape[:2]; pad=np.concatenate([img[:,-8:],img,img[:,:8]],1); R={}
    for k,(x,y,z) in face_maps(N).items():
        th=np.arctan2(y,x); ph=np.arctan2(z,np.hypot(x,y))  # rendered with yaw=90: centre looks +y
        mx=((-(th-np.pi/2)/(2*np.pi)+.5)%1)*W-.5+8; my=(.5-ph/np.pi)*H-.5
        R[k]=cv2.remap(pad,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC if N>=H*.55 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    return R
def persp(img,yaw,pitch,fov,w,h):
    H,W=img.shape[:2]; f=w/2/np.tan(np.radians(fov/2)); u,v=np.meshgrid(np.arange(w)-w/2+.5,h/2-.5-np.arange(h)); p=np.radians(pitch); yw=np.radians(yaw)
    X=f*np.ones_like(u); Z=v*np.cos(p)+X*np.sin(p); X=X*np.cos(p)-v*np.sin(p); Y=-u
    x=X*np.cos(yw)-Y*np.sin(yw); y=X*np.sin(yw)+Y*np.cos(yw); th=np.arctan2(y,x); ph=np.arctan2(Z,np.hypot(x,y))
    return cv2.remap(img,((((-(th-np.pi/2)/(2*np.pi)+.5)%1)*W-.5)).astype(np.float32),((.5-ph/np.pi)*H-.5).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
if __name__=='__main__':
    n=sys.argv[1]; D,L,V,z=merge(n); a,b,e=grade(D,L,V); print('exp',e)
    a,b=u8(a),u8(b); cv2.imwrite(S+f'out/{n}_day.jpg',a[...,::-1],[1,90]); cv2.imwrite(S+f'out/{n}_eve.jpg',b[...,::-1],[1,90])
    if len(sys.argv)>2:
        y,p,f=map(float,sys.argv[2:5]); cv2.imwrite(S+f'out/{n}_pd.jpg',persp(a,y,p,f,1000,660)[...,::-1],[1,92]); cv2.imwrite(S+f'out/{n}_pe.jpg',persp(b,y,p,f,1000,660)[...,::-1],[1,92])

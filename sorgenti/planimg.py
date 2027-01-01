from comb import *
from percorsi import KAW
from tiles import morb,coperto,ombra
def luci(f):
    A=load(S+f'exr/{f}.exr'); a=np.clip(F(A['Denoising Albedo']),0,1); n=np.clip(F(A['N']),-1,1); env=F(A['Environment']); em=F(A['Emission'])
    d=denoise(np.maximum(F(A['Combined_day'])-env,0),albedo=a,normal=n,hdr=True); l=denoise(np.maximum(F(A['Combined_lamp'])-em,0),albedo=a,normal=n,hdr=True)+em; return (d*WBI+l*KL*1.6)*ombra(coperto(A,a,n),n)
x=luci('plan'); e,_=expo(x,.60,.8,1.5,22); w=awb(x*e,.62 if KAW else .4); fin=lambda x:u8(np.clip(morb(x*e*w*.95*np.array([1.03,1,1.03],np.float32),2.0,1.02,1.16,10.) if KAW else agx(x*e*w,1.12,1.14),0,1))[...,::-1]; y=fin(x); cv2.imwrite(S+'out/plan_top.png',y); print(y.shape,e)
from planrett import px   # il riquadro della cameretta a 3 e 6 anni, con la stessa esposizione
for k in (3,6):
    z=fin(luci(f'plan{k}')); r0,r1,c0,c1=px(); o=y.copy(); o[r0+3:r1-3,c0+3:c1-3]=z[r0+3:r1-3,c0+3:c1-3]; cv2.imwrite(S+f'out/plan_top_{k}.png',o)

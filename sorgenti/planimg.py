from comb import *
A=load(S+'exr/plan.exr'); a=np.clip(F(A['Denoising Albedo']),0,1); n=np.clip(F(A['N']),-1,1); env=F(A['Environment']); em=F(A['Emission'])
d=denoise(np.maximum(F(A['Combined_day'])-env,0),albedo=a,normal=n,hdr=True); l=denoise(np.maximum(F(A['Combined_lamp'])-em,0),albedo=a,normal=n,hdr=True)+em
x=d*WBI+l*KL*1.6; e,_=expo(x,.60,.8,1.5,22); y=agx(x*e*awb(x*e,.4),1.12,1.14); cv2.imwrite(S+'out/plan_top.png',u8(np.clip(y,0,1))[...,::-1]); print(y.shape,e)

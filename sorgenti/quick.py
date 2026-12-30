import sys; from comb import *
def q(n):
    A=load(S+f'exr/{n}_A.exr'); a,nn=np.clip(F(A['Denoising Albedo']),0,1),np.clip(F(A['N']),-1,1); V=F(A['Environment']); M=F(A['Emission'])
    D=denoise(np.maximum(F(A['Combined_day'])-V,0),albedo=a,normal=nn,hdr=True); L=denoise(np.maximum(F(A['Combined_lamp'])-M,0),albedo=a,normal=nn,hdr=True)+M; return D,L,V
R=[]
for n in sys.argv[2].split(','):
    D,L,V=q(sys.argv[1]+n); d,e,i=grade(D,L,V); print(n,[round(v,3) for v in i]); d=u8(d); im=np.concatenate([persp(d,yw,-10,92,480,360) for yw in (0,90,180,270)],1); cv2.putText(im,n,(8,24),0,.8,(255,60,60),2); R.append(im)
cv2.imwrite(S+sys.argv[3],np.concatenate(R,0)[...,::-1])

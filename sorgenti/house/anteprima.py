"""anteprima con lo stesso sviluppo delle immagini finali (giorno e sera): python anteprima.py nome x y z yaw pitch fov stanza[,stanza] [largh alt campioni] [file.blend]"""
import sys; sys.path[:0]=['.','..']
import render; from lib import *
a=sys.argv[1:]; n=a[0]; x,y,z,yw,pt,fv=map(float,a[1:7]); w,h,sp=[int(v) for v in a[8:11]] if len(a)>10 else (900,640,16)
bpy.ops.wm.open_mainfile(filepath=B+(a[11] if len(a)>11 else 't.blend')); import fixglass; fixglass.fix(); render.cull(a[7].split(','))
s=render.setup(w,h,sp); s.render.threads=int(os.environ.get('TH','2')); vl=s.view_layers[0]; vl.use_pass_emit=True; vl.use_pass_environment=True; c=render.cam(x,y,z,yw,pano=False,fov=fv,pitch=pt); c.data.clip_start=.01; render.ombre()
s.render.image_settings.media_type='MULTI_LAYER_IMAGE'; s.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; s.render.image_settings.color_depth='16'; f=B+f'exr/an_{n}.exr'; s.render.filepath=f; bpy.ops.render.render(write_still=True)
import tiles as T; from comb import *
A=load(f); os.remove(f); al,nn=np.clip(F(A['Denoising Albedo']),0,1),np.clip(F(A['N']),-1,1); V=F(A['Environment']); M=F(A['Emission']); O=T.coperto(A,al,nn)
D=denoise(np.maximum(F(A['Combined_day'])-V,0),albedo=al,normal=nn,hdr=True); L=denoise(np.maximum(F(A['Combined_lamp'])-M,0),albedo=al,normal=nn,hdr=True)
V=denoise(np.maximum(V,0),albedo=al,hdr=True); np.savez(B+f'exr/an_{n}.npz',D=D,L=L,M=M,V=V,O=O,N=nn)
G=T.stats(D,L+M,V); print(n,'e',G['e']); o=T.ombra(O,nn); d,e=T.finish(D*o,L*o+M,V,G); cv2.imwrite(B+f'out/an_{n}.jpg',np.concatenate([d,e],1)[...,::-1],[1,92])

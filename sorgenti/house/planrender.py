import sys; sys.path.insert(0,'.')
import render,time; from lib import *
bpy.ops.wm.open_mainfile(filepath=B+'house.blend'); import fixglass; fixglass.fix(); s=bpy.context.scene
TUTTE=set(o.get('room') for o in s.objects if o.get('room'))-{'neo3','neo6'}; render.cull(TUTTE)
X0,X1,Y0,Y1=-.6,18.5,-2.6,8.5; PX=66
render.setup(int((Y1-Y0)*PX),int((X1-X0)*PX),16); s.cycles.sample_clamp_indirect=3
c=render.cam(0,0,2,0,pano=False); d=c.data; d.type='ORTHO'; d.ortho_scale=X1-X0; d.clip_start=.001
c.matrix_world=Matrix(((0,-1,0,(X0+X1)/2),(1,0,0,(Y0+Y1)/2),(0,0,1,2.05),(0,0,0,1)))
s.render.image_settings.media_type='MULTI_LAYER_IMAGE'; s.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; s.render.image_settings.color_depth='16'; s.render.image_settings.exr_codec='NONE'
vl=s.view_layers[0]; vl.use_pass_emit=True; vl.use_pass_environment=True; render.ombre(); t=time.time()
import pano
for f,rm,q in (('plan',TUTTE,None),*((f'plan{e}',TUTTE-{'neonata'}|{f'neo{e}'},((3.0-Y0)/(Y1-Y0),(5.85-Y0)/(Y1-Y0),(-.25-X0)/(X1-X0),(2.75-X0)/(X1-X0))) for e in (3,6))):
    render.cull(rm); pano.bordo(s,q); s.render.filepath=B+f'exr/{f}.exr'; bpy.ops.render.render(write_still=True); print(f,round(time.time()-t),flush=True)

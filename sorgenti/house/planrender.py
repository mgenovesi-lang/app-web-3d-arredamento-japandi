import sys; sys.path.insert(0,'.')
import render,time; from lib import *
bpy.ops.wm.open_mainfile(filepath=B+'house.blend'); import fixglass; fixglass.fix(); s=bpy.context.scene
render.cull([o.get('room') for o in s.objects if o.get('room')])
X0,X1,Y0,Y1=-.6,18.5,-2.6,8.5; PX=66
render.setup(int((Y1-Y0)*PX),int((X1-X0)*PX),16); s.cycles.sample_clamp_indirect=3
c=render.cam(0,0,2,0,pano=False); d=c.data; d.type='ORTHO'; d.ortho_scale=X1-X0; d.clip_start=.001
c.matrix_world=Matrix(((0,-1,0,(X0+X1)/2),(1,0,0,(Y0+Y1)/2),(0,0,1,2.05),(0,0,0,1)))
s.render.image_settings.media_type='MULTI_LAYER_IMAGE'; s.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; s.render.image_settings.color_depth='16'; s.render.image_settings.exr_codec='NONE'
vl=s.view_layers[0]; vl.use_pass_emit=True; vl.use_pass_environment=True; s.render.filepath=B+'exr/plan.exr'; t=time.time(); bpy.ops.render.render(write_still=True); print('plan',round(time.time()-t))

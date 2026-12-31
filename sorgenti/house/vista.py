"""viste di prova con obiettivo normale: python vista.py nome x y z yaw pitch fov stanza[,stanza] [largh alt campioni] [file.blend]"""
import sys; sys.path.insert(0,'.')
import render; from lib import *
a=sys.argv[1:]; n=a[0]; x,y,z,yw,pt,fv=map(float,a[1:7]); w,h,sp=[int(v) for v in a[8:11]] if len(a)>10 else (900,640,24)
bpy.ops.wm.open_mainfile(filepath=B+(a[11] if len(a)>11 else 't.blend')); import fixglass; fixglass.fix(); render.cull(a[7].split(','))
s=render.setup(w,h,sp); s.render.threads=2; s.cycles.use_denoising=True; s.view_settings.exposure=.9; c=render.cam(x,y,z,yw,pano=False,fov=fv,pitch=pt); c.data.clip_start=.01
s.render.image_settings.media_type='IMAGE'; s.render.image_settings.file_format='PNG'; s.render.filepath=B+f'out/p_{n}.png'; bpy.ops.render.render(write_still=True)

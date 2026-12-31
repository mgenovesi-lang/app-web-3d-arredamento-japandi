import sys; sys.path.insert(0,'.')
import render,time,json; from lib import *
# GL cube faces: forward, right (u+), up (v-)
FACES=dict(px=((1,0,0),(0,0,-1),(0,1,0)),nx=((-1,0,0),(0,0,1),(0,1,0)),py=((0,1,0),(1,0,0),(0,0,-1)),ny=((0,-1,0),(1,0,0),(0,0,1)),pz=((0,0,1),(1,0,0),(0,1,0)),nz=((0,0,-1),(-1,0,0),(0,1,0)))
OV=32
def bordo(s,q):   # q=(x0,x1,y0,y1) in frazioni, y dall'alto; None = tutta l'immagine
    r=s.render; r.use_border=q is not None; r.use_crop_to_border=False
    if q: r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=q[0],q[1],1-q[3],1-q[2]
def go(name,x,y,rooms,z=1.5,WA=2048,SA=18,N=2048,SB=4,out=B+'exr/',mode='AB',faces=None,qa=None,qf={}):
    os.makedirs(out,exist_ok=True); s=bpy.context.scene; s.render.image_settings.media_type='MULTI_LAYER_IMAGE'
    s.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; s.render.image_settings.color_depth='16'; s.render.image_settings.exr_codec='NONE'
    vl=s.view_layers[0]; vl.use_pass_emit=True; vl.use_pass_environment=True; render.cull(rooms)
    if 'A' in mode:
        render.setup(WA,WA//2,SA); render.ombre(False); render.cam(x,y,z,90)
        bordo(s,qa); s.render.filepath=out+name+'_A.exr'; t=time.time(); bpy.ops.render.render(write_still=True); print(name,'A',round(time.time()-t,1),flush=True)
    if 'B' in mode:
        t=time.time(); render.setup(N+2*OV,N+2*OV,SB,groups=False); render.ombre(); s.cycles.max_bounces=1; s.cycles.diffuse_bounces=0; s.cycles.glossy_bounces=1; s.cycles.transmission_bounces=0; s.cycles.volume_bounces=0; s.cycles.use_adaptive_sampling=False  # 1 riflesso: gli specchi mostrano cio' che riflettono
        cam=render.cam(x,y,z,0,pano=False,fov=math.degrees(2*math.atan((N+2*OV)/N)))
        L=[o for o in s.objects if o.type=='LIGHT' and not o.hide_render]
        for o in L: o.hide_render=True
        sm=s.world.cycles.sampling_method; s.world.cycles.sampling_method='NONE'
        for k,(f,r,u) in FACES.items():
            if faces and k not in faces: continue
            n=N//2 if k=='pz' else N; s.render.resolution_x=s.render.resolution_y=n+2*OV; cam.data.angle=2*math.atan((n+2*OV)/n)
            r=[-v for v in r]; M=Matrix(((r[0],u[0],-f[0],x),(r[1],u[1],-f[1],y),(r[2],u[2],-f[2],z),(0,0,0,1))); cam.matrix_world=M
            q=qf.get(k); bordo(s,q and (1-q[1],1-q[0],q[2],q[3])); s.render.filepath=out+f'{name}_{k}.exr'; bpy.ops.render.render(write_still=True)
        for o in L: o.hide_render=False
        bordo(s,None); s.world.cycles.sampling_method=sm; print(name,'B',round(time.time()-t,1),flush=True)

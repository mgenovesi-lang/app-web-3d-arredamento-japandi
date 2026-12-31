from lib import *
import time
def setup(w=1024,h=512,spp=32,groups=True,pano=True):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.adaptive_min_samples=8
    c.max_bounces=5; c.diffuse_bounces=4; c.glossy_bounces=3; c.transmission_bounces=4; c.transparent_max_bounces=8; c.sample_clamp_indirect=4; c.sample_clamp_direct=0; c.caustics_reflective=False; c.caustics_refractive=False; c.blur_glossy=1
    c.use_light_tree=True; c.use_denoising=False; s.render.use_persistent_data=True; s.render.threads_mode='FIXED'; s.render.threads=4
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.film_transparent=False
    vl=s.view_layers[0]
    if groups:
        for g in ('day','lamp'):
            if g not in [x.name for x in vl.lightgroups]: vl.lightgroups.add(name=g)
    vl.cycles.denoising_store_passes=True; vl.use_pass_z=True
    s.view_settings.view_transform='AgX'
    return s
def ombre(si=True,d=.32):
    """passata delle ombre di contatto: quanto ogni punto e' coperto da cio' che gli sta entro d metri"""
    s=bpy.context.scene; s.view_layers[0].use_pass_ambient_occlusion=si; s.world.light_settings.distance=d
def cam(x,y,z=1.55,yaw=0,pano=True,fov=80,pitch=0):
    s=bpy.context.scene; o=bpy.data.objects.get('cam')
    if not o: o=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); s.collection.objects.link(o); s.camera=o
    d=o.data; d.clip_start=.02; d.clip_end=500
    if pano: d.type='PANO'; d.panorama_type='EQUIRECTANGULAR'
    else: d.type='PERSP'; d.angle=math.radians(fov)
    o.location=(x,y,z); o.rotation_euler=(math.radians(90+pitch),0,math.radians(yaw-90)); return o

VIS=dict(studio=['studio','corridoio'],neonata=['neonata','corridoio'],neo3=['neo3','corridoio'],neo6=['neo6','corridoio'],corridoio=['corridoio','studio','neonata','camera','salotto','bagno','attesa'],camera=['camera','corridoio'],salotto=['salotto','cucina','corridoio'],cucina=['cucina','salotto'],bagno=['bagno','corridoio'],wc=['wc','attesa'],attesa=['attesa','wc','sedute','corridoio'],sedute=['sedute','attesa'])
def cull(rooms):
    for o in bpy.context.scene.objects:
        k=o.get('room')
        if k: o.hide_render=k not in rooms and not (k=='neonata' and o.type=='LIGHT' and o.data.type=='AREA' and o.data.cycles.is_portal and ('neo3' in rooms or 'neo6' in rooms))

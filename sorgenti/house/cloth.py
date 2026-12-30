import sys; sys.path.insert(0,'.')
import numpy as np
from lib import *
def sim(name,bodies,sheet,frames=60,sub=7,stiff=8,mass=.4,shrink=0,wrinkle=.0):
    reset(); s=bpy.context.scene; s.frame_start=1; s.frame_end=frames; m=mat('m')
    for b in bodies:
        o=soft(*b[:6],m,r=b[6],puff=b[7] if len(b)>7 else .01,n=16); bpy.context.view_layer.objects.active=o; o.modifiers.new('c','COLLISION'); o.collision.thickness_outer=.008; o.collision.cloth_friction=25
    f=box(-4,-4,-.1,4,4,0,m,bev=0); f.modifiers.new('c','COLLISION'); f.collision.thickness_outer=.006; f.collision.cloth_friction=30
    x0,y0,x1,y1,z,res,rot=sheet; nx,ny=int((x1-x0)/res),int((y1-y0)/res); bm=bmesh.new(); g=[]
    cx,cy=(x0+x1)/2,(y0+y1)/2; ca,sa=math.cos(math.radians(rot)),math.sin(math.radians(rot))
    for j in range(ny+1):
        for i in range(nx+1):
            x,y=x0+(x1-x0)*i/nx-cx,y0+(y1-y0)*j/ny-cy; zz=z+wrinkle*noise.noise(Vector((x*3,y*3,1)))
            g.append(bm.verts.new((cx+x*ca-y*sa,cy+x*sa+y*ca,zz)))
    for j in range(ny):
        for i in range(nx): bm.faces.new((g[j*(nx+1)+i],g[j*(nx+1)+i+1],g[(j+1)*(nx+1)+i+1],g[(j+1)*(nx+1)+i]))
    o=_f(bm,m); c=o.modifiers.new('cl','CLOTH'); st=c.settings; st.quality=sub; st.mass=mass; st.tension_stiffness=stiff; st.compression_stiffness=stiff; st.shear_stiffness=3; st.bending_stiffness=.25; st.air_damping=2; st.shrink_min=shrink
    c.collision_settings.collision_quality=3; c.collision_settings.use_self_collision=False; c.collision_settings.distance_min=.006
    for f_ in range(1,frames+1): s.frame_set(f_)
    ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); co=np.array([v.co for v in ev.vertices]); np.savez(os.path.join(os.path.dirname(os.path.abspath(__file__)),f'cloth_{name}.npz'),co=co,nx=nx,ny=ny,w=x1-x0,h=y1-y0); print(name,co.min(0).round(2),co.max(0).round(2))
def _f(bm,m):
    me=bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free(); return link(me,'cloth')
W={'bed':lambda:sim('bed',[(-1.0,-.8,.1,1.0,.8,.50,.07,.01)],(-1.05,-1.16,.42,1.16,.60,.028,0),70,wrinkle=.05,shrink=-.05),   # x: foot(-) -> head(+)
 'throw':lambda:sim('throw',[(-1.0,-.8,.1,1.0,.8,.545,.07,.01)],(-1.0,-1.12,-.25,1.1,.66,.026,4),60,wrinkle=.06,stiff=5,shrink=-.03),
 'kid':lambda:sim('kid',[(-.85,-.4,.0,.85,.4,.30,.05,.01)],(-.9,-.6,.35,.6,.38,.022,2),60,wrinkle=.05,shrink=-.05),
 'sofa':lambda:sim('sofa',[(-.9,-.45,.0,.9,.45,.43,.06,.01),(-.12,.2,.3,.9,.45,.72,.07,.01)],(-.1,-.75,.55,.75,.76,.024,-6),70,wrinkle=.05,stiff=5)}
W[sys.argv[1]]()

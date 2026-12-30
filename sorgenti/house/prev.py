import sys; sys.path.insert(0,'.')
from lib import *; import scene,pano,nodes,render,time
t=time.time(); scene.make(['sedute','attesa']); print('fatto',round(time.time()-t))
bpy.ops.wm.save_as_mainfile(filepath=B+'t.blend')

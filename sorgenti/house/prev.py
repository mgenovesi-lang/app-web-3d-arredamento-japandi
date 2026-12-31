"""scena di prova con poche stanze: python prev.py studio neonata"""
import sys; sys.path.insert(0,'.')
from lib import *; import scene,time
t=time.time(); scene.make(sys.argv[1:]); print('fatto',round(time.time()-t))
bpy.ops.wm.save_as_mainfile(filepath=B+'t.blend')

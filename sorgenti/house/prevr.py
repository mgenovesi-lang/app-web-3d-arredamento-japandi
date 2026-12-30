import sys; sys.path.insert(0,'.')
from lib import *; import pano,nodes
bpy.ops.wm.open_mainfile(filepath=B+'t.blend')
for n in sys.argv[1:]:
    x,y,r,_=nodes.N[n]; pano.go('q_'+n,x,y,r,WA=1024,SA=10,mode='A')

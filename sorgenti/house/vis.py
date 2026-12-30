import sys; sys.path.insert(0,'.')
from lib import *; import nodes
from collections import Counter
bpy.ops.wm.open_mainfile(filepath=B+'house.blend'); s=bpy.context.scene
for o in s.objects: o.hide_viewport=False
dg=bpy.context.evaluated_depsgraph_get(); print('NODE rooms',Counter(o.get('room') for o in s.objects))
N=90; W=int(sys.argv[1])
for z,(k,(x,y,r,_)) in enumerate(nodes.N.items()):
    if z%3!=W: continue
    e=Vector((x,y,1.5)); C=Counter()
    for i in range(N*2):
        for j in range(-19,19):
            a=2*math.pi*i/(N*2); b=math.radians(j*2.2); d=Vector((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b))); o=e
            for _ in range(5):
                h,p,n,q,ob,m=s.ray_cast(dg,o,d)
                if not h: break
                rm=ob.get('room')
                if rm and rm not in r: C[rm]+=1
                mt=ob.data.materials[0].name if ob.type=='MESH' and ob.data.materials and ob.data.materials[0] else ''
                if mt.startswith(('sheer','glass')): o=p+d*.002; continue
                break
    print('NODE',k,'mancano',dict(C),flush=True)

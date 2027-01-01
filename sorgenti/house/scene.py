import sys,time,pickle; sys.path.insert(0,'.')
import lib; from lib import *
def make(only=None):
    reset(); import shell,rooms,stile
    if stile.KAW: import cozy   # disegna al posto dei modelli scaricati
    shell.build_shell(); shell.world(); shell.portals()
    seen=set(bpy.data.objects.keys())
    for n,f in rooms.ALL.items():
        if only and n not in only: continue
        t=time.time()
        try: f()
        except Exception:
            import traceback; print('ERR',n,'\n'.join(traceback.format_exc().split('\n')[-9:])); STACK[1:]=[]
        for k in bpy.data.objects.keys():
            if k not in seen: bpy.data.objects[k]['room']=n; seen.add(k)
        print(n,len(bpy.data.objects),round(time.time()-t,1),flush=True)
    # purge props parked below the floor / zero scaled
    for o in list(bpy.context.scene.collection.objects):
        if o.type=='MESH' and (o.matrix_world.translation.z<-5 or o.matrix_world.to_scale().x<.005): bpy.data.objects.remove(o)
if __name__=='__main__':
    make(); bpy.ops.wm.save_as_mainfile(filepath=B+'house.blend'); print('saved',len(bpy.data.objects))

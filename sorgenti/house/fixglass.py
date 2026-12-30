import sys; sys.path.insert(0,'.')
from lib import *; import nodes,render
def fix():
    m=bpy.data.materials['glass']; nt=m.node_tree; f=[n for n in nt.nodes if n.type=='FRESNEL'][0]
    if f.inputs[0].is_linked: return
    ge=nt.nodes.new('ShaderNodeNewGeometry'); io=nt.nodes.new('ShaderNodeMix'); io.data_type='FLOAT'; io.inputs[2].default_value=1.45; io.inputs[3].default_value=1/1.45
    nt.links.new(ge.outputs['Backfacing'],io.inputs[0]); nt.links.new(io.outputs[0],f.inputs[0])
if __name__=='__main__':
    bpy.ops.wm.open_mainfile(filepath=B+'house.blend'); s=bpy.context.scene; dg=bpy.context.evaluated_depsgraph_get()
    P=[]
    for o in s.objects:
        if o.name.startswith('pane') and o.type=='MESH':
            v=[o.matrix_world@w.co for w in o.data.vertices]; c=sum(v,Vector())/len(v); n=(o.matrix_world.to_3x3()@o.data.polygons[0].normal).normalized(); P.append((o,v,n))
    for k,(x,y,r,_) in nodes.N.items():
        e=Vector((x,y,1.5)); bad=0; tot=0; worst=0
        for o,v,n in P:
            for i in range(12):
                for j in range(12):
                    a,b=(i+.5)/12,(j+.5)/12; q=(v[0]*(1-a)+v[1]*a)*(1-b)+(v[3]*(1-a)+v[2]*a)*b; d=q-e; l=d.length; d/=l; cs=d.dot(n); 
                    h,p,nn,ii,ob,m=s.ray_cast(dg,e,d); g=0
                    while h and (p-e).length<l-.01 and ob.data.materials and ob.data.materials[0] and ob.data.materials[0].name.startswith('sheer'): h,p,nn,ii,ob,m=s.ray_cast(dg,p+d*.002,d)
                    if h and (p-e).length<l-.01: continue
                    tot+=1; ang=math.degrees(math.acos(min(1,abs(cs)))); 
                    if cs>0 and ang>41.8: bad+=1; worst=max(worst,ang)
        print('NODE',k,'visti',tot,'specchio',bad,round(worst))

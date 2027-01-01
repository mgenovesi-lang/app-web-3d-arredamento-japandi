"""la stanza come una casetta: vista isometrica, pareti spesse solo sul fondo, pedana tonda, luce morbida
python casetta.py [stanza[:lato] ...]   lati 0..3 = angolo da cui si guarda (si gira di 90 gradi); senza nomi: tutte, tutti i lati
variabili: FILE (file .blend), PROVA=1 (piccola e veloce, in out/cas_<stanza><lato>.jpg)"""
import sys,os,math,time; sys.path[:0]=['.','..']
import numpy as np
import render,stile; from lib import *; from lib import _finish
from contorni import *
# (stanze, angolo basso, angolo alto, lato a cui appartiene o None = sempre in vista)
GRUPPI=[('neo3',(.70,4.73,-.01),(2.46,5.62,1.62),None),                       # letto a casetta
        ('neonata neo3 neo6',(1.5,4.9,1.75),(2.1,5.5,3.2),2),                 # giostrina
        ('sedute',(13.5,-1.25,-.02),(14.87,.12,1.75),None)]                   # tenda dei giochi
def sospesi(N,BB,E):
    """oggetti rimasti a mezz'aria vicino a una parete tolta: non toccano terra, ne' una parete di fondo, ne' altro che ci arrivi"""
    lo=np.array([BB[o.name][0] for o in N]); hi=np.array([BB[o.name][1] for o in N]); m=(lo+hi)/2; ok=(lo[:,2]<.15)|(hi[:,2]>HT); vic=np.zeros(len(N),bool)
    for e in E:
        a,u,f=[np.array(e[k]) for k in 'auf']; d=np.min([-(np.stack([X,Y],1)-a)@f for X in (lo[:,0],hi[:,0]) for Y in (lo[:,1],hi[:,1])],0); t=(m[:,:2]-a)@u; q=(t>-.1)&(t<e['L']+.1)
        if e['dietro']: ok|=q&(d<np.where((hi-lo).max(1)>.2,.10,.03))
        else: vic|=q&(d<.12)
    while True:
        I,R=np.where(ok)[0],np.where(~ok)[0]; t=((lo[R][:,None]-.012<=hi[I][None])&(hi[R][:,None]+.012>=lo[I][None])).all(-1).any(1) if len(R) else np.zeros(0,bool)
        if not t.any(): break
        ok[R[t]]=True
    # un pezzo sospeso se ne va con tutto quello che lo tocca
    via=~ok&vic
    while True:
        I,R=np.where(via)[0],np.where(~ok&~via)[0]; t=((lo[R][:,None]-.012<=hi[I][None])&(hi[R][:,None]+.012>=lo[I][None])).all(-1).any(1) if len(R) and len(I) else np.zeros(0,bool)
        if not t.any(): break
        via[R[t]]=True
    return [N[i] for i in np.where(via)[0]]
def main(av):
    prova=bool(os.environ.get('PROVA')); N=int(os.environ.get('LATO','560' if prova else '1600'))
    bpy.ops.wm.open_mainfile(filepath=B+os.environ.get('FILE','house.blend')); s=bpy.context.scene; import fixglass; fixglass.fix()
    col=bpy.data.collections.new('casetta'); s.collection.children.link(col); dg=bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update()
    def bb(o): C=[o.matrix_world@Vector(c) for c in o.bound_box]; return Vector([min(c[i] for c in C) for i in range(3)]),Vector([max(c[i] for c in C) for i in range(3)])
    BB={o.name:bb(o) for o in s.objects if o.type=='MESH'}; fisso=[o for o in s.objects if not o.get('room')]
    wm=bpy.data.materials['wallm']; fl=bpy.data.materials['floorm']; sk=mat('zocc','#fff3e2',.6) if 'zocc' not in MATS else MATS['zocc']; bordo=mat('bordo','#fff1e0',.7); terra=bpy.data.materials.new('terra'); terra.use_nodes=True; pb=terra.node_tree.nodes['Principled BSDF']; pb.inputs['Base Color'].default_value=srgb('#fbf1e2'); pb.inputs['Roughness'].default_value=1; pb.inputs['Specular IOR Level'].default_value=0
    def metti(ob): s.collection.objects.unlink(ob); col.objects.link(ob); return ob
    def solido(P,z0,z1,m,nome,r=.03,buchi=()):
        bm=bmesh.new(); a=[bm.verts.new((*p,z0)) for p in P]; f=bm.faces.new(a if area(P)<0 else a); f.normal_update(); bmesh.ops.triangulate(bm,faces=[f],ngon_method='EAR_CLIP'); e=bmesh.ops.extrude_face_region(bm,geom=bm.faces[:]); bmesh.ops.translate(bm,verts=[v for v in e['geom'] if isinstance(v,bmesh.types.BMVert)],vec=(0,0,z1-z0)); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
        ob=metti(_finish(bm,nome,m))
        for i,(c,d,g_) in enumerate(buchi):   # aperture: scatole sottratte
            k=bmesh.new(); bmesh.ops.create_cube(k,size=1); M=Matrix.Translation(c)@Matrix.Rotation(g_,4,'Z')@Matrix.Diagonal((*d,1)); bmesh.ops.transform(k,matrix=M,verts=k.verts); q=metti(_finish(k,'buco',m)); q.hide_render=True; x=ob.modifiers.new('b%d'%i,'BOOLEAN'); x.operation='DIFFERENCE'; x.object=q; x.solver='EXACT'
        v=ob.modifiers.new('v','BEVEL'); v.width=r; v.segments=5; v.limit_method='ANGLE'; v.angle_limit=math.radians(25); w=ob.modifiers.new('w','WEIGHTED_NORMAL'); ob.data.shade_smooth(); return ob
    def pedana(P):
        r=.05; bm=bmesh.new(); an=[(0,-PED)]+[(-r+r*math.cos(t),-.001-r+r*math.sin(t)) for t in [math.pi/2*i/7 for i in range(8)]]; G=[[bm.verts.new((*p,z)) for p in orlo(P,SP+d)] for d,z in an]; n=len(P)
        for u,v in zip(G,G[1:]): [bm.faces.new((u[i],u[(i+1)%n],v[(i+1)%n],v[i])) for i in range(n)]
        f=bm.faces.new(G[-1]); f.normal_update(); bmesh.ops.triangulate(bm,faces=[f],ngon_method='EAR_CLIP'); ob=metti(_finish(bm,'pedana',bordo)); ob.data.shade_smooth(); ob.modifiers.new('w','WEIGHTED_NORMAL').keep_sharp=True; ob.data.set_sharp_from_angle(angle=math.radians(40)); return ob
    def pav(P,z,m,n):   # contorni anche rientranti: triangoli, non un poligono solo
        bm=bmesh.new(); f=bm.faces.new([bm.verts.new((*p,z)) for p in P]); f.normal_update(); bmesh.ops.triangulate(bm,faces=[f],ngon_method='EAR_CLIP'); l=bm.loops.layers.uv.verify()
        for f in bm.faces:
            for q in f.loops: q[l].uv=(q.vert.co.x,q.vert.co.y)
        return _finish(bm,n,m,uv=False)
    s.world.node_tree.nodes.clear(); nt=s.world.node_tree; bg=nt.nodes.new('ShaderNodeBackground'); wo=nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],wo.inputs[0]); tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],sx.inputs[0]); nt.links.new(sx.outputs[2],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0])
    rp.color_ramp.elements[0].color=srgb('#f3d8c6'); rp.color_ramp.elements[1].color=srgb('#fff4e6'); rp.color_ramp.elements[1].position=.8; bg.inputs[1].default_value=.80; s.world.lightgroup='day'
    sole=[o for o in s.objects if o.type=='LIGHT' and o.data.type=='SUN'][0]; sole.data.angle=math.radians(24); sole.data.energy=2.5; sole.data.color=srgb('#ffe6c6')[:3]
    lavori=[]
    for a in av or STANZE: n,_,k=a.partition(':'); lavori+=[(n,int(i)) for i in (k.split(',') if k else '0123')]
    for nome,lato in lavori:
        t0=time.time(); z=Z[nome]; P=z.get('C',z['P']); n=len(P); g=math.radians(lati(nome)[lato]); c=Vector((math.cos(g),math.sin(g)))
        for o in list(col.objects): bpy.data.objects.remove(o)
        E=[]
        for i in range(n):
            a,b=Vector(P[i]),Vector(P[(i+1)%n]); u=(b-a).normalized(); f=Vector((u.y,-u.x)); E.append(dict(a=a,u=u,f=f,L=(b-a).length,dietro=f.dot(c)>.12,A=z['A'].get(i,[]),T=z['T'].get(i,0),h=MUR if i in z.get('B',()) else HT))
        est=orlo(P,SP); W=lambda p:Vector((p[0],p[1]))
        # pareti di fondo: una striscia continua per ogni serie di lati consecutivi
        i0=next(i for i in range(n) if E[i]['dietro'] and not E[i-1]['dietro']); serie=[]; cur=[]
        for k in range(n):
            i=(i0+k)%n
            if cur and E[i]['h']!=E[cur[-1]]['h']: serie.append(cur); cur=[]
            if E[i]['dietro']: cur.append(i)
            elif cur: serie.append(cur); cur=[]
        if cur: serie.append(cur)
        ang=lambda e:math.atan2(e['u'].y,e['u'].x)
        for S_ in serie:
            a,b=E[S_[0]],E[S_[-1]]; dentro=[tuple(P[i]) for i in S_]+[tuple(P[(S_[-1]+1)%n])]; fuori=[tuple(a['a']+a['f']*SP)]+[est[i] for i in S_[1:]]+[tuple(Vector(dentro[-1])+b['f']*SP)]
            bu=[((*(E[i]['a']+E[i]['u']*(t0_+t1_)/2+E[i]['f']*SP/2),(zb+zt)/2-(.05 if zb==0 else 0)),(t1_-t0_,SP*1.6,zt-zb+(.1 if zb==0 else 0)),ang(E[i])) for i in S_ for t0_,t1_,zb,zt in E[i]['A']]
            q=solido(dentro+fuori[::-1],0,a['h'],wm,'parete',.035,bu); q.data.materials.append(bordo)
            for f_ in q.data.polygons:
                m_=f_.center; f_.material_index=0 if abs(f_.normal.z)<.5 and any(f_.normal.xy.dot(-E[i]['f'])>.9 and abs((m_.xy-E[i]['a']).dot(E[i]['f']))<.01 for i in S_) else 1
            for i in S_:
                e=E[i]; x=0
                with at(e['a'].x,e['a'].y,0,math.degrees(ang(e))):
                    for q0,q1 in [(p,q) for p,q in zip([0]+[w[1] for w in sorted(e['A']) if w[2]==0],[w[0] for w in sorted(e['A']) if w[2]==0]+[e['L']]) if q-p>.05]: metti(box(q0,0,0,q1,.016,.085,sk,bev=.006,seg=3))
        pedana(P); metti(pav(P,0,fl,'pavimento'))
        if nome in('bagno','wc'): metti(pav(P,.004,bpy.data.materials['pavb'],'pavimento2'))
        metti(poly([(-60,-60),(80,-60),(80,80),(-60,80)],-PED-.002,terra,name='terra'))
        for q in z.get('M',()): solido(rett(*q),0,MUR,bordo,'muretto',.03)
        # cosa si vede
        seg=lambda p,e:(p-e['a']-e['u']*min(max((p-e['a']).dot(e['u']),0),e['L'])).length   # distanza dal tratto di parete
        T_=[o for o in s.objects if o.type=='MESH' and o.get('room')==nome and o.name.startswith('curtain')]   # la tenda segue la sua parete, tutta intera
        tenda=bool(T_) and min(E,key=lambda e:seg(sum(((BB[o.name][0]+BB[o.name][1])/2 for o in T_),Vector((0,0,0))).xy/len(T_),e))['dietro']; vuoti=[]
        for o in s.objects: o.hide_render=False
        render.cull([nome]); tolti=0
        for o in s.objects:
            if o.name in col.objects: o.hide_render=o.name.startswith('buco'); continue
            if o.type=='LIGHT': o.hide_render=o.hide_render or o.data.type=='AREA' and getattr(o.data.cycles,'is_portal',False) if o is not sole else False; continue
            if o.type!='MESH' or o.hide_render: continue
            lo,hi=BB[o.name]; m=(lo+hi)/2; p=Vector((m.x,m.y)); v=True
            if not o.get('room'):   # infissi: solo quelli delle aperture sul fondo
                v=False
                if not o.name.startswith(('w_','floor','ceil','skirt','fl_','balcony','rail','bars','seal')):
                    for e in E:
                        if not e['dietro'] or e['h']<HT: continue
                        d=p-e['a']; x,y=d.dot(e['u']),d.dot(e['f'])
                        for t0_,t1_,zb,zt in e['A']:
                            if t0_-.12<x<t1_+.12 and -.62<y<SP+.1 and lo.z>zb-.15 and hi.z<zt+.15: v=True
            else:
                if lo.z>HT-.12: v=False                     # lampadari, cavi, faretti
                if o.name.startswith('appesa') and min(seg(Vector(o['centro']),e) for e in E if e['dietro'])>.45: v=False
                if o.name.startswith('pianta'): o.hide_render=False; continue
                if not dentro_(p,P,.25): v=False
                if nome=='wc' and 12.1<lo.x and hi.x<12.25 and hi.z>2: v=False      # fodera del tramezzo: qui e' un muretto
                if o in T_: o.hide_render=not tenda; v=tenda
                g_=next((q for q in GRUPPI if nome in q[0].split() and all(u-.01<w<v_+.01 for u,w,v_ in zip(q[1],m,q[2])) and hi.z<q[2][2]+.05),None)
                if g_ and not o.name.startswith(('curtain','termo','mural')): v=g_[3] is None or E[g_[3]]['dietro']; o.hide_render=not v; tolti+=not v; continue   # cose che stanno insieme: tutte o nessuna
                db=min(seg(p,e) for e in E if e['dietro']); attaccato=min([min((Vector((q,r))-e['a']).dot(-e['f']) for q in (lo.x,hi.x) for r in (lo.y,hi.y)) for e in E if e['dietro'] and -.1<(p-e['a']).dot(e['u'])<e['L']+.1] or [9])<.09   # appeso a una parete di fondo
                for e in E:
                    if e['dietro'] or o in T_: continue
                    y=min((Vector((q,r))-e['a']).dot(-e['f']) for q in (lo.x,hi.x) for r in (lo.y,hi.y)); yc=-(p-e['a']).dot(e['f']); x=(p-e['a']).dot(e['u'])
                    if not -.3<x<e['L']+.3 or yc<-.3: continue
                    if yc<-.02 and hi.z>1.05: v=False
                    T=e['T'] if isinstance(e['T'],tuple) else (e['T'],-9,99)
                    if yc<T[0] and T[1]<x<T[2]: v=False
                    if attaccato and (y>.05 or db<.12 and yc>db): continue
                    if lo.z>.92 and yc<.62 or y<.05 and hi.z>1.05 and yc<.30 or o.name.startswith('termo') and yc<.30: v=False
                if not v and o.name.startswith('shelf') and lo.z<.2: vuoti.append((lo,hi))   # mobile tolto: via anche quello che contiene
                if v and o not in T_ and lo.z>1.95 and all(abs((p-e['a']).dot(e['f']))>.45 for e in E if e['dietro']): v=False   # appesi al soffitto
            o.hide_render=not v; tolti+=not v
        vivi=lambda:[o for o in s.objects if o.type=='MESH' and not o.hide_render and o.name not in col.objects]
        for o in vivi():
            lo,hi=BB[o.name]; m=(lo+hi)/2
            if o.get('room') and any(a.x-.03<m.x<b.x+.03 and a.y-.03<m.y<b.y+.03 and m.z<b.z+.35 and hi.z-lo.z<1.2 for a,b in vuoti): o.hide_render=True; tolti+=1
        for o in sospesi(vivi(),BB,E): o.hide_render=True; tolti+=1
        for o in vivi():
            hi=BB[o.name][1]
            if hi.z>HT+.01:                           # doghe e tende: tagliate all'altezza delle pareti
                me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); q=bpy.data.objects.new('taglio',me); q.matrix_world=o.matrix_world.copy(); col.objects.link(q); bm=bmesh.new(); bm.from_mesh(me); iv=q.matrix_world.inverted(); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=iv@Vector((0,0,HT-.02)),plane_no=(iv.to_3x3()@Vector((0,0,1))).normalized(),clear_outer=True); bm.to_mesh(me); bm.free(); o.hide_render=True; q.lightgroup=o.lightgroup; q.visible_shadow=o.visible_shadow
        if os.environ.get('ELENCO'): open(os.environ['ELENCO'],'a').write(f'{nome}{lato} '+' '.join(sorted(o.name for o in s.objects if o.type=='MESH' and not o.hide_render and o.name not in col.objects))+'\n'); continue   # solo la lista, per i confronti
        # camera: dall'alto a 34 gradi, senza prospettiva
        el=math.radians(33); d=Vector((c.x*math.cos(el),c.y*math.cos(el),-math.sin(el))); R_=Vector((c.y,-c.x,0)); U=R_.cross(d); K=[Vector((*p,h)) for p in est for h in (-PED,)]+[Vector((*est[i],HT)) for S_ in serie for i in S_+[(S_[-1]+1)%n]]
        xs,ys=[k.dot(R_) for k in K],[k.dot(U) for k in K]; L=max(max(xs)-min(xs),max(ys)-min(ys))*1.10; C=R_*(max(xs)+min(xs))/2+U*(max(ys)+min(ys))/2-d*30
        cam=render.cam(0,0,2,0,pano=False); cd=cam.data; cd.type='ORTHO'; cd.ortho_scale=L; cd.clip_start=.1; cam.matrix_world=Matrix(((R_.x,U.x,-d.x,C.x),(R_.y,U.y,-d.y,C.y),(R_.z,U.z,-d.z,C.z),(0,0,0,1)))
        sd=(R_*.55-U*.75+d*.9).normalized(); sd=Vector((c.x*.55+R_.x*.62,c.y*.55+R_.y*.62,-.95)).normalized(); sole.rotation_euler=(-sd).to_track_quat('Z','Y').to_euler(); sole.hide_render=False   # da sinistra e dalle spalle di chi guarda
        f=B+f'exr/cas_{nome}{lato}'; NA=N if prova else N//2; s.render.image_settings.media_type='MULTI_LAYER_IMAGE'; s.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; s.render.image_settings.color_depth='16'; s.render.image_settings.exr_codec='NONE'
        render.setup(NA,NA,8 if prova else 32); s.render.threads=int(os.environ.get('TH','4')); vl=s.view_layers[0]; vl.use_pass_emit=True; vl.use_pass_environment=True; render.ombre(prova); s.render.filepath=f+'_A.exr'; bpy.ops.render.render(write_still=True); t1=time.time()
        if not prova:
            render.setup(N,N,6,groups=False); s.render.threads=int(os.environ.get('TH','4')); render.ombre(); cy=s.cycles; cy.max_bounces=1; cy.diffuse_bounces=0; cy.glossy_bounces=1; cy.transmission_bounces=0; cy.use_adaptive_sampling=False; LL=[o for o in s.objects if o.type=='LIGHT' and not o.hide_render]
            for o in LL: o.hide_render=True
            s.render.filepath=f+'_B.exr'; bpy.ops.render.render(write_still=True)
            for o in LL: o.hide_render=False
        open(f+'.done','w').write('1'); print('CASETTA',nome,lato,'A',round(t1-t0),'tot',round(time.time()-t0),'tolti',tolti,flush=True)
if __name__=='__main__': main(sys.argv[1:])

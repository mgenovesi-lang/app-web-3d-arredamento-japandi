import bpy,bmesh,math,os,random
from mathutils import Vector,Matrix,noise
import sys; sys.path.insert(1,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); from percorsi import S as B,O as APP
TEX=B+'assets/tex/'; ART=B+'art/'
random.seed(7)
import stile; from stile import KAW
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear(); _lib.clear()
MATS={}; _lib={}; COZY={}   # COZY: modelli che nella versione kawaii vengono disegnati da cozy.py
# ---------- matrix stack
STACK=[Matrix.Identity(4)]
class at:
    def __init__(s,x=0,y=0,z=0,r=0,rx=0,ry=0,s_=1):
        s.m=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(r),4,'Z')@Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Scale(s_,4)
    def __enter__(s): STACK.append(STACK[-1]@s.m)
    def __exit__(s,*a): STACK.pop()
SROT=-22.2; SORG=(13.31,-0.95)
def sframe(): return at(SORG[0],SORG[1],0,SROT)
# ---------- materials
def _nodes(name):
    m=bpy.data.materials.new(name); m.use_nodes=True
    nt=m.node_tree; nt.nodes.clear()
    o=nt.nodes.new('ShaderNodeOutputMaterial'); p=nt.nodes.new('ShaderNodeBsdfPrincipled')
    nt.links.new(p.outputs[0],o.inputs[0]); return m,nt,p,o
def srgb(h):
    if isinstance(h,str):
        h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
        return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
    return tuple(h)+(1,) if len(h)==3 else h
def mat(name,color='#cccccc',rough=.5,metal=0,spec=.5,emit=None,estr=0,trans=0,alpha=1,sheen=0,bump=0,bscale=200,coat=0,ior=1.45,sss=0):
    if name in MATS: return MATS[name]
    if KAW: color,rough,metal,spec,coat=stile.par(name,color,rough,metal,spec,coat); bump*=.4
    m,nt,p,o=_nodes(name); I=p.inputs
    I['Base Color'].default_value=srgb(color); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal
    I['Specular IOR Level'].default_value=spec; I['Alpha'].default_value=alpha; I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior
    I['Coat Weight'].default_value=coat; I['Sheen Weight'].default_value=sheen
    if emit: I['Emission Color'].default_value=srgb(emit); I['Emission Strength'].default_value=estr
    if bump:
        t=nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=bscale; c=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(c.outputs['Object'],t.inputs['Vector'])
        b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.002; nt.links.new(t.outputs[0],b.inputs['Height']); nt.links.new(b.outputs[0],I['Normal'])
    MATS[name]=m; return m
def img(path,cs='sRGB'):
    i=bpy.data.images.load(path,check_existing=True); i.colorspace_settings.name=cs; return i
def tmat(name,tex,size=1.0,tint=None,sat=1,val=1,rs=1,ro=0,nor=1,rot=0,spec=.5,sheen=0,metal=0,gray=False,trans_l=0,coat=0,con=0):
    """textured material, UV in metres"""
    if name in MATS: return MATS[name]
    if KAW: return pasta(name,tex,size,tint,sat,val,nor,rot,sheen,gray,trans_l)
    m,nt,p,o=_nodes(name); N=nt.nodes.new; L=nt.links.new; I=p.inputs
    uv=N('ShaderNodeUVMap'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/size,)*3; mp.inputs['Rotation'].default_value=(0,0,math.radians(rot)); L(uv.outputs[0],mp.inputs[0])
    d=N('ShaderNodeTexImage'); d.image=img(TEX+tex+'_diff.jpg'); L(mp.outputs[0],d.inputs[0]); c=d.outputs[0]
    h=N('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=0 if gray else sat; h.inputs['Value'].default_value=val; L(c,h.inputs['Color']); c=h.outputs[0]
    if con:
        bc=N('ShaderNodeBrightContrast'); bc.inputs['Contrast'].default_value=con; L(c,bc.inputs[0]); c=bc.outputs[0]
    if tint:
        x=N('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L(c,x.inputs[6]); x.inputs[7].default_value=srgb(tint); c=x.outputs[2]
    L(c,I['Base Color'])
    if os.path.exists(TEX+tex+'_rough.jpg'):
        r=N('ShaderNodeTexImage'); r.image=img(TEX+tex+'_rough.jpg','Non-Color'); L(mp.outputs[0],r.inputs[0])
        ma=N('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; ma.inputs[1].default_value=rs; ma.inputs[2].default_value=ro; ma.use_clamp=True; L(r.outputs[0],ma.inputs[0]); L(ma.outputs[0],I['Roughness'])
    if nor and os.path.exists(TEX+tex+'_nor.jpg'):
        n=N('ShaderNodeTexImage'); n.image=img(TEX+tex+'_nor.jpg','Non-Color'); L(mp.outputs[0],n.inputs[0]); nm=N('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value=nor; L(n.outputs[0],nm.inputs['Color']); L(nm.outputs[0],I['Normal'])
    I['Specular IOR Level'].default_value=spec; I['Sheen Weight'].default_value=sheen; I['Metallic'].default_value=metal; I['Coat Weight'].default_value=coat
    if trans_l:
        t=N('ShaderNodeBsdfTranslucent'); L(c,t.inputs[0]); mx=N('ShaderNodeMixShader'); mx.inputs[0].default_value=trans_l; L(p.outputs[0],mx.inputs[1]); L(t.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0])
    MATS[name]=m; return m
def pasta(name,tex,size=1.,tint=None,sat=1,val=1,nor=1,rot=0,sheen=0,gray=False,trans_l=0):
    """versione morbida di tmat: tinta unita pastello, resta solo un'ombra della trama"""
    m,nt,p,o=_nodes(name); N=nt.nodes.new; L=nt.links.new; I=p.inputs; dis=stile.DISEGNI.get(name)
    uv=N('ShaderNodeUVMap'); mp=N('ShaderNodeMapping'); s_=dis[1] if dis else size; mp.inputs['Scale'].default_value=(1/s_,)*3; mp.inputs['Rotation'].default_value=(0,0,math.radians(rot)); L(uv.outputs[0],mp.inputs[0])
    if dis:
        d=N('ShaderNodeTexImage'); d.image=img(stile.disegno(TEX,dis)); L(mp.outputs[0],d.inputs[0]); L(d.outputs[0],I['Base Color']); nf=dis[2]; f=stile.disegno(TEX,dis,'_nor') if nf else None
    else: I['Base Color'].default_value=srgb(stile.base(TEX,name,tex,tint,sat,val,gray)); nf=stile.RILIEVO.get(tex,0)*min(nor,1.2); f=TEX+tex+'_nor.jpg'
    if nf and os.path.exists(f): n=N('ShaderNodeTexImage'); n.image=img(f,'Non-Color'); L(mp.outputs[0],n.inputs[0]); nm=N('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value=nf; L(n.outputs[0],nm.inputs['Color']); L(nm.outputs[0],I['Normal'])
    I['Roughness'].default_value=.62 if not sheen else .85; I['Specular IOR Level'].default_value=.28; I['Sheen Weight'].default_value=sheen*.5
    if trans_l:
        t=N('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value=I['Base Color'].default_value; dis and L(d.outputs[0],t.inputs[0]); mx=N('ShaderNodeMixShader'); mx.inputs[0].default_value=trans_l; L(p.outputs[0],mx.inputs[1]); L(t.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0])
    MATS[name]=m; return m
def imat(name,path,rough=.6,emit=0,spec=.3,ext='EXTEND'):
    if name in MATS: return MATS[name]
    if KAW: path=stile.immagine(path,'schermo' if emit else 'art')
    m,nt,p,o=_nodes(name); t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(path); t.extension=ext; t.interpolation='Cubic' if not emit else 'Linear'
    p.inputs['Roughness'].default_value=rough; p.inputs['Specular IOR Level'].default_value=spec
    if emit:
        nt.links.new(t.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit; p.inputs['Base Color'].default_value=(.01,.01,.01,1)
    else: nt.links.new(t.outputs[0],p.inputs['Base Color'])
    MATS[name]=m; return m
def paper(name,color='#fff3df',strength=6,emit='#ffcf94',tr=.5):
    """washi: translucent + emission in lamp group"""
    if name in MATS: return MATS[name]
    m,nt,p,o=_nodes(name); N=nt.nodes.new; L=nt.links.new
    p.inputs['Base Color'].default_value=srgb(color); p.inputs['Roughness'].default_value=.9
    p.inputs['Emission Color'].default_value=srgb(emit); p.inputs['Emission Strength'].default_value=strength
    MATS[name]=m; return m
def glass(name='glass',tint='#f4faf8',refl=1.0):
    if name in MATS: return MATS[name]
    m,nt,p,o=_nodes(name); N=nt.nodes.new; L=nt.links.new
    t=N('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=srgb(tint); g=N('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.0; f=N('ShaderNodeFresnel'); f.inputs[0].default_value=1.45
    ge=N('ShaderNodeNewGeometry'); io=N('ShaderNodeMix'); io.data_type='FLOAT'; io.inputs[2].default_value=1.45; io.inputs[3].default_value=1/1.45; L(ge.outputs['Backfacing'],io.inputs[0]); L(io.outputs[0],f.inputs[0])  # lastra sottile: niente riflessione totale dal retro
    lp=N('ShaderNodeLightPath'); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; L(f.outputs[0],mu.inputs[0]); L(lp.outputs['Is Camera Ray'],mu.inputs[1])
    mx=N('ShaderNodeMixShader'); L(mu.outputs[0],mx.inputs[0]); L(t.outputs[0],mx.inputs[1]); L(g.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); nt.nodes.remove(p)
    MATS[name]=m; return m
def sheer(name='sheer',color='#f3eee4',op=.45):
    if name in MATS: return MATS[name]
    m,nt,p,o=_nodes(name); N=nt.nodes.new; L=nt.links.new
    p.inputs['Base Color'].default_value=srgb(color); p.inputs['Roughness'].default_value=.95; p.inputs['Specular IOR Level'].default_value=.1
    tl=N('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=srgb(color); tp=N('ShaderNodeBsdfTransparent')
    a=N('ShaderNodeMixShader'); a.inputs[0].default_value=.55; L(p.outputs[0],a.inputs[1]); L(tl.outputs[0],a.inputs[2])
    b=N('ShaderNodeMixShader'); b.inputs[0].default_value=op; L(tp.outputs[0],b.inputs[1]); L(a.outputs[0],b.inputs[2]); L(b.outputs[0],o.inputs[0])
    MATS[name]=m; return m
# ---------- mesh creation
def _finish(bm,name,mats,smooth=False,uv=True,axis=None,lg=None,uvoff=True):
    if uv:
        l=bm.loops.layers.uv.verify(); bm.normal_update()
        co=[v.co for v in bm.verts]; dims=[max(c[i] for c in co)-min(c[i] for c in co) for i in range(3)]
        ox,oy=(random.random()*3,random.random()*3) if uvoff else (0,0)
        for f in bm.faces:
            n=f.normal; k=max(range(3),key=lambda i:abs(n[i])); ax=[i for i in range(3) if i!=k]
            if axis is not None and axis in ax: u,v=axis,[i for i in ax if i!=axis][0]
            else: u,v=(ax if dims[ax[0]]>=dims[ax[1]] else ax[::-1])
            for lp in f.loops: c=lp.vert.co; lp[l].uv=(c[u]+ox,c[v]+oy)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth: me.shade_smooth()
    for m in (mats if isinstance(mats,(list,tuple)) else [mats]): me.materials.append(m)
    return link(me,name,lg)
def link(me,name,lg=None):
    ob=bpy.data.objects.new(name,me); ob.matrix_world=STACK[-1].copy(); bpy.context.scene.collection.objects.link(ob)
    if lg: ob.lightgroup=lg
    return ob
GEO=bool(os.environ.get('GEO'))
_JR=random.Random(7)
def _addbox(bm,b,bev=0,seg=2,mi=0):
    J=lambda v:v+_JR.uniform(-.00022,.00022)
    x0,y0,z0,x1,y1,z1=map(J,b)
    t=bmesh.new(); r=bmesh.ops.create_cube(t,size=1)
    for v in t.verts: v.co=Vector(((x0+x1)/2+v.co.x*(x1-x0),(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0)))
    if KAW and bev>0:
        d_=sorted((abs(x1-x0),abs(y1-y0),abs(z1-z0))); bev=max(bev,min(.40*d_[0],.16*d_[1],.030)); seg=max(seg,4 if bev>.006 else 3 if bev>.003 else 2)
    if GEO: bev=0
    bev=min(bev,.45*min(abs(x1-x0),abs(y1-y0),abs(z1-z0)))
    if bev>0: bmesh.ops.bevel(t,geom=t.edges[:],offset=bev,segments=seg,profile=.5,affect='EDGES')
    return t
def merge(bm,t,mi=0):
    mp={v:bm.verts.new(v.co) for v in t.verts}
    for f in t.faces:
        nf=bm.faces.new([mp[v] for v in f.verts]); nf.material_index=mi
    t.free()
ANTE={'oak','front','lk#fff0dc','walnut'}
def _ante(L,m,name):
    """kawaii: ante e frontali dei cassetti hanno un riquadro tondo in rilievo"""
    if not KAW or GEO or name not in('box','boxes') or isinstance(m,(list,tuple)) or m.name not in ANTE: return
    for b in L:
        d=[abs(b[i+3]-b[i]) for i in range(3)]; k=0 if d[0]<d[1] else 1; o=1-k
        if not(.0105<d[k]<.027 and d[o]>.15 and d[2]>.12): continue
        lo=[min(b[i],b[i+3]) for i in range(3)]; hi=[max(b[i],b[i+3]) for i in range(3)]; q=min(.050,.20*min(d[o],d[2])); lo[k]-=.007; hi[k]+=.007; lo[o]+=q; hi[o]-=q; lo[2]+=q; hi[2]-=q
        tondo(_finish(_addbox(None,(*lo,*hi),.011,5),'box',m),.011)
def box(x0,y0,z0,x1,y1,z1,m,bev=.002,axis=None,name='box',seg=2,smooth=False,lg=None):
    x0,x1=sorted((x0,x1)); y0,y1=sorted((y0,y1)); z0,z1=sorted((z0,z1))
    _ante([(x0,y0,z0,x1,y1,z1)],m,name)
    return tondo(_finish(_addbox(None,(x0,y0,z0,x1,y1,z1),bev,seg),name,m,smooth,axis=axis,lg=lg),bev)
def tondo(ob,bev=1):
    """spigoli smussati che sfumano: normali pesate sulle facce grandi"""
    if KAW and bev>0 and not GEO: ob.data.shade_smooth(); w=ob.modifiers.new('wn','WEIGHTED_NORMAL'); w.keep_sharp=False; w.weight=100
    return ob
def boxes(L,m,bev=.002,axis=None,name='boxes',seg=1,lg=None):
    if KAW: _ante([b for b in L],m,name)
    """L: list of (x0,y0,z0,x1,y1,z1[,matidx])"""
    bm=bmesh.new(); l=bm.loops.layers.uv.verify()
    for b in L:
        t=_addbox(None,b[:6],bev,seg); t.normal_update()
        ox,oy=random.random()*5,random.random()*5; dims=[abs(b[i+3]-b[i]) for i in range(3)]
        mp={v:bm.verts.new(v.co) for v in t.verts}
        for f in t.faces:
            nf=bm.faces.new([mp[v] for v in f.verts]); nf.material_index=b[6] if len(b)>6 else 0
            n=f.normal; k=max(range(3),key=lambda i:abs(n[i])); ax=[i for i in range(3) if i!=k]
            if axis is not None and axis in ax: u,v=axis,[i for i in ax if i!=axis][0]
            else: u,v=(ax if dims[ax[0]]>=dims[ax[1]] else ax[::-1])
            for lp in nf.loops: c=lp.vert.co; lp[l].uv=(c[u]+ox,c[v]+oy)
        t.free()
    return tondo(_finish(bm,name,m,uv=False,lg=lg),bev)
def cyl(x,y,z0,z1,r,m,r2=None,seg=40,bev=.002,smooth=True,name='cyl',lg=None):
    r2=r if r2 is None else r2
    h=abs(z1-z0)
    if KAW and .012<=r<=.03 and h>.10: r*=1.42; r2*=1.42
    b=min(bev,h*.3,r*.5 if r>0 else 0)
    if KAW and bev>0 and not GEO:
        b=max(b,min(.35*h,.32*min(r,r2),.012))   # quarto di cerchio
        return lathe([(0,z0)]+[(max(r-b*(1-math.sin(a)),0),z0+b*(1-math.cos(a))) for a in (0,.52,1.05,math.pi/2)]+[(max(r2-b*(1-math.cos(a)),0),z1-b*(1-math.sin(a))) for a in (0,.52,1.05,math.pi/2)]+[(0,z1)],m,x,y,seg,name=name,lg=lg,ang=60)
    return lathe([(0,z0),(max(r-b,0),z0),(r,z0+b),(r2,z1-b),(max(r2-b,0),z1),(0,z1)],m,x,y,seg,name=name,lg=lg)
def lathe(prof,m,x=0,y=0,seg=48,name='lathe',ang=35,lg=None,uvs=1):
    if GEO: seg=min(seg,16)
    bm=bmesh.new(); l=bm.loops.layers.uv.verify(); rings=[]
    for r,z in prof:
        if r<1e-6: rings.append([bm.verts.new((x,y,z))])
        else: rings.append([bm.verts.new((x+r*math.cos(2*math.pi*i/seg),y+r*math.sin(2*math.pi*i/seg),z)) for i in range(seg)])
    s=[0]
    for a,b in zip(prof,prof[1:]): s.append(s[-1]+math.dist(a,b))
    R=max(r for r,z in prof)
    for k in range(len(rings)-1):
        a,b=rings[k],rings[k+1]
        for i in range(seg):
            j=(i+1)%seg
            if len(a)==1 and len(b)==1: continue
            vs=[a[0],b[j],b[i]] if len(a)==1 else [a[i],a[j],b[0]] if len(b)==1 else [a[i],a[j],b[j],b[i]]
            f=bm.faces.new(vs)
            flat=abs(prof[k][1]-prof[k+1][1])<abs(prof[k][0]-prof[k+1][0])*.2
            for lp in f.loops:
                c=lp.vert.co
                if flat: lp[l].uv=(c.x,c.y)
                else:
                    q=k if lp.vert in a else k+1
                    ii=i if lp.vert in (a[i%len(a)],b[i%len(b)]) else i+1
                    lp[l].uv=(ii/seg*2*math.pi*R,s[q])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    ob=_finish(bm,name,m,uv=False,lg=lg); smooth_angle(ob,ang); return ob
def smooth_angle(ob,ang=35):
    me=ob.data; me.shade_smooth()
    try: me.set_sharp_from_angle(angle=math.radians(ang))
    except Exception as e: print('sharp',e)
def _cat(P,res,closed):
    out=[]; n=len(P)
    for i in range(n-1):
        p0=P[max(i-1,0)]; p1=P[i]; p2=P[i+1]; p3=P[min(i+2,n-1)]
        for k in range(res):
            t=k/res; out.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t*t*t))
    out.append(P[-1]); return out
def tube(pts,r,m,seg=10,closed=False,name='tube',lg=None,res=6,smooth_curve=False):
    P=[Vector(p) for p in pts]
    if KAW and .008<=r<=.03 and not GEO: r*=1.35
    if smooth_curve and len(P)>2: P=_cat(P,res,closed)
    P=[p for i,p in enumerate(P) if i==0 or (p-P[i-1]).length>1e-6]
    bm=bmesh.new(); l=bm.loops.layers.uv.verify(); rings=[]; n=len(P); T=[]
    for i in range(n): 
        a=(P[i]-P[i-1]).normalized() if i else None; b=(P[i+1]-P[i]).normalized() if i<n-1 else None
        T.append((a+b).normalized() if a and b and (a+b).length>1e-6 else (a or b))
    N=T[0].orthogonal().normalized(); L=0
    for i in range(n):
        if i:
            N=(N-T[i]*N.dot(T[i])); N=N.normalized() if N.length>1e-6 else T[i].orthogonal().normalized(); L+=(P[i]-P[i-1]).length
        B_=T[i].cross(N); k=1
        if 0<i<n-1: k=min(1/max(.5,(P[i]-P[i-1]).normalized().dot(T[i])),1.6)
        rings.append(([bm.verts.new(P[i]+(N*math.cos(2*math.pi*j/seg)+B_*math.sin(2*math.pi*j/seg))*r*k) for j in range(seg)],L))
    for (a,la),(b,lb) in zip(rings,rings[1:]):
        for j in range(seg):
            q=(j+1)%seg; f=bm.faces.new((a[j],a[q],b[q],b[j])); u=2*math.pi*r
            for lp,(x,y) in zip(f.loops,((la,j/seg*u),(la,(j+1)/seg*u),(lb,(j+1)/seg*u),(lb,j/seg*u))): lp[l].uv=(x,y)
    bm.faces.new(rings[0][0][::-1]); bm.faces.new(rings[-1][0])
    o=_finish(bm,name,m,uv=False,lg=lg); smooth_angle(o,50); return o
def soft(x0,y0,z0,x1,y1,z1,m,r=.06,puff=.02,n=14,name='cushion',wr=.004,seed=None):
    """upholstered cushion: rounded box with crown and tiny irregularities"""
    seed=random.random()*100 if seed is None else seed
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=2); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=n,use_grid_fill=True)
    h=Vector(((x1-x0)/2,(y1-y0)/2,(z1-z0)/2)); c=Vector(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)); r=min(r,min(h)*.98)
    l=bm.loops.layers.uv.verify()
    for v in bm.verts:
        p=v.co.copy()
        # concentrate vertices near the edges
        q=Vector([math.copysign(1-(1-abs(t))**1.7 if abs(t)<1 else 1,t) for t in p]); 
        inn=Vector([max(-(h[i]-r),min(h[i]-r,q[i]*h[i])) for i in range(3)]); d=Vector([q[i]*h[i] for i in range(3)])-inn
        pos=inn+(d.normalized()*r if d.length>1e-9 else d)
        for i in range(3):
            if abs(abs(p[i])-1)<1e-4:
                j,k=[a for a in range(3) if a!=i]; pos[i]+=math.copysign(puff*(1-q[j]**2)*(1-q[k]**2),p[i])
        nn=noise.noise_vector((pos+c)*5+Vector((seed,0,0)))*wr*1.6+noise.noise_vector((pos+c)*14+Vector((seed,3,0)))*wr*.5
        v.co=c+pos+nn
    bm.normal_update()
    for f in bm.faces:
        n_=f.normal; k=max(range(3),key=lambda i:abs(n_[i])); ax=[i for i in range(3) if i!=k]
        for lp in f.loops: lp[l].uv=(lp.vert.co[ax[0]],lp.vert.co[ax[1]])
    ob=_finish(bm,name,m,smooth=True,uv=False); return ob
def pillow(w,h,t,m,name='pillow',n=26,seed=None):
    """scatter cushion lying in XY, centre origin"""
    seed=random.random()*100 if seed is None else seed
    bm=bmesh.new(); l=bm.loops.layers.uv.verify(); g={}
    for s in (1,-1):
        for i in range(n+1):
            for j in range(n+1):
                u,v=i/n*2-1,j/n*2-1; e=(i in(0,n)) or (j in(0,n))
                if e and s==-1: g[s,i,j]=g[1,i,j]; continue
                k=max(0,(1-abs(u)**2.6)*(1-abs(v)**2.6))**.45
                pin=1-.10*(1-abs(u))**.0*(abs(v)**2)*(1-u*u) ; pin2=1-.10*(abs(u)**2)*(1-v*v)
                x=u*w/2*pin2; y=v*h/2*pin
                z=s*t/2*k+noise.noise(Vector((x*7+seed,y*7,s)))*.012*k
                g[s,i,j]=bm.verts.new((x,y,z))
    for s in (1,-1):
        for i in range(n):
            for j in range(n):
                vs=[g[s,i,j],g[s,i+1,j],g[s,i+1,j+1],g[s,i,j+1]]
                f=bm.faces.new(vs if s==1 else vs[::-1])
                for lp in f.loops: lp[l].uv=(lp.vert.co.x,lp.vert.co.y)
    return _finish(bm,name,m,smooth=True,uv=False)
def curtain(x0,x1,z0,z1,m,fold=.09,amp=.035,y=0,name='curtain',seed=None,gather=1.0):
    """hangs in local XZ plane"""
    seed=random.random()*50 if seed is None else seed
    n=int(abs(x1-x0)/fold*14); k=24; bm=bmesh.new(); l=bm.loops.layers.uv.verify(); g=[]
    for j in range(k+1):
        t=j/k; z=z1+(z0-z1)*t; row=[]
        for i in range(n+1):
            u=i/n; x=x0+(x1-x0)*u; ph=(x1-x0)/fold*u*2*math.pi+1.2*noise.noise(Vector((x*3+seed,t*.8,0)))*(.4+t)
            a=amp*(.75+.25*t)*(1+.35*noise.noise(Vector((x*4+seed,9,t))))
            row.append(bm.verts.new((x+.012*math.sin(ph*2)*(.5+t*.5)+.02*t*noise.noise(Vector((x*2,seed,t))),y+a*math.sin(ph),z)))
        g.append(row)
    for j in range(k):
        for i in range(n):
            f=bm.faces.new((g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i]))
            for lp,(a,b) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))): lp[l].uv=(a/n*abs(x1-x0)*1.6,b/k*(z1-z0))
    return _finish(bm,name,m,smooth=True,uv=False)
def quad(pts,m,name='quad',lg=None,uv=((0,0),(1,0),(1,1),(0,1))):
    bm=bmesh.new(); l=bm.loops.layers.uv.verify(); f=bm.faces.new([bm.verts.new(p) for p in pts])
    for lp,u in zip(f.loops,uv): lp[l].uv=u
    return _finish(bm,name,m,uv=False,lg=lg)
def poly(pts,z,m,name='poly',th=0,flip=False):
    bm=bmesh.new(); l=bm.loops.layers.uv.verify(); f=bm.faces.new([bm.verts.new((p[0],p[1],z)) for p in pts]); 
    if flip: f.normal_flip()
    for lp in f.loops: lp[l].uv=(lp.vert.co.x,lp.vert.co.y)
    bmesh.ops.triangulate(bm,faces=bm.faces)
    return _finish(bm,name,m,uv=False)
def wall(p0,p1,th,m,z1=3.2,ops=(),z0=0,name='wall'):
    """wall from p0 to p1 (2D, current frame); thickness to the LEFT of direction; ops=(t0,t1,zb,zt)"""
    dx,dy=p1[0]-p0[0],p1[1]-p0[1]; L=math.hypot(dx,dy); a=math.degrees(math.atan2(dy,dx)); out=[]; t=0
    for (a0,a1,zb,zt) in sorted(ops):
        if a0>t: out.append((t,0,z0,a0,th,z1))
        if zb>z0: out.append((a0,0,z0,a1,th,zb))
        if zt<z1: out.append((a0,0,zt,a1,th,z1))
        t=a1
    if t<L: out.append((t,0,z0,L,th,z1))
    with at(p0[0],p0[1],0,a): return boxes(out,m,bev=0,axis=0,name=name)
# ---------- assets
def asset(name,x=0,y=0,z=0,r=0,s=1,pick=None,skip=None,recenter=True,mats=None,rx=0,ry=0,ground=True,lg=None):
    if KAW and name in COZY:
        with at(x,y,z,r,rx=rx,ry=ry,s_=s): COZY[name](pick,skip)
        return []
    if name not in _lib:
        p=f'{B}assets/models/{name}/{name}.blend'
        with bpy.data.libraries.load(p) as (a,b): b.objects=[o for o in a.objects]
        allo=[o for o in b.objects if o]
        for o in allo: bpy.context.scene.collection.objects.link(o)
        bpy.context.view_layer.update()
        obs=[o for o in allo if o.type=='MESH' and any(o.data.materials) and not o.name.startswith(('wdg_','cur_','Sphere_'))]
        for o in obs:
            for mm in o.modifiers:
                if mm.type=='SUBSURF': mm.levels=mm.render_levels=min(mm.render_levels,1)
        WM={o.name:o.matrix_world.copy() for o in obs}
        for o in allo: bpy.context.scene.collection.objects.unlink(o)
        if KAW: stile.modello(name,obs)
        _lib[name]=[(o,WM[o.name]) for o in obs]
    obs=[o for o,_ in _lib[name]]
    if pick is not None: obs=[o for i,o in enumerate(sorted(obs,key=lambda o:o.name)) if (i in pick if isinstance(pick[0],int) else any(q in o.name for q in pick))]
    if skip: obs=[o for o in obs if not any(q in o.name for q in skip)]
    WM_={o.name:w for o,w in _lib[name]}
    def wm(o): return WM_[o.name]
    C=[]
    for o in obs:
        W=wm(o); C+= [W@Vector(c) for c in o.bound_box] if o.type=='MESH' else []
    lo=Vector([min(c[i] for c in C) for i in range(3)]); hi=Vector([max(c[i] for c in C) for i in range(3)])
    off=Vector((-(lo.x+hi.x)/2,-(lo.y+hi.y)/2,-lo.z if ground else 0)) if recenter else Vector()
    M=STACK[-1]@Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(r),4,'Z')@Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Scale(s,4)@Matrix.Translation(off)
    if ground and recenter and (rx or ry):   # inclinato: appoggia il punto piu' basso
        RS=Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Scale(s,4)@Matrix.Translation(off); zl=min((RS@wm(o)@v.co).z for o in obs for v in o.data.vertices); M=STACK[-1]@Matrix.Translation((x,y,z-zl))@Matrix.Rotation(math.radians(r),4,'Z')@RS
    out=[]
    for o in obs:
        c=bpy.data.objects.new(name+'_i',o.data); 
        for mm in o.modifiers:
            if mm.type in('SUBSURF','MIRROR','SOLIDIFY','ARRAY','BEVEL') and not getattr(mm,'mirror_object',None):
                n=c.modifiers.new(mm.name,mm.type)
                for pr in mm.bl_rna.properties:
                    if not pr.is_readonly and pr.identifier not in('name','type'):
                        try: setattr(n,pr.identifier,getattr(mm,pr.identifier))
                        except Exception: pass
        c.matrix_world=M@wm(o); bpy.context.scene.collection.objects.link(c); out.append(c)
        if lg: c.lightgroup=lg
        if mats:
            c.data=o.data.copy()
            for i,sl in enumerate(c.data.materials):
                for k,v in mats.items():
                    if sl and (k=='*' or k in sl.name): c.data.materials[i]=v
    return out
def info(name):
    asset(name)
    return [(i,o.name,[round(d,2) for d in o.dimensions],[round(c,2) for c in o.location],[m.name for m in o.data.materials if m]) for i,o in enumerate(sorted([o for o,_ in _lib[name]],key=lambda o:o.name))]
def light(kind,x,y,z,power,color='#ffdcb8',size=.1,size_y=None,r=0,rx=0,ry=0,spread=None,lg='lamp',name='light'):
    l=bpy.data.lights.new(name,kind); l.energy=power; l.color=srgb(color)[:3]
    if kind=='AREA':
        l.size=size; 
        if size_y: l.shape='RECTANGLE'; l.size_y=size_y
        if spread: l.spread=math.radians(spread)
    elif kind in('POINT','SPOT'): l.shadow_soft_size=size
    if kind=='SPOT' and spread: l.spot_size=math.radians(spread); l.spot_blend=.8
    ob=bpy.data.objects.new(name,l); ob.matrix_world=STACK[-1]@Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(r),4,'Z')@Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Rotation(math.radians(rx),4,'X')
    bpy.context.scene.collection.objects.link(ob); ob.lightgroup=lg; ob.visible_camera=False; return ob

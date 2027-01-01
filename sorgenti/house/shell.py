from lib import *
H=3.2; DH=2.12
def M():
    """shared materials"""
    G=globals()
    G['oak']=tmat('oak','oak_veneer_02',1.0,tint='#e9dcc9',sat=.78,val=.92,rs=.9)
    G['oakd']=tmat('oakd','oak_veneer_05',1.0,tint='#dcc3a4',sat=.8,val=.95,rs=.9)
    G['walnut']=tmat('walnut','american_walnut_veneer',1.0,tint='#c4a58c',rs=.9)
    G['black']=tmat('black','black_oak_veneer',1.0,tint='#6e6660',rs=1)
    G['wallm']=tmat('wallm','beige_wall_001',3.0,gray=True,val=2.28,tint='#f6f1e8',nor=.5,spec=.25)
    G['clay']=tmat('clay','beige_wall_001',3.0,gray=True,val=1.5,tint='#c9a58a',nor=.6,spec=.2)
    G['sage']=tmat('sage','beige_wall_001',3.0,gray=True,val=1.5,tint='#a3aa93',nor=.6,spec=.2)
    G['ceilm']=mat('ceilm','#f3f0ea',.9,spec=.2)
    G['floorm']=tmat('floorm','laminate_floor_02',1.7,tint='#eadfd2',sat=.62,val=1.55,rs=.85,nor=.8)
    G['cement']=tmat('cement','plastered_wall_04',2.5,gray=True,val=1.15,tint='#dcd2c4',nor=.35,rs=.8)
    G['tile']=tmat('tile','long_white_tiles',1.27,sat=.55,val=1.12,rs=.7)
    G['blackm']=mat('blackm','#141312',.42,.0,spec=.4)
    G['steel']=mat('steel','#b9b5ae',.28,1); G['brass']=mat('brass','#a8824a',.3,1)
    G['white']=mat('white','#eeeae2',.45); G['porc']=mat('porc','#f4f2ed',.12,coat=.6)
    G['linen']=tmat('linen','rough_linen',.35,gray=True,val=1.9,tint='#ded2bf',sheen=.3,spec=.15)
    G['linenw']=tmat('linenw','rough_linen',.35,gray=True,val=2.1,tint='#f3ede2',sheen=.3,spec=.15)
    G['sagef']=tmat('sagef','rough_linen',.35,gray=True,val=1.5,tint='#8c9880',sheen=.3,spec=.15)
    G['rust']=tmat('rust','rough_linen',.35,gray=True,val=1.6,tint='#b3694a',sheen=.3,spec=.15)
    G['ink']=tmat('ink','rough_linen',.35,gray=True,val=1.2,tint='#454b57',sheen=.3,spec=.15)
    G['teddy']=tmat('teddy','curly_teddy_natural',.5,gray=True,val=1.35,tint='#f1e8d9',sheen=.5,spec=.1,nor=1.4)
    G['waffle']=tmat('waffle','waffle_pique_cotton',.3,gray=True,val=1.7,tint='#e9dfcf',sheen=.3,spec=.1)
    G['knit']=tmat('knit','knitted_fleece',.3,gray=True,val=3.2,tint='#d8c8b0',sheen=.3,spec=.1)
    G['leaf']=None; G['pavb']=tmat('pavb','long_white_tiles',1.6) if KAW else None
    if KAW: import cozy; cozy.muri(wallm)
    return G
def window(x0,x1,zb,zt,th,sill=True,door=False,mull=True):
    """in wall-local frame: x along wall, y=0 inner face, outwards -y"""
    if KAW: import cozy; return cozy.finestra(x0,x1,zb,zt,th,sill,door)
    fw=.055; d0,d1=-th*.55,-th*.55-.07
    F=[(x0,d1,zb,x0+fw,d0,zt),(x1-fw,d1,zb,x1,d0,zt),(x0,d1,zt-fw,x1,d0,zt),(x0,d1,zb,x1,d0,zb+fw)]
    xm=(x0+x1)/2; leaf=.05
    for a,b in ((x0+fw,xm),(xm,x1-fw)):
        F+=[(a,d1+.01,zb+fw,a+leaf,d0+.02,zt-fw),(b-leaf,d1+.01,zb+fw,b,d0+.02,zt-fw),(a+leaf,d1+.01,zt-fw-leaf,b-leaf,d0+.02,zt-fw),(a+leaf,d1+.01,zb+fw,b-leaf,d0+.02,zb+fw+(leaf if not door else .09))]
        quad([(a+leaf,(d0+d1)/2,zb+fw+leaf),(b-leaf,(d0+d1)/2,zb+fw+leaf),(b-leaf,(d0+d1)/2,zt-fw-leaf),(a+leaf,(d0+d1)/2,zt-fw-leaf)],glass(),name='pane')
    boxes(F,oakd,bev=.003,name='winframe')
    box(xm-.012,d0+.02,(zb+zt)/2-.35 if door else (zb+zt)/2-.2,xm+.012,d0+.055,(zb+zt)/2-.23 if door else (zb+zt)/2-.08,blackm)
    if sill: box(x0-.03,d0,zb-.03,x1+.03,.03,zb,oak,bev=.003)
def doorway(x0,x1,th,h=DH,leaf='open',hinge=0,ang=90,m=None,side=1,casing=True):
    """wall-local frame: opening x0..x1 , wall y 0..th; side=1 leaf swings to +y"""
    m=m or oak; j=.03; e=.012
    bi=None
    if KAW: import cozy; bi=cozy.K('#efc48c')
    boxes([(x0,-e,0,x0+j,th+e,h),(x1-j,-e,0,x1,th+e,h),(x0,-e,h-j,x1,th+e,h)],bi or m,bev=.002,name='jamb')
    if casing:
        c=.085 if KAW else .05; k_=.016 if KAW else 0
        for y0,y1 in ((-e-.006-k_,0.0),(th,th+e+.006+k_)): boxes([(x0-c,y0,0,x0+.005,y1,h+c),(x1-.005,y0,0,x1+c,y1,h+c),(x0-c,y0,h-.005,x1+c,y1,h+c)],bi or m,bev=.012 if KAW else .002,seg=4 if KAW else 1,name='casing')
    if leaf is None: return
    w=x1-x0-2*j-.006
    hx=x0+j+.003 if hinge==0 else x1-j-.003; hy=th if side==1 else 0
    sg=(1 if hinge==0 else -1)*(1 if side==1 else -1)
    with at(hx,hy,0,(0 if hinge==0 else 180)+sg*ang):
        s2=-1 if (hinge==0)==(side==1) else 1
        a,b=(0,.04*s2)
        if KAW: cozy.porta(w,min(a,b),max(a,b),h-j-.004,m,s2); return
        box(0,min(a,b),.008,w,max(a,b),h-j-.004,m,bev=.003,axis=2,name='leaf')
        for yy,sg2 in ((min(a,b),-1),(max(a,b),1)):
            cyl_h(w-.06,yy,1.02,sg2)
def cyl_h(x,y,z,s):
    tube([(x,y,z),(x,y+s*.045,z),(x-.115,y+s*.045,z)],.0085,blackm,name='handle')
    box(x-.022,y-(.004 if s<0 else 0),z-.022,x+.022,y+(.004 if s>0 else 0),z+.022,blackm)
def build_shell():
    M(); W=wallm
    # --- wing walls (thickness to the left of direction)
    # south facade: going +x with wall below => direction -x puts left = -y
    wall((11.0,0),(-.34,0),.34,W,ops=[(11-1.98,11-.62,.9,2.5),(11-5.98,11-4.59,.9,2.5),(11-10.14,11-8.74,0,2.5)],name='w_south')
    wall((0,5.94),(0,-.34),-.34,W,ops=[(5.94-5.22,5.94-4.13,.9,2.5)],name='w_west')
    wall((-.34,5.6),(8.98,5.6),.34,W,name='w_north')
    wall((8.98,8.4),(8.98,5.6),-.34,W,ops=[(8.4-7.6,8.4-6.51,1.25,2.45)],name='w_bagW')
    wall((8.64,8.2),(11.02,8.2),.2,W,name='w_bagN')
    wall((8.98,5.6),(10.82,5.6),.12,W,ops=[(.77,1.52,0,DH)],name='w_bagS')
    wall((11.02,5.6),(11.02,8.4),.22,W,name='w_bagE')
    wall((11.02,7.65),(14.79,7.65),.2,W,name='w_atrN')
    wall((14.45,7.85),(14.45,5.05),-.0001+ -.34*-1,W,ops=[(7.85-6.98,7.85-6.04,0,DH)],name='w_atrE')
    # interior
    wall((0,3.15),(3.87,3.15),.1,W,ops=[(2.72,3.52,0,DH)],name='w_studioN')
    wall((2.6,3.25),(2.6,5.6),.12,W,ops=[(.7,1.45,0,DH)],name='w_neonataE')
    wall((3.87,0),(3.87,4.33),.1,W,name='w_st_cam')
    wall((3.77,4.33),(10.87,4.33),.1,W,ops=[(5.85-3.77,6.65-3.77,0,DH),(9.66-3.77,10.46-3.77,0,DH)],name='w_corrS')
    wall((7.65,0),(7.65,4.33),.1,W,name='w_cam_sal')
    wall((10.87,-.2),(10.87,4.43),.12,W,ops=[(2.62+.2,3.55+.2,0,2.35)],name='w_A')
    wall((11.02,4.43),(11.02,5.6),.32,W,ops=[(.17,.97,0,DH)],name='w_corrE')
    wall((10.87,4.15),(13.85,4.15),.12,W,name='w_atrS')
    wall((13.85,2.45),(13.75,4.27),.1,W,name='w_cucE')
    with sframe():
        wall((-.86,3.46),(.099,3.46),-.1,W,name='w_jog')
        wall((.1,-.1),(.1,3.459),.1,W,name='w_B')   # un pezzo solo fino allo spigolo: niente fessura
        wall((2.8,0),(-2.75,0),.3,W,ops=[(2.8-2.39,2.8-1.19,.9,2.5),(2.8+.36,2.8+1.48,.98,2.5)],name='w_southS')
        wall((2.5,-.3),(2.5,6.39),-.3,W,name='w_eastS')
        wall((-1.3,6.09),(2.8,6.09),.3,W,ops=[(1.55,2.45,0,DH)],name='w_northS')
    # diagonal wall between waiting room and session room
    wall(DG0,DG1,.1,W,ops=[(.12,.94,0,DH)],name='w_diag')
    # antibagno / wc block
    wall((13.25,6.5),(11.02,6.5),.1,W,ops=[(13.25-11.88,13.25-11.18,0,DH)],name='w_wcS')
    wall((13.35,6.4),(13.35,7.65),.1,W,name='w_wcE')
    wall((12.17,6.5),(12.17,7.65),.1,W,ops=[(.2,.88,0,DH)],name='w_wcM')
    # floors, ceilings
    poly([(-.4,-.4),(18.4,-3.2),(18.4,8.5),(-.4,8.5)],0,floorm,name='floor')
    poly([(-.4,-.4),(18.4,-3.2),(18.4,8.5),(-.4,8.5)],H,ceilm,name='ceil',flip=True)
    poly([(8.98,5.66),(10.8,5.66),(10.8,8.2),(8.98,8.2)],.004,pavb if KAW else cement,name='fl_bagno')
    poly([(11.02,6.46),(13.25,6.46),(13.25,7.65),(11.02,7.65)],.004,pavb if KAW else cement,name='fl_wc')
    box(8.5,4.4,H+.02,18.6,8.6,H+.1,white); box(-.6,-3,H+.02,18.6,8.6,H+.12,white)
    # windows (frame: x along wall, inner face y=0, outside -y)
    with at(0,0): window(.62,1.98,.9,2.5,.34); window(4.59,5.98,.9,2.5,.34); window(8.74,10.14,0,2.5,.34,sill=False,door=True)
    with at(0,5.94,0,-90): window(5.94-5.22,5.94-4.13,.9,2.5,.34)
    with at(8.98,8.4,0,-90): window(8.4-7.6,8.4-6.51,1.25,2.45,.34)
    with sframe(): window(1.19,2.39,.9,2.5,.3); window(-1.48,-.36,.98,2.5,.3)
    # doors
    with at(0,3.15): doorway(2.72,3.52,.1,hinge=1,side=-1,ang=88)          # studio, opens into studio
    with at(2.6,3.25,0,90): doorway(.7,1.45,.12,leaf=None)       # neonata: opens into room
    with at(3.77,4.33): doorway(5.85-3.77,6.65-3.77,.1,hinge=1,side=-1,ang=87); doorway(9.66-3.77,10.46-3.77,.1,leaf=None)
    with at(8.98,5.6): doorway(.77,1.52,.12,leaf=None)
    with at(11.02,4.43,0,90): doorway(.17,.97,.32,hinge=0,side=-1,ang=84,m=oak)     # home entrance, opens to waiting room side
    with at(14.45,7.85,0,-90): doorway(7.85-6.98,7.85-6.04,.34,hinge=0,ang=0,side=-1,m=walnut)
    with sframe():
        with at(-1.3,6.09): doorway(1.55,2.45,.3,hinge=0,ang=0,side=-1,m=walnut)
    dx,dy=DG1[0]-DG0[0],DG1[1]-DG0[1]
    with at(DG0[0],DG0[1],0,math.degrees(math.atan2(dy,dx))): doorway(.12,.94,.1,hinge=1,side=-1,ang=108)
    with at(13.35,6.5,0,180): doorway(13.35-11.88,13.35-11.18,.1,hinge=1,side=-1,ang=88)
    with at(12.17,6.5,0,90): doorway(.2,.88,.1,hinge=1,side=-1,ang=86)
    with at(14.45,7.85,0,-90): box(7.85-7.05,.30,0,7.85-5.97,.33,2.2,white,bev=0,name='seal')
    with sframe():
        with at(-1.3,6.09): box(1.48,.27,0,2.52,.295,2.2,white,bev=0,name='seal')
    skirting()
    exterior()
def skirting():
    S=[]
    def sk(x0,y0,x1,y1): S.append((min(x0,x1),min(y0,y1),0,max(x0,x1),max(y0,y1),.11 if KAW else .07))
    t=.022 if KAW else .012; zm=mat('zocc','#fff3e2',.6) if KAW else wallm
    sk(0,0,3.77,t); sk(0,0,t,3.15); sk(3.77-t,0,3.77,3.15); sk(0,3.15-t,2.66,3.15)
    sk(0,3.25,t,5.6); sk(0,3.25,2.48,3.25+t); sk(0,5.6-t,2.48,5.6); sk(2.48-t,3.25,2.48,3.89); sk(2.48-t,4.76,2.48,5.6)
    sk(2.6,5.6-t,9.69,5.6); sk(2.6,3.25,2.6+t,3.89); sk(2.6,4.76,2.6+t,5.6); sk(3.87,4.43,5.79,4.43+t); sk(6.71,4.43,9.6,4.43+t); sk(3.77-t,3.25,3.77,4.43)
    sk(3.87,0,7.55,t); sk(3.87,0,3.87+t,4.33); sk(7.55-t,0,7.55,4.33); sk(3.87,4.33-t,5.79,4.33); sk(6.71,4.33-t,7.55,4.33)
    sk(7.65,0,8.72,t); sk(10.16,0,10.75,t); sk(7.65,0,7.65+t,4.33); sk(7.65,4.33-t,9.6,4.33); sk(10.75-t,3.55,10.75,4.33)
    sk(11.02,4.27,13.65,4.27+t); sk(11.02,5.46,11.02+t,6.4); sk(11.94,6.4-t,13.35,6.4); sk(13.35,6.4,13.35+t,7.65); sk(13.35,7.65-t,14.45,7.65); sk(14.45-t,7.04,14.45,7.65); sk(14.45-t,5.2,14.45,5.98)
    sk(10.87,1.62,10.87+t,2.6)
    boxes(S,zm,bev=.007 if KAW else .002,seg=3 if KAW else 1,name='skirt')
    with sframe():
        S.clear(); sk(2.5-t,0,2.5,6.09); sk(.1,0,.1+t,3.46); sk(-.86,3.46,.1,3.46+t); sk(.1,0,2.5,t); sk(1.2,6.09-t,2.5,6.09); sk(-1.0,6.09-t,.2,6.09)
        boxes(S,zm,bev=.007 if KAW else .002,seg=3 if KAW else 1,name='skirtS')
DG0=(13.80,4.24); DG1=(14.58,5.02)
def exterior():
    # balcony
    deck=tmat('deck','hinoki_planks',1.2,tint='#b9a48c',val=.9)
    P=[(8.60,-.30),(8.69,-1.15),(12.90,-1.95),(13.25,-1.25),(10.9,-.3)]
    poly(P[::-1],-.02,deck,name='balcony',flip=False)
    R=[(8.62,-.4),(8.72,-1.12),(12.88,-1.91),(13.2,-1.3)]
    rail=mat('rail','#24211f',.5)
    for z in (.98,.12): tube([(p[0],p[1],z) for p in R],.016,rail,name='rail')
    L=[]
    for a,b in zip(R,R[1:]):
        n=int(math.dist(a,b)/.11)
        for i in range(n+1): 
            x,y=a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n; L.append((x-.006,y-.006,.12,x+.006,y+.006,.98))
    boxes(L,rail,bev=0,name='bars')
    # light well (cavedio) + landing behind
    cav=mat('cav','#e9e3d6',.9)
    box(5.0,8.6,-3,8.64,8.8,9,cav); box(4.8,5.9,-3,5.0,8.8,9,cav)
def portals():
    def P(x,y,z,w,h,r,room):
        o=light('AREA',x,y,z,1,'#ffffff',w,h,rx=90,r=r,lg='day',name='portal'); o.data.cycles.is_portal=True; o['room']=room
    # area light looks along -Z local; rx=90 -> looks +y
    P(1.30,-.36,1.7,1.4,1.65,0,'studio'); P(5.285,-.36,1.7,1.45,1.65,0,'camera'); P(9.44,-.36,1.25,1.45,2.55,0,'salotto')
    P(-.36,4.675,1.7,1.12,1.65,-90,'neonata'); P(8.62,7.055,1.85,1.12,1.25,-90,'bagno')
    with sframe(): P(1.79,-.32,1.7,1.25,1.65,0,'sedute'); P(-.92,-.32,1.74,1.16,1.56,0,'cucina')
def world(sun=None,sky=1.0,rot=-90,elev=33,az=237):
    import stile; K=stile.KAW; sun=sun or (2.6 if K else 7.0)   # la vista dal terzo piano e' di paesaggio.py: vera o di pasta modellabile; nel kawaii il sole e' velato
    s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new
    e=N('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(B+'assets/hdri/'+('paesaggio.exr' if K else 'veduta.exr')); mp=N('ShaderNodeMapping'); tc=N('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value=(0,0,math.radians(rot)); mp.inputs['Location'].default_value=(0,0,0)
    L(tc.outputs['Generated'],mp.inputs[0]); L(mp.outputs[0],e.inputs[0]); b=N('ShaderNodeBackground'); b.inputs[1].default_value=sky; L(e.outputs[0],b.inputs[0]); o=N('ShaderNodeOutputWorld'); L(b.outputs[0],o.inputs[0]); w.lightgroup='day'
    w.cycles.sampling_method='AUTOMATIC'
    l=bpy.data.lights.new('sun','SUN'); l.energy=sun; l.angle=math.radians(11 if K else 1.2); l.color=srgb('#ffcf95' if K else '#ffe3c2')[:3]; ob=bpy.data.objects.new('sun',l)
    a=math.radians(az); el=math.radians(elev); d=Vector((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el))); ob.rotation_euler=d.to_track_quat('Z','Y').to_euler(); s.collection.objects.link(ob); ob.lightgroup='day'

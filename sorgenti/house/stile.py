"""stile morbido e kawaii: colori pastello, materiali lisci "a pasta modellabile", bordi arrotondati.
Con STILE=foto si torna alla versione fotorealistica.  Tutto passa da lib.py: mat, tmat, imat, asset, box, cyl, tube."""
import os,math,json,hashlib,numpy as np
KAW=os.environ.get('STILE','kawaii')!='foto'   # lo stesso di percorsi.py
# ---------- colore (OKLab)
_M1=np.array([[.4122214708,.5363325363,.0514459929],[.2119034982,.6806995451,.1073969566],[.0883024619,.2817188376,.6299787005]])
_M2=np.array([[.2104542553,.7936177850,-.0040720468],[1.9779984951,-2.4285922050,.4505937099],[.0259040371,.7827717662,-.8086757660]])
_I1,_I2=np.linalg.inv(_M1),np.linalg.inv(_M2)
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
gam=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)
def lab(rgb): return np.cbrt(np.maximum(lin(rgb)@_M1.T,0))@_M2.T
def rgb(L): return np.clip(gam(np.clip(((L@_I2.T)**3)@_I1.T,0,1)),0,1)
def rgbf(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16)/255 for i in (0,2,4)])
def hexa(c): return '#%02x%02x%02x'%tuple(int(round(v*255)) for v in np.clip(c,0,1))
def past(c,a=.50,b=.445,k=1.22,cmax=.132,tieni=True):
    """porta i colori nella fascia chiara, tiene la tinta e un po' di saturazione; i grigi diventano rosati"""
    q=lab(np.asarray(c,float)); L=q[...,0]; C=np.hypot(q[...,1],q[...,2]); H=np.arctan2(q[...,2],q[...,1]); n=np.clip(1-C/.022,0,1)
    L2=a+b*L; L2=np.maximum(L2,np.minimum(L,.968)) if tieni else L2
    C2=np.minimum(C*k+.010,cmax)*(1-n)+n*(.026*(1-L)+.006); hn=np.radians(18+40*np.clip(L,0,1)); x=np.cos(H)*(1-n)+np.cos(hn)*n; y=np.sin(H)*(1-n)+np.sin(hn)*n; H=np.arctan2(y,x)
    return rgb(np.stack([L2,C2*np.cos(H),C2*np.sin(H)],-1))
def pastello(h):
    if not isinstance(h,str): h=hexa(gam(np.array(h[:3],float)))
    return hexa(past(rgbf(h)))
# ---------- tinte decise a mano: nome del materiale -> colore finale
TINTE=dict(oak='#efc48c',oakd='#e6b079',walnut='#d98d70',black='#9a6a58',blackm='#a97a6c',wallm='#fdeed8',clay='#f3b9a6',sage='#bcd6b4',ceilm='#fff1de',cement='#fff0dd',steel='#e9ddd6',brass='#f0bf6a',white='#fff3e2',porc='#fff6ea',
 linen='#fbe9d3',linenw='#fff3e2',sagef='#a9cb9f',rust='#e98472',ink='#93a5e0',teddy='#fdebd6',waffle='#ffe9d6',knit='#d6c8ee',felt='#dfa77c',deck='#e9b983',rail='#fff3e2',cav='#fbeadb',front='#f2a396',top='#fff3e0',ind='#8b6a6c',ovg='#8b6a6c',sinkin='#cdbcb8',
 coatm='#f3c05c',shoji='#fff1dc',mat_='#a9b8ec',mouse='#fff3e2',kc='#fff3e2',kc2='#c3aede',kc3='#ee8f80',radi='#fff3e2',cord='#f4d29c',gpu='#bba8c4',mobo='#a9c9b0',tray='#e4dcf2',basin='#fff6ea',pc='#fff',soil='#9c6a50',potc='#ee9a86',divano='#eab39f',**{'pass':'#fff4e2'},
 bearn='#6d4a48',twig='#b07f5f',bud='#f7a9b4',occhi='#54383c',luce='#ffffff',nvd='#8f7f88',rk='#fff3e0',digi='#000000',tea='#d59a72',mug='#b9d6ae',imkw='#fff3e2',spago='#e0c29a')
LISCI={'mirror'}            # non si toccano
def tinta(n,c): return TINTE.get(n) or (c if n.startswith('lk') else pastello(c))
def par(n,c,rough,metal,spec,coat):
    """parametri di mat() in versione pasta modellabile"""
    if n in LISCI or n.startswith(('sky','led','rgb')): return c,rough,metal,spec,coat
    if n=='occhi': return TINTE[n],.25,0,.5,.5
    return tinta(n,c),max(rough,.42) if n not in('porc','basin','ind','ovg') else .22,0,min(spec,.35),min(coat,.35)
_MED={}
def media(cart,tex):
    if tex not in _MED:
        import cv2; _MED[tex]=lin(cv2.imread(cart+tex+'_diff.jpg')[...,::-1]/255.).reshape(-1,3).mean(0)
    return np.array(_MED[tex])
def base(cart,name,tex,tint,sat,val,gray):
    if name in TINTE: return TINTE[name]
    if gray: return pastello(tint or '#ffffff')          # nelle stoffe la tinta e' gia' il colore voluto
    c=media(cart,tex)*val*(lin(rgbf(tint)) if tint else 1); return pastello(hexa(gam(np.clip(c,0,1))))
RILIEVO={'curly_teddy_natural':.42,'knitted_fleece':.40,'caban':.35,'waffle_pique_cotton':.35,'hessian_230':.25,'rough_linen':.16,'poly_wool_herringbone':.3,'wool_boucle':.4}
# ---------- immagini
def lune(a):   # le fasi lunari del quadro sono a pixel: qui tonde
    h,w=a.shape[:2]; k=3; y,x=np.mgrid[0:h*k,0:w*k]; x,y=(x+.5)/k,(y+.5)/k; o=np.zeros((h*k,w*k,3),np.uint8); o[:]=a[5,5]
    for i,(t,sx) in enumerate(((1,1),(.4,1),(-.4,1),(-1,1),(.4,0),(-.4,0),(1,1))):   # t: dove finisce la parte di sinistra; sx: a sinistra c'e' lo scuro
        u,v=(x-w*(.0875+.1375*i))/76,(y-h/2)/76; D=u*u+v*v<1; q=u<t*np.sqrt(np.maximum(1-v*v,0)); o[D]=(213,230,239); o[D&(q==bool(sx))]=(51,42,38)
    import cv2; return cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA)
def immagine(p,kind='art'):
    """versione pastello di un'immagine su disco; torna il percorso del file nuovo"""
    import cv2
    d=os.path.join(os.path.dirname(p),'kaw'); os.makedirs(d,exist_ok=True); q=os.path.join(d,kind+'4_'+hashlib.md5(p.encode()).hexdigest()[:6]+'_'+os.path.splitext(os.path.basename(p))[0]+'.png')
    if os.path.exists(q) and os.path.getmtime(q)>os.path.getmtime(p): return q
    a=cv2.imread(p,cv2.IMREAD_UNCHANGED); 
    if a is None: return p
    if a.dtype==np.uint16: a=(a/257).astype(np.uint8)
    if a.dtype!=np.uint8: a=np.clip(gam(np.clip(a,0,1))*255,0,255).astype(np.uint8)
    if a.ndim==2: a=cv2.cvtColor(a,cv2.COLOR_GRAY2BGR)
    al=a[...,3] if a.shape[2]==4 else None; a=a[...,:3]
    if 'a_moon' in p: a=lune(a)
    if kind=='tex':
        m=max(a.shape[:2]); s=min(1,1024/m); a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); a=cv2.medianBlur(a,9); a=cv2.medianBlur(a,9); a=cv2.bilateralFilter(a,15,28,15)
        if al is not None: al=cv2.resize(al,a.shape[1::-1],interpolation=cv2.INTER_AREA)
        o=past(a[...,::-1]/255.,.54,.40,1.3,.12,False)
    elif kind=='schermo': o=past(a[...,::-1]/255.,.36,.58,1.2,.14,False)
    else: o=past(a[...,::-1]/255.,.42,.53,1.2,.135,False)
    o=(np.clip(o,0,1)*255+.5).astype(np.uint8)[...,::-1]; o=np.dstack([o,al]) if al is not None else o; cv2.imwrite(q,o); return q
# materiali dei modelli resi in tinta unita
TUTTO=dict(modern_arm_chair_01_legs='#efc48c',modern_arm_chair_01_pillow='#c7d2f2',modern_wooden_cabinet='#fbe8da',wooden_display_shelves_01='#f4dfbf',wicker_basket_01='#f0d2a8',wicker_basket_02='#f3dcc0',wooden_bowl_01='#e2a56e',wooden_bowl_02='#ee9a86',
 wooden_cutting_board='#e2a56e',wooden_spoon='#e2a56e',wooden_stool_02='#f4dfbf',carved_wooden_plate='#f2a99e',carved_wooden_elephant='#c9d4f0',chess_set_pieces_white='#fff6ee',chess_set_pieces_black='#e59f9c',ceramic_vase_01='#ee9a86',ceramic_vase_02='#a9b8ec',
 ceramic_vase_03='#f3c566',ceramic_vase_04='#c3aede',brass_vase_03='#f3d08c',concrete_cat_statue='#eadff3',marble_bust_01='#fff4f0',ceramic_pot='#ee9a94',Camera_01_strap='#e59f9c',wine_bottles_01_glass_green='#a9d1b0',wine_bottles_01_glass_orange='#f4bd95',
 wine_bottles_01_glass_yellow='#f6dc98',wine_bottles_01_glass_clear='#f5c3cb',wine_bottles_01_seal_cork='#ee9a94',wine_bottles_01_wine_red='#a9d1b0',wine_bottles_01_wine_light_red='#f5c3cb',wine_bottles_01_wine_clear='#f6dc98',wine_bottles_01_ftero_vinea_01='#fff7ee',
 wine_bottles_01_ftero_vinea_02='#fff7ee',wine_bottles_01_intertwine='#fff7ee',wine_bottles_01_clearwater='#fff7ee',vintage_electric_kettle='#f6b9b4',vintage_electric_kettle_glass='#f6b9b4',tea_set_01='#d7e6f3',desk_lamp_arm_01='#ee9a94',boombox_speakers='#d9b9c6')
# ---------- modelli scaricati: stessa forma, superficie liscia e colori pastello
def modello(name,obs):
    import bpy; visti=set()
    for o in obs:
        for m in o.data.materials:
            if not m or m.name in visti or not m.use_nodes: continue
            visti.add(m.name); T=[]
            if m.name.split('.')[0] in TUTTO:
                nt=m.node_tree; nt.nodes.clear(); p=nt.nodes.new('ShaderNodeBsdfPrincipled'); u=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(p.outputs[0],u.inputs[0]); p.inputs['Base Color'].default_value=(*lin(rgbf(TUTTO[m.name.split('.')[0]])),1); p.inputs['Roughness'].default_value=.55; p.inputs['Specular IOR Level'].default_value=.3; continue
            def su(nt,sock,prof=0):
                for l in sock.links:
                    n=l.from_node
                    if n.type=='TEX_IMAGE':
                        if n not in T: T.append(n)
                    elif n.type=='GROUP' and n.node_tree:
                        for g in n.node_tree.nodes:
                            if g.type=='TEX_IMAGE' and g not in T and g.image and g.image.colorspace_settings.name!='Non-Color': T.append(g)
                        if prof<8: [su(nt,i,prof+1) for i in n.inputs if i.type=='RGBA']
                    elif prof<8: [su(nt,i,prof+1) for i in n.inputs]
            for p in [n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']:
                I=p.inputs; L=m.node_tree.links; vetro=I['Transmission Weight'].default_value>.5
                if I['Base Color'].is_linked: su(m.node_tree,I['Base Color'])
                elif not vetro: c=I['Base Color'].default_value; I['Base Color'].default_value=(*lin(rgbf(pastello(tuple(c)))),1)
                if vetro: continue
                for k,v in (('Roughness',.6),('Metallic',0),('Specular IOR Level',.25),('Normal',None),('Coat Weight',0)):
                    for l in list(I[k].links): L.remove(l)
                    if v is not None: I[k].default_value=v
            for n in T:
                if not n.image: continue
                f=bpy.path.abspath(n.image.filepath,library=n.image.library)
                if os.path.exists(f): im=bpy.data.images.load(immagine(f,'tex'),check_existing=True); im.alpha_mode=n.image.alpha_mode; n.image=im
# ---------- disegni ripetuti: parquet a doghe tonde, piastrelle, quadretti   nome materiale -> (disegno, lato in metri, forza del rilievo)
DISEGNI=dict(floorm=('doghe',2.4,.6,('#f0c98f','#eabf80','#f4d19c','#e8ba7a','#edc488','#d39a5c')),tile=('piastrelle',.8,.7,('#fff4e4','#fcdfd3','#efd3c2')),pavb=('piastrelle',1.6,.6,('#fff4e4','#a9bce6','#d9cfd8')),deck=('doghe',2.4,.5,('#e6b57c','#dcaa70','#ecc08a','#e0af76','#e3b27a','#c08a55')),
 rgcam=('scacchi',.96,0,('#f7b3ae','#fff2e2')),rgs=('tartan',1.05,0,('#dd7f68','#fff0dc','#f0c070')),runner=('scacchi',.72,0,('#a9cb9f','#fff2e0')),plaidt=('tartan',.52,0,('#dd7763','#fff0dc','#8f5f4e')),vrosa=('vichy',.16,0,('#f08f86','#fff3e4')),vgiallo=('vichy',.16,0,('#f0b95c','#fff3e4')),vverde=('vichy',.16,0,('#94bd8b','#fff3e4')),vblu=('vichy',.16,0,('#93a5e0','#fff3e4')),vmattone=('vichy',.20,0,('#dd7763','#fff3e4')))
def _nor(h,k):
    gx=np.roll(h,-1,1)-np.roll(h,1,1); gy=np.roll(h,-1,0)-np.roll(h,1,0); n=np.stack([-gx*k,gy*k,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); return ((n*.5+.5)*255+.5).astype(np.uint8)
def disegno(cart,dis,suf='_diff'):
    import cv2
    nome,lato,_,col=dis; d=os.path.join(cart,'kaw'); os.makedirs(d,exist_ok=True); k=hashlib.md5(repr(dis).encode()).hexdigest()[:8]; f=lambda s:os.path.join(d,f'{nome}3_{k}{s}.png')
    if os.path.exists(f(suf)): return f(suf)
    N=2048; rg=np.random.default_rng(5); y,x=np.mgrid[0:N,0:N]/N; C=np.array([rgbf(c) for c in col]); h=np.ones((N,N)); amp=0
    if nome=='doghe':   # assi larghe 17 cm con gli spigoli tondi
        R=14; j=(y*R).astype(int); off=np.array([(k*.382)%1 for k in range(R)])[j]; Lw=2; u=(x+off)%1*Lw; i=u.astype(int); fx=np.minimum(u-i,1-(u-i))*lato/Lw; fy=np.minimum(y*R-j,1-(y*R-j))*lato/R
        r=.014; qx=np.maximum(r-fx,0); qy=np.maximum(r-fy,0); e=np.hypot(qx,qy)/r; h=np.sqrt(np.clip(1-e*e,0,1)); P=C[rg.integers(0,5,(R,Lw))[j,i]]; m=np.clip((h-.25)/.5,0,1)[...,None]; P=P*m+C[5]*(1-m)
        vena=cv2.GaussianBlur(rg.standard_normal((N,N)).astype(np.float32),(0,0),sigmaX=90,sigmaY=5,borderType=cv2.BORDER_REFLECT); P=P*(1+vena/vena.std()*.012)[...,None]; amp=34
    elif nome=='piastrelle':
        R=8; u,v=x*R,y*R; i,j=u.astype(int),v.astype(int); a=np.abs(u-i-.5); b=np.abs(v-j-.5); g=.025; rr=.13; q=np.hypot(np.maximum(a-(.5-g-rr),0),np.maximum(b-(.5-g-rr),0))-rr; h=np.sqrt(np.clip(1-np.clip((q+.09)/.09,0,1)**2,0,1)); m=np.clip(-q/.012,0,1)[...,None]
        P=np.where(((i+j)%2)[...,None]==0,C[0],C[1]); P=P*m+C[2]*(1-m); amp=26
    elif nome=='vichy':   # quadretti della tovaglia: righe semitrasparenti che si incrociano
        R=4; a=((x*R*2).astype(int)%2+(y*R*2).astype(int)%2)/2.; P=C[1]*(1-a[...,None])+C[0]*a[...,None]
    elif nome=='tartan':
        t=lambda u:np.select([u<.34,u<.37,u<.43,u<.46,u<.80,u<.83,u<.89,u<.92],[1.,.15,1.,.15,.0,2.,.0,2.],.0)
        R=2; A,B=t(x*R%1),t(y*R%1); c=lambda v:np.where((v>=1.5)[...,None],C[2],C[1]*(1-np.minimum(v,1))[...,None]+C[0]*np.minimum(v,1)[...,None]); P=(c(A)+c(B))/2
    else:   # scacchi
        R=8; P=np.where((((x*R).astype(int)+(y*R).astype(int))%2)[...,None]==0,C[0],C[1])
    if nome in('vichy','tartan','scacchi'): P=cv2.GaussianBlur(np.pad(P,((8,8),(8,8),(0,0)),'wrap').astype(np.float32),(0,0),2.5)[8:-8,8:-8]
    cv2.imwrite(f('_diff'),(np.clip(P,0,1)*255+.5).astype(np.uint8)[...,::-1]); cv2.imwrite(f('_nor'),_nor(cv2.GaussianBlur(h.astype(np.float32),(0,0),1.5),amp*.5)[...,::-1]); return f(suf)

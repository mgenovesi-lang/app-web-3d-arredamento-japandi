"""pianta: immagine renderizzata dall'alto (se c'e') + muri pieni dal modello"""
import json,os,numpy as np; from PIL import Image,ImageDraw
from percorsi import S,O,KAW,PK; NERO,CHIARO,FONDO=('#d6a48b','#fff6ea','#fbe9e2') if KAW else ('#191917','#f4f1ea','#e4ddd2')   # muri, soglie, sfondo
X0,X1,Y0,Y1=-.6,18.5,-2.6,8.5; K=4; PX=66; W,H=int((Y1-Y0)*PX),int((X1-X0)*PX)
P=lambda p:((p[1]-Y0)*PX*K,(p[0]-X0)*PX*K)
def furniture(im):   # mobili alti tagliati dalla sezione: legno invece di nero
    import cv2
    a=np.array(im); m=(a.max(-1)<(70 if KAW else 14)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((4,4),np.uint8)); m[770:918,601:]=0; n,l,st,_=cv2.connectedComponentsWithStats(m)
    q=np.zeros_like(m)
    for i in range(1,n):
        if st[i,4]>60: q[l==i]=1
    q=cv2.dilate(q,np.ones((3,3),np.uint8)); a[q>0]=(243,212,178) if KAW else (176,138,99); e=q-cv2.erode(q,np.ones((3,3),np.uint8)); a[e>0]=(222,176,146) if KAW else (128,96,66); return Image.fromarray(a)
import math
a=math.radians(-22.2); Sf=lambda x,y:(13.31+x*math.cos(a)-y*math.sin(a),-.95+x*math.sin(a)+y*math.cos(a))
inside=Image.new('L',(W*K,H*K),0); di=ImageDraw.Draw(inside)
for poly in ([(-.34,-.34),(11,-.34),(11.05,4.4),(11.0,5.5),(11.0,8.38),(8.64,8.38),(8.64,5.94),(-.34,5.94)],[(10.8,-.2),Sf(-2.75,-.3),Sf(2.8,-.3),Sf(2.8,6.39),Sf(-1.3,6.39),(14.79,5.0),(14.79,7.85),(10.9,7.85)],[(8.60,-.30),(8.69,-1.15),(12.90,-1.95),(13.25,-1.25),(10.9,-.3)]): di.polygon([P(p) for p in poly],fill=255)
def disegna(f):
    im=furniture(Image.open(f).convert('RGB')).resize((W*K,H*K),Image.LANCZOS) if os.path.exists(f) else Image.new('RGB',(W*K,H*K),FONDO)
    im=Image.composite(im,Image.new('RGB',im.size,'#fff6f0' if KAW else NERO),inside); d=ImageDraw.Draw(im)
    for k,p in json.load(open(S+'walls.json')): d.polygon([P(q) for q in p],fill=NERO if k=='w' else CHIARO)
    return im.resize((W,H),Image.LANCZOS)
im=disegna(S+'out/plan_top.png'); im.save(O+f'{PK}.webp',quality=90,method=6); im.save(S+'out/plan_final.png'); print(im.size)
from planrett import px
for k in (3,6): r0,r1,c0,c1=px(); disegna(S+f'out/plan_top_{k}.png').crop((c0,r0,c1,r1)).save(O+f'{PK}-{k}.webp',quality=90,method=6)

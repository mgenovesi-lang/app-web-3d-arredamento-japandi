"""contorni delle stanze (metri, interno delle pareti) e loro tinte nella versione kawaii; usato dalle pareti e dalla vista casetta"""
import math; import numpy as np
SA=math.radians(-22.2); Sf=lambda x,y:(13.31+x*math.cos(SA)-y*math.sin(SA),-.95+x*math.sin(SA)+y*math.cos(SA))
SP=.30; HT=2.86; PED=.20; MUR=.34   # spessore e altezza delle pareti, altezza della pedana
def rett(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]   # lati: 0 sud, 1 est, 2 nord, 3 ovest
# P: contorno interno antiorario;  C: contorno per la casetta, se diverso;  A: lato -> aperture (da, a, sotto, sopra) in metri dal primo vertice del lato;  T: lato -> striscia (m) di mobili alti da togliere quando quel lato e' davanti
Z=dict(
 studio=dict(P=rett(0,0,3.77,3.15),A={0:[(.62,1.98,.9,2.5)],2:[(3.77-3.52,3.77-2.72,0,2.12)]},T={2:.40}),
 neonata=dict(P=rett(0,3.25,2.48,5.6),A={1:[(3.95-3.25,4.70-3.25,0,2.12)],3:[(5.6-5.22,5.6-4.13,.9,2.5)]},T={}),
 camera=dict(P=rett(3.87,0,7.55,4.33),A={0:[(.72,2.11,.9,2.5)],2:[(7.55-6.65,7.55-5.85,0,2.12)]},T={3:.75}),
 salotto=dict(P=rett(7.65,0,10.76,4.33),A={0:[(1.09,2.49,0,2.5)],1:[(2.62,3.55,0,2.35)],2:[(10.76-10.46,10.76-9.66,0,2.12)]},T={}),
 corridoio=dict(P=rett(2.6,4.43,11.02,5.6),C=rett(2.6,4.43,10.7,5.6),A={0:[(5.85-2.6,6.65-2.6,0,2.12),(9.66-2.6,10.46-2.6,0,2.12)],1:[(.17,.97,0,2.12)],2:[(10.7-10.5,10.7-9.75,0,2.12)]},T={}),
 bagno=dict(P=rett(8.98,5.72,10.80,8.2),A={0:[(.77,1.52,0,2.12)],3:[(8.2-7.6,8.2-6.51,1.25,2.45)]},T={}),
 wc=dict(P=rett(11.02,6.5,13.25,7.65),A={0:[(11.18-11.02,11.88-11.02,0,2.12)]},T={}),
 attesa=dict(P=[(11.02,4.27),(13.83,4.27),(14.45,4.95),(14.45,7.65),(13.35,7.65),(13.35,6.4),(11.02,6.4)],A={1:[(.11,.83,0,2.12)],2:[(5.98-4.95,6.92-4.95,0,2.12)],5:[(13.35-11.88,13.35-11.18,0,2.12)],6:[(6.4-5.40,6.4-4.60,0,2.12)]},T={4:.5,5:(.42,.05,1.25)},B={4,5}),
 cucina=dict(P=[(10.81,.0),Sf(-2.55,0),Sf(0,0),Sf(0,3.36),(13.72,2.45),(13.78,4.15),(10.81,4.15)],A={1:[(2.55-1.48,2.55-.36,.98,2.5)],6:[(4.15-3.55,4.15-2.62,0,2.35)]},T={4:.66}),
 sedute=dict(P=[Sf(.1,0),Sf(2.5,0),Sf(2.5,6.09),Sf(-.55,6.09),Sf(-1.0,5.45),Sf(-.86,3.46),Sf(.1,3.46)],A={0:[(1.09,2.29,.9,2.5)],2:[(.05,.95,0,2.12)]},T={5:.36}),
)
Z['neo3']=Z['neo6']=Z['neonata']; RUOTA={'cucina':-22.2*.5,'sedute':-22.2}
STANZE=[k for k in Z]
def lati(nome): return [45+90*i+RUOTA.get(nome,0) for i in range(4)]   # direzione (gradi) verso cui guarda la camera
def area(P): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1]))/2
def dentro_(p,P,d=0):
    """il punto sta nel contorno allargato di d"""
    Q=orlo(P,d); r=False
    for a,b in zip(Q,Q[1:]+Q[:1]):
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: r=not r
    return r
def orlo(P,d):
    """contorno allargato di d"""
    n=len(P); o=[]
    for i in range(n):
        a,b,c=[np.array(P[(i+k)%n],float) for k in (-1,0,1)]; u=(b-a)/np.linalg.norm(b-a); v=(c-b)/np.linalg.norm(c-b); p,q=np.array((u[1],-u[0])),np.array((v[1],-v[0])); m=p+q; m/=np.linalg.norm(m); o.append(tuple(b+m*d/max(.35,m@p)))
    return o

# tinta delle pareti, tinta della boiserie fino a 92 cm (None = senza)
TINTE=dict(studio=('#fdf0dd',None),neonata=('#fde3d8',None),camera=('#fbe0d6','#fff3e4'),salotto=('#fdf0d6','#fff3e4'),corridoio=('#fdf0da','#f0c996'),bagno=('#d8e3f2',None),wc=('#e8dcf2',None),attesa=('#fce5d8','#f0c996'),cucina=('#fdebc4',None),sedute=('#e6eed7','#fff3e4'))
X0,Y0,PASSO,LX,LY=-.6,-2.8,.02,960,576
def mappa(f):
    """due immagini in pianta: colore della parete e colore della boiserie (trasparente dove non c'e')"""
    import cv2; a=np.zeros((LY,LX,3),np.uint8); a[:]=(214,236,255); b=np.zeros((LY,LX,4),np.uint8); h=lambda c:tuple(int(c[i:i+2],16) for i in (5,3,1))
    for n,(p,q) in TINTE.items():
        P=np.array([[(x-X0)/PASSO,(y-Y0)/PASSO] for x,y in Z[n]['P']]).round().astype(np.int32); cv2.fillPoly(a,[P],h(p)); q and cv2.fillPoly(b,[P],(*h(q),255))
    import os
    for n,im in (('muri',a),('boiserie',b)):   # scritta intera in un colpo solo: piu' processi la leggono insieme
        d=cv2.imencode('.png',im[::-1])[1].tobytes(); q=f+n+'.png'
        if os.path.exists(q) and open(q,'rb').read()==d: continue
        open(q+f'.{os.getpid()}','wb').write(d); os.replace(q+f'.{os.getpid()}',q)

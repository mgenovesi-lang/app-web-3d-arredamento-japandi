import sys,os; src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'quick.py')).read().split('R=[]')[0]; exec(src)
# argomenti: file yaw,pitch,fov nodo ...
R=[]
for a in sys.argv[2:]:
    n,*v=a.split(':'); D,L,V=q('q_'+n); d,e,i=grade(D,L,V); d=u8(d); R.append(np.concatenate([persp(d,*[float(t) for t in w.split(',')],640,520) for w in v],1))
cv2.imwrite(sys.argv[1],np.concatenate(R,0)[...,::-1],[1,90])

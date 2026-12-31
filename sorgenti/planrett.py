"""riquadro della cameretta sulla pianta (gli stessi confini sono nel CSS di index.html, .pl .grow)"""
X0,X1,Y0,Y1=-.6,18.5,-2.6,8.5; PX=66; W,H=int((Y1-Y0)*PX),int((X1-X0)*PX); R=(-.25,2.75,3.0,5.85)   # x da, x a, y da, y a
def px(): return [round(v) for v in ((R[0]-X0)/(X1-X0)*H,(R[1]-X0)/(X1-X0)*H,(R[2]-Y0)/(Y1-Y0)*W,(R[3]-Y0)/(Y1-Y0)*W)]
def css(): r0,r1,c0,c1=px(); return 'left:%.4f%%;top:%.4f%%;width:%.4f%%;height:%.4f%%'%(c0/W*100,r0/H*100,(c1-c0)/W*100,(r1-r0)/H*100)
if __name__=='__main__': print(px(),css())

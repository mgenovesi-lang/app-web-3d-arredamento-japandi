import math
def S(x,y): a=math.radians(-22.2); return (13.31+x*math.cos(a)-y*math.sin(a),-.95+x*math.sin(a)+y*math.cos(a))
C='corridoio'
N=dict(
 st1=(2.35,1.95,['studio',C],'studio'), bi1=(2.02,3.82,['neonata',C],'neonata'), di1=(3.2,4.35,[C,'studio','neonata','attesa'],'corridoio'),
 co1=(4.9,4.95,[C,'studio','neonata','camera','attesa'],'corridoio'), co2=(7.2,4.95,[C,'camera','salotto','attesa','bagno','neonata'],'corridoio'), co3=(9.55,4.95,[C,'salotto','cucina','bagno','attesa','camera','neonata'],'corridoio'),
 ca1=(5.05,3.55,['camera',C],'camera'), ca2=(4.95,1.0,['camera',C],'camera'),
 sa1=(9.95,3.55,['salotto','cucina',C,'bagno'],'salotto'), sa2=(9.85,.95,['salotto','cucina',C,'bagno'],'salotto'),
 cu1=(11.75,2.75,['cucina','salotto'],'cucina'), cu2=(11.7,1.2,['cucina','salotto'],'cucina'),
 ba1=(9.95,6.45,['bagno',C,'salotto'],'bagno'), at1=(12.0,5.75,['attesa','wc','sedute',C,'neonata','salotto'],'attesa'), at2=(13.85,6.0,['attesa','sedute','wc',C,'salotto'],'attesa'), wc1=(11.75,6.95,['wc','attesa'],'wc'),
 se1=S(-.45,4.9)+(['sedute','attesa'],'sedute'), se2=S(.55,4.02)+(['sedute','attesa'],'sedute'), se3=S(.66,2.62)+(['sedute'],'sedute'), se4=S(.68,5.56)+(['sedute','attesa'],'sedute'))
E=[('st1','di1'),('bi1','di1'),('di1','co1'),('co1','co2'),('co2','co3'),('co1','ca1'),('ca1','ca2'),('co3','sa1'),('sa1','sa2'),('sa1','cu1'),('cu1','cu2'),('co3','ba1'),('co3','at1'),('at1','at2'),('at1','wc1'),('at2','se1'),('se1','se2'),('se2','se3'),('se2','se4'),('se1','se4')]

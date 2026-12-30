import sys; from PIL import Image
from percorsi import S; S+='out/'; N=sys.argv[2:]; I=[Image.open(S+f'v_{n}.jpg').resize((1900,712)) for n in N]; s=Image.new('RGB',(1900,712*len(N))); [s.paste(i,(0,k*712)) for k,i in enumerate(I)]; s.save(S+sys.argv[1],quality=88)

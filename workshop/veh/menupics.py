# the finished menu pictures -> racing/car-<id>.webp (big) and racing/cars.webp (ten small ones in a row for the choice buttons)
import sys,os
from PIL import Image
import numpy as np
def soft(a,w=24): # glow and lightning end softly at the edge of the picture and not in a straight line
    q=np.asarray(a).astype(np.float32).copy(); H,W=q.shape[:2]; y,x=np.mgrid[0:H,0:W]; d=np.minimum(np.minimum(x,W-1-x),np.minimum(y,H-1-y))/w; t=np.clip(d,0,1); q[...,3]*=t*t*(3-2*t); return Image.fromarray((q+.5).astype(np.uint8),'RGBA')
R=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__))+'/out/fin/'; ORDER=sys.argv[2].split(','); W,Hh=300,212; s=Image.new('RGBA',(W*len(ORDER),Hh),(0,0,0,0)); tot=0
for k,n in enumerate(ORDER):
    f=H+n+'.png'; new=os.path.exists(f); a=Image.open(f if new else R+'/racing/car-%s.webp'%n).convert('RGBA')
    if new: a=soft(a)
    if new: a.save(R+'/racing/car-%s.webp'%n,quality=84,alpha_quality=90,method=6)
    b=a.getbbox(); c=a.crop(b); q=min((W-10)/c.width,(Hh-10)/c.height); c=c.resize((round(c.width*q),round(c.height*q)),Image.LANCZOS); s.paste(c,(k*W+(W-c.width)//2,(Hh-c.height)//2)); z=os.path.getsize(R+'/racing/car-%s.webp'%n); tot+=z; print(n,'new' if new else 'OLD',a.size,b,z)
s.save(R+'/racing/cars.webp',quality=82,alpha_quality=88,method=6); print('row',s.size,os.path.getsize(R+'/racing/cars.webp'),'all',tot)

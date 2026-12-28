# puts a newly rendered region into a finished picture, with a soft edge: patch.py full.png part.png out.png left top right bottom (fractions, from the top)
import sys,numpy as np
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGBA')).astype(float); b=np.asarray(Image.open(sys.argv[2]).convert('RGBA')).astype(float); H,W=a.shape[:2]; x0,y0,x1,y1=[float(v) for v in sys.argv[4:8]]; f=14.
X=np.arange(W)[None]; Y=np.arange(H)[:,None]; m=np.clip(np.minimum(np.minimum(X-x0*W,x1*W-X),np.minimum(Y-y0*H,y1*H-Y))/f-.3,0,1)[...,None]
A,B=a[...,3:]/255,b[...,3:]/255; o=A*(1-m)+B*m; c=(a[...,:3]*A*(1-m)+b[...,:3]*B*m)/np.maximum(o,1e-6); Image.fromarray(np.concatenate([c,o*255],2).round().clip(0,255).astype(np.uint8)).save(sys.argv[3]); d=np.abs(a-b).mean(2)*(m[...,0]>0); print('changed',(d>12).sum(),'pixels; border difference',round(float(d[(m[...,0]>0)&(m[...,0]<1)].mean()),2))

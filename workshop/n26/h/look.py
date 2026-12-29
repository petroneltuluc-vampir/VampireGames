# puts the light layers together like the game will. look.py IN OUT.jpg amb sunL sunR glow "r,g,b lining" "r,g,b glow" [width]
import os, sys, cv2, numpy as np, bpy
IN,OUT=sys.argv[1:3]; amb,L,R,gl=map(float,sys.argv[3:7]); lin=np.array([float(v) for v in sys.argv[7].split(',')]); gc=np.array([float(v) for v in sys.argv[8].split(',')])
def rd(n):
    f=IN+'-'+n+'.exr'
    if not os.path.exists(f): return None
    i=bpy.data.images.load(f); i.colorspace_settings.name='Non-Color'; w,h=i.size; a=np.empty(w*h*4,np.float32); i.pixels.foreach_get(a); return a.reshape(h,w,4)[::-1]
sky=rd('sky'); sun=rd('sun'); g=rd('glow'); al=sky[...,3:]; lm=lambda a:a[...,:3].mean(-1,keepdims=True)
v=lm(sky)*amb
if sun is not None: v=v+lm(sun)*L+lm(sun)[:,::-1]*R
bg=np.array([.35,.45,.55])*np.ones_like(sky[...,:3]); c=v*lin
if g is not None: c=c+lm(g)*gl*gc
c=c+bg*(1-al); c=np.clip(c,0,1); c=np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055); w=int(sys.argv[9]) if len(sys.argv)>9 else c.shape[1]; c=cv2.resize((c[...,::-1]*255).astype(np.uint8),(w,int(w*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_AREA); cv2.imwrite(OUT,c,[cv2.IMWRITE_JPEG_QUALITY,92]); print(c.shape,'sky',np.percentile(lm(sky)[al>.99],[5,50,95,99.5]).round(3), 'sun', None if sun is None else np.percentile(lm(sun)[al>.99],[5,50,95,99.5]).round(3))
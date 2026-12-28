# env.py no samples threads -> d/env<no>.npz: what every room reflects, seen from its middle, folded onto an eight-sided map (64 points, y up)
import sys,time; from bl import *; import OpenEXR; no,SPP,TH=[int(a) for a in sys.argv[1:4]]; t0=time.time(); n=64; W=256
h=House(no,relief=False); c=h.cycles(SPP,TH,4); c.cycles.use_denoising=True; c.render.resolution_x=W; c.render.resolution_y=W//2; c.render.image_settings.file_format='OPEN_EXR'; c.render.image_settings.color_depth='32'; c.view_settings.view_transform='Raw'
cam=bpy.data.cameras.new('c'); cam.type='PANO'
try: cam.panorama_type='EQUIRECTANGULAR'
except Exception: cam.cycles.panorama_type='EQUIRECTANGULAR'
o=bpy.data.objects.new('c',cam); c.collection.objects.link(o); c.camera=o; o.rotation_euler=(math.radians(90),0,0); out=[]
f=(np.arange(n)-.5)/(n-2)*2-1 # one point more on every side, so that looking up between two points never leaves the tile
X,Z=np.meshgrid(f,f); y=1-np.abs(X)-np.abs(Z); x=np.where(y<0,(1-np.abs(Z))*np.where(X<0,-1,1),X); z=np.where(y<0,(1-np.abs(X))*np.where(Z<0,-1,1),Z); d=np.stack([x,y,z],2); d/=np.linalg.norm(d,axis=2,keepdims=True)
lon=np.arctan2(d[...,0],-d[...,2]); lat=np.arcsin(np.clip(d[...,1],-1,1)); u=((lon/(2*math.pi)+.5)*W-.5)%W; v=np.clip((.5-lat/math.pi)*(W//2)-.5,0,W//2-1.001)
from scipy.ndimage import gaussian_filter
for r in h.I['names']:
    R=h.I['rooms'][r]; o.location=B(((R['x0']+R['x1'])/2,min(1.7,R['h']*.5),(R['z0']+R['z1'])/2)); fn=S+f'ho/s/_env{no}.exr'; c.render.filepath=fn; bpy.ops.render.render(write_still=True); E=OpenEXR.File(fn).channels(); a=(E['RGBA'] if 'RGBA' in E else E['RGB']).pixels[...,:3].astype(np.float32); os.remove(fn)
    a=np.minimum(a,12.); a=gaussian_filter(a,(1.,1.,0),mode=('nearest','wrap','nearest')); i=np.floor(u).astype(int); j=np.floor(v).astype(int); fu,fv=(u-i)[...,None],(v-j)[...,None]; g=lambda j,i:a[np.clip(j,0,W//2-1),i%W]; out.append((g(j,i)*(1-fu)+g(j,i+1)*fu)*(1-fv)+(g(j+1,i)*(1-fu)+g(j+1,i+1)*fu)*fv)
np.savez(S+f'ho/d/env{no}.npz',a=np.concatenate(out,1)); q=np.concatenate(out,1); from PIL import Image; Image.fromarray((np.clip(q*1.5/(1+q*1.5),0,1)**(1/2.2)*255).astype(np.uint8)).save(S+f'ho/s/env{no}.png'); print(no,'env',q.shape,'%.0fs'%(time.time()-t0))

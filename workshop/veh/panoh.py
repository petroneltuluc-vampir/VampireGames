import numpy as np,sys
from PIL import Image
from scipy.ndimage import map_coordinates
pre,out=sys.argv[1:3]; F=[np.asarray(Image.open(pre+'%d.png'%k).convert('RGB'),float)/255 for k in range(6)]; H,W=2048,4096
v,u=np.meshgrid((np.arange(H)+.5)/H,(np.arange(W)+.5)/W,indexing='ij'); th=(.5-v)*np.pi; ph=(u-.5)*2*np.pi # middle of the picture: +z; u grows towards +x
d=np.stack([np.cos(th)*np.sin(ph),np.sin(th),np.cos(th)*np.cos(ph)],-1); D=[((1,0,0),(0,1,0)),((-1,0,0),(0,1,0)),((0,1,0),(0,0,-1)),((0,-1,0),(0,0,1)),((0,0,1),(0,1,0)),((0,0,-1),(0,1,0))]; o=np.zeros((H,W,3)); best=np.full((H,W),-9.)
for k,(f,up) in enumerate(D):
    f=np.array(f,float); up=np.array(up,float); r=np.cross(f,up); a=d@f; m=a>best; x=(d@r)/np.maximum(a,1e-6); y=(d@up)/np.maximum(a,1e-6); n=F[0].shape[0]; X=(x+1)/2*n-.5; Y=(1-y)/2*n-.5
    for c in range(3): s=map_coordinates(F[k][...,c],[Y,X],order=1,mode='nearest'); o[...,c]=np.where(m,s,o[...,c])
    best=np.where(m,a,best)
Image.fromarray((o*255+.5).astype(np.uint8)).save(out); print(out)

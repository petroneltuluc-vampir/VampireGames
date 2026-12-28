# big.py out names.. : both styles of a material at full size, side by side
import sys,numpy as np; sys.argv,arg=[sys.argv[0]],sys.argv[1:]; from mat import *
R=[]
for n in arg[1:]:
    z=np.load(OUT+n+'.npz'); f=lambda a:z[a].astype(np.float32); nx,ny=f('nx'),f('ny'); nz=np.sqrt(np.clip(1-nx*nx-ny*ny,0,1)); a=srgb(f('col')*np.clip(.5+.62*(nx*-.45+ny*.62+nz*.64),0,2)[...,None]*(1+f('glow'))[...,None]); b=srgb(f('flat'))*(1-np.clip((f('ink')-.55)*4,0,1)[...,None]*.92); R.append(np.concatenate([a,b],1))
Image.fromarray((np.clip(np.concatenate(R),0,1)*255).astype(np.uint8)).save(S+'ho/s/'+arg[0])

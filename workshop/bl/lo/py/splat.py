
import numpy as np,sys
from PIL import Image
out=sys.argv[1]; T=[]
for f in sys.argv[2:]:
    a=np.load(f); P,N=a[:,:3],a[:,3:]; N=N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
    for sd in(1,-1):
        S=62; W,H=400,440; x=((P[:,0]*sd+3.2)*S).astype(int); y=((10.9-P[:,1])*S).astype(int); z=P[:,2]*sd; o=np.argsort(z); im=np.zeros((H,W,3),np.uint8)+40; nz=N[:,2]*sd; c=np.where(nz>0,60+180*np.clip(nz*.7+N[:,1]*.4,0,1),0); 
        for dx in(0,1,2):
            for dy in(0,1,2):
                X=np.clip(x[o]+dx,0,W-1); Y=np.clip(y[o]+dy,0,H-1); im[Y,X]=np.stack([c[o],c[o],np.where(nz[o]>0,c[o],200)],1)
        T.append(im)
n=4; R=[np.concatenate(T[i:i+n]+[np.zeros_like(T[0])]*(n-len(T[i:i+n])),1) for i in range(0,len(T),n)]; Image.fromarray(np.concatenate(R,0)).save(out)

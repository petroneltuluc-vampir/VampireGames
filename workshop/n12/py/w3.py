# compares the comic ways: w3.py name -> name-c.jpg (real, toon, post)
import sys,os,cv2,numpy as np,subprocess; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; sys.path[:0]=[S+'n12/py',S+'n11/it/py']
from back import street; import post
n=sys.argv[1]; D=S+'n12/p/wk/'; im=post.load(D+n+'.png'); N=im.shape[0]; z=np.load(D+n+'.npz'); DY=.05
subprocess.run([sys.executable,S+'hv/toon.py',D+n+'.png',D+n+'.npz',D+n+'t.png',str(N/700.),'.02'],stdout=subprocess.DEVNULL)
over=lambda a,b:a[...,:3]*a[...,3:]+b*(1-a[...,3:]); br=np.clip(street(D+'bk-real0.png',N,dy=DY),0,1); bc=np.clip(street(D+'bk-comic0.png',N,dy=DY),0,1)
post.OUT=N; a=over(im,br); t=post.load(D+n+'t.png'); b=over(t,bc); c=over(np.dstack([post.comic(im,z,False,2.1*N/700.),]),bc)
o=np.concatenate([a,b,c],1); cv2.imwrite(D+n+'-c.jpg',(np.clip(o,0,1)[...,::-1]*255).astype(np.uint8),[1,90])

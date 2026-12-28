# how close is a picture between two to the real one?  midtest.py f..
import sys; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; F=[int(x) for x in sys.argv[1:]]; sys.argv=['comp.py',S+'film/f/z',S+'film/f/_mt','0','1','2']; sys.path.insert(0,S+'film/py'); import comp,mid,numpy as np,cv2,time
L=[]
for f in F:
    t=time.time(); a=mid.between(*[(comp.calm(g),)+tuple(comp.load(g)[1:]) for g in(f-1,f+1)]); t=time.time()-t; r=comp.load(f)[0]; T=lambda x:np.clip(x,0,1)**(1/1.6); e=np.abs(T(a[0])-T(cv2.GaussianBlur(r,(0,0),.7))).mean(-1); m=comp.load(f)[2]; ps=lambda e,w:-20*np.log10(np.sqrt((e**2*w).sum()/w.sum())+1e-9); print(f,'%.1f s'%t,'dB church %.1f man %.1f'%(ps(e,1-m),ps(e,m)),'largest smooth fault %.3f'%cv2.GaussianBlur(e,(0,0),4).max(),flush=True); n=e.shape[0]; ys,xs=np.where(m>.5); L.append(np.concatenate([T(r),T(a[0]),np.repeat(np.clip(e*5,0,1)[...,None],3,-1)],1))
o=np.concatenate(L,0); cv2.imwrite(S+'film/s/mid.png',cv2.resize((o[...,::-1]*255).clip(0,255).astype(np.uint8),(1500,500*len(F)),interpolation=cv2.INTER_AREA))

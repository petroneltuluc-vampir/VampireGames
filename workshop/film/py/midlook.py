# computed pictures of the walk, side by side with the one before: midlook.py f..
import sys; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; F=[int(x) for x in sys.argv[1:]]; sys.argv=['comp.py',S+'film/f/z',S+'film/f/_mt','0','1','2']; sys.path.insert(0,S+'film/py'); import comp,mid,numpy as np,cv2
L=[]; T=lambda x:np.clip(x,0,1)**(1/1.6)
for f in F: a,b=[(comp.calm(g),)+tuple(comp.load(g)[1:]) for g in(f-1,f+1)]; m=mid.between(a,b); L.append(np.concatenate([T(a[0]),T(m[0])],1)); print(f,flush=True)
o=np.concatenate(L,0); cv2.imwrite(S+'film/s/mid.png',cv2.resize((o[...,::-1]*255).clip(0,255).astype(np.uint8),(1560,780*len(F)),interpolation=cv2.INTER_AREA))

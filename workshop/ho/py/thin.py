# thin.py no [workers] : narrow parts (mouldings, frames, ledges) are smaller than a point of the light map; their light is taken from the real surroundings in the room instead of the neighbour in the map
# reads lm<no>.npy, ld<no>_raw.npy (or ld<no>.npy at the first time), h<no>.npz -> ld<no>.npy
import sys,os,time,numpy as np; from scipy.ndimage import distance_transform_edt; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; from scipy.spatial import cKDTree
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; no=int(sys.argv[1]); WK=int(sys.argv[2]) if len(sys.argv)>2 else 2; D=S+'ho/d/'; t0=time.time()
raw=D+f'ld{no}_raw.npy'
if not os.path.exists(raw) or os.path.getmtime(raw)<os.path.getmtime(D+f'lm{no}.npy'): os.replace(D+f'ld{no}.npy',raw)
q=np.load(raw).astype(np.float32); a=np.load(D+f'lm{no}.npy',mmap_mode='r')[...,3]>.5; H,W=a.shape; Z=np.load(D+f'h{no}.npz'); P,N,L,I=Z['P'].astype(np.float32),Z['N'].astype(np.float32),Z['L'].astype(np.float64)*W-.5,Z['I']
e=np.concatenate([I[:,[0,1]],I[:,[1,2]]]); nc,ch=connected_components(coo_matrix((np.ones(len(e),bool),(e[:,0],e[:,1])),shape=(len(P),len(P))),directed=False); ct=ch[I[:,0]]
# every point of the map: chart, place in the room, direction
cm=np.full((H,W),-1,np.int32); pm=np.zeros((H,W,3),np.float32); nm=np.zeros((H,W,3),np.float32); T=L[I]
def bary(t,x,y):
    (ax,ay),(bx,by),(cx,cy)=t; d=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
    if abs(d)<1e-9: return None
    u=((by-cy)*(x-cx)+(cx-bx)*(y-cy))/d; v=((cy-ay)*(x-cx)+(ax-cx)*(y-cy))/d; return u,v,1-u-v
for k in range(len(I)):
    t=T[k]; x0,y0=np.ceil(t.min(0)).astype(int); x1,y1=np.floor(t.max(0)).astype(int); x0=max(x0,0);y0=max(y0,0);x1=min(x1,W-1);y1=min(y1,H-1)
    if x1<x0 or y1<y0: continue
    y,x=np.mgrid[y0:y1+1,x0:x1+1]; w=bary(t,x,y)
    if w is None: continue
    f=(w[0]>=-1e-6)&(w[1]>=-1e-6)&(w[2]>=-1e-6)
    if f.any(): w=np.stack(w,-1)[f]; j=(y[f],x[f]); cm[j]=ct[k]; pm[j]=w@P[I[k]]; nm[j]=w@N[I[k]]
print('charts',nc,'covered %.2f'%(cm>=0).mean(),'%.0fs'%(time.time()-t0),flush=True)
edt=distance_transform_edt(cm>=0); r=np.zeros(nc); f=cm>=0; np.maximum.at(r,cm[f],edt[f]); thin=r<2.4; cnt=np.bincount(cm[f],minlength=nc); small=thin&(r>=1.4)&(cnt>=10); print('narrow charts',thin.sum(),'of them small',small.sum(),'triangles',thin[ct].sum(),'of',len(I))
# points that the narrow charts need, with a border for the smooth reading
need={}; 
for k in np.nonzero(thin[ct])[0]:
    t=T[k]; x0,y0=np.floor(t.min(0)).astype(int)-1; x1,y1=np.ceil(t.max(0)).astype(int)+1; y,x=np.mgrid[max(y0,0):min(y1,H-1)+1,max(x0,0):min(x1,W-1)+1]; y=y.ravel();x=x.ravel(); w=bary(t,x,y)
    if w is None: w=(np.full(len(x),1/3),)*3
    w=np.clip(np.stack(w,-1),0,None); w/=w.sum(1,keepdims=True); c=w@t; d=np.hypot(c[:,0]-x,c[:,1]-y); f=d<1.6; p=w@P[I[k]]; n=w@N[I[k]]
    for i in np.nonzero(f)[0]:
        j=int(y[i])*W+int(x[i]); o=need.get(j)
        if o is None or d[i]<o[0]: need[j]=(d[i],ct[k],p[i],n[i])
J=np.array(list(need)); PJ=np.array([v[2] for v in need.values()],np.float32); NJ=np.array([v[3] for v in need.values()],np.float32); CJ=np.array([v[1] for v in need.values()]); own=cm.ravel()[J]; free=(own<0)|thin[np.maximum(own,0)]; J,PJ,NJ,CJ=J[free],PJ[free],NJ[free],CJ[free]; print('points to fill',len(J),'%.0fs'%(time.time()-t0),flush=True)
# sources: measured points of wide charts (one of four, not the very edge) and of narrow charts
g=np.zeros((H,W),bool); g[::2,::2]=1; f=(cm>=0)&a; tm=thin[np.maximum(cm,0)]&f; wide=f&~tm&(edt>=1.4)&g; s=np.nonzero((wide|tm).ravel())[0]
nn=lambda v:v/(np.linalg.norm(v,axis=1,keepdims=True)+1e-9); X=np.c_[pm.reshape(-1,3)[s],nn(nm.reshape(-1,3)[s])*.30]; tr=cKDTree(X,balanced_tree=False,compact_nodes=False); d,i=tr.query(np.c_[PJ,nn(NJ)*.30],k=20,workers=WK)
v=np.log2(np.maximum(q.reshape(-1,3)[s],0)+2**-9.5); h=np.maximum(d[:,-1:]*.55,.03); w=np.exp(-(d/h)**2)*np.where(tm.ravel()[s][i],1.,.55); val=(v[i]*w[...,None]).sum(1)/w.sum(1,keepdims=True); val=2**val-2**-9.5
R=np.load(D+f'lm{no}.npy',mmap_mode='r'); sm=small[np.maximum(cm,0)]&f; k2=np.nonzero(sm.ravel())[0]; X2=np.c_[pm.reshape(-1,3)[k2],nn(nm.reshape(-1,3)[k2])*.15,cm.ravel()[k2,None]*50.]; me=small[CJ]; d2,i2=cKDTree(X2,balanced_tree=False,compact_nodes=False).query(np.c_[PJ[me],nn(NJ[me])*.15,CJ[me,None]*50.],k=9,workers=WK)
rv=np.asarray(R.reshape(-1,4)[k2,:3]); rv=np.minimum(rv,60.); lv=np.log2(np.maximum(rv,0)+2**-9.5); tp=float(Z['tpu']); h2=1.15/tp/.6; w2=np.exp(-(d2/h2)**2)*(d2<10)+1e-12; v2=(lv[i2]*w2[...,None]).sum(1)/w2.sum(1,keepdims=True); val[me]=2**v2-2**-9.5; print('small ones: points',me.sum())
out=q.reshape(-1,3).copy(); b=out[J].copy(); out[J]=np.maximum(val,0); np.save(D+f'ld{no}.npy',out.reshape(H,W,3).astype(np.float16)); print('light before/after %.3f %.3f'%(b.mean(),val.mean()),'farthest %.2f'%d[:,0].max(),'%.0fs'%(time.time()-t0))

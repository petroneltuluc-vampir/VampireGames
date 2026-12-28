import sys,time,numpy as np
sys.argv=['low.py','bike']; src=open('low.py').read().split('OBJ=[]; GR=')[0]; exec(src)
def lap(V,F,n,l=.5,mu=-.53,fix=None):
    from scipy.sparse import coo_matrix
    a=np.concatenate([F[:,0],F[:,1],F[:,2]]); b=np.concatenate([F[:,1],F[:,2],F[:,0]]); M=coo_matrix((np.ones(len(a)*2),(np.concatenate([a,b]),np.concatenate([b,a]))),shape=(len(V),)*2).tocsr(); M.data[:]=1; d=np.asarray(M.sum(1)).ravel()[:,None]+1e-9
    for _ in range(n):
        for k in(l,mu):
            D=(M@V/d-V)*k; 
            if fix is not None: D[fix,0]=0
            V=V+D
    return V
t=time.time(); V,F=hull(OUTD+'bikeu.grid',.02,True); print('hull',len(F),time.time()-t); V,F=comps(V,F,.05); V=lap(V,F,3,fix=V[:,0]<1e-6)
ar=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; print('smallest areas',np.percentile(ar,[0,1,5,50]))
import fast_simplification,pyfqmr
t=time.time(); v,f=fast_simplification.simplify(V.astype(np.float32),F.astype(np.int32),target_count=3600,agg=5); print('fast',len(f),len(v),time.time()-t)
t=time.time(); q=pyfqmr.Simplify(); q.setMesh(V,F); q.simplify_mesh(target_count=3600,aggressiveness=4,preserve_border=False,verbose=0); v2,f2,_=q.getMesh(); print('pyfqmr',len(f2),len(v2),time.time()-t)
t=time.time(); v3,f3=qem(V,F,3600); print('qem',len(f3),len(v3),time.time()-t)
from scipy.spatial import cKDTree
T=cKDTree(V)
for n,(a,b) in dict(fast=(v,f),pyf=(v2,f2),qem=(v3,f3)).items():
    r=np.random.RandomState(0); w=np.linalg.norm(np.cross(a[b[:,1]]-a[b[:,0]],a[b[:,2]]-a[b[:,0]]),axis=1); i=r.choice(len(b),30000,p=w/w.sum()); u=r.rand(30000,2); u=np.where(u.sum(1,keepdims=True)>1,1-u,u); P=a[b[i,0]]+(a[b[i,1]]-a[b[i,0]])*u[:,:1]+(a[b[i,2]]-a[b[i,0]])*u[:,1:]; d=T.query(P)[0]; d2=cKDTree(P).query(V[::7])[0]; print(n,'low to big: mean %.4f, 99%% %.4f; big to low: mean %.4f 99%% %.4f'%(d.mean(),np.percentile(d,99),d2.mean(),np.percentile(d2,99)))
np.savez('/tmp/red.npz',v=v,f=f,v2=v2,f2=f2,v3=v3,f3=f3)

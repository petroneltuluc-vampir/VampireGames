import sys; sys.path.insert(0,'.')
import faces, time; from body import *
from scipy.sparse import coo_matrix, identity, diags
from scipy.sparse.linalg import spsolve
def patch(b,sel):
    "replace a part of the skin by a smooth sheet that continues the skin around it"
    F=b.F; n=len(b.V); e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]); e=np.unique(np.sort(e,1),axis=0); e=e[e[:,0]!=e[:,1]]; i=np.concatenate([e[:,0],e[:,1]]); j=np.concatenate([e[:,1],e[:,0]]); A=coo_matrix((np.ones(len(i)),(i,j)),shape=(n,n)).tocsr(); dg=np.asarray(A.sum(1)).ravel(); L=diags(1/np.maximum(dg,1))@A-identity(n); L=L.tocsr(); L2=(L@L).tocsr()
    u=np.where(sel)[0]; k=np.where(~sel)[0]; A1=L2[u][:,u].tocsc(); V=b.V.copy()
    for c in range(3): V[u,c]=spsolve(A1,-(L2[u][:,k]@V[k,c]))
    b.V=V; b.h.V=V; b.normals()
def grow_sel(b,s,n):
    for _ in range(n): f=s[b.F].any(1); s=s.copy(); s[b.F[f].ravel()]=True
    return s
def nobag(b,m):
    "take out the inside of the mouth and of the eye sockets: they are small islands of their own in the texture map"
    from scipy.sparse.csgraph import connected_components
    h=b.h; k=h.G=='body'; FT=h.FT[k]; n=len(h.VT); i=np.concatenate([FT[:,0],FT[:,1],FT[:,2],FT[:,3]]); j=np.concatenate([FT[:,1],FT[:,2],FT[:,3],FT[:,0]]); nc,l=connected_components(coo_matrix((np.ones(len(i)),(i,j)),shape=(n,n)),directed=False); lf=l[FT[:,0]]; c=np.bincount(lf); keep=c[lf]>500; b.F=b.F[keep]; b.UV=b.UV[keep]; b.normals(); return (~keep).sum()
for k in map(int,sys.argv[1:]):
    t=time.time(); b=Body(faces.two(k)); m=marks(b); V=b.V; ce,R=b.eyes['l']; ear=vmask(b,'ears')>.05; ear=grow_sel(b,ear&(V[:,1]>7.2)&(np.abs(V[:,0])>.45),1); q=np.abs(V[:,0]); ey=(((q-ce[0])/.27)**2+((V[:,1]-ce[1])/.20)**2<1)&(V[:,2]>.8); ey|=(np.linalg.norm(np.stack([q,V[:,1],V[:,2]],1)-ce,axis=1)<R*1.35)&(V[:,2]>.6)
    patch(b,ear); patch(b,ey); nb=nobag(b,m); print('inside of the mouth: faces out',nb); b.grid(lo=(-1.6,6.4,-1.4),hi=(1.6,9.9,2.6),h=.026,smooth=.45); b.save('../cc/two%d.grid'%k); print(k,'%.1fs'%(time.time()-t),ear.sum(),ey.sum(),{q:m[q] for q in('lips','nose')},'side',b.V[(np.abs(b.V[:,1]-8.)<.06)&(np.abs(b.V[:,2]-.45)<.08)&(b.V[:,0]>0)][:,0].round(2)[:4])

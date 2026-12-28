import sys; sys.path.insert(0,'.')
import faces; from body import *
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
b=Body(faces.two(0)); h=b.h; k=h.G=='body'; FT=h.FT[k]; F=b.F; n=len(h.VT); i=np.concatenate([FT[:,0],FT[:,1],FT[:,2],FT[:,3]]); j=np.concatenate([FT[:,1],FT[:,2],FT[:,3],FT[:,0]]); nc,l=connected_components(coo_matrix((np.ones(len(i)),(i,j)),shape=(n,n)),directed=False); lf=l[FT[:,0]]
for c in np.unique(lf):
    q=b.V[F[lf==c]].reshape(-1,3); print(c,(lf==c).sum(),q.min(0).round(2),q.max(0).round(2),'uv',b.UV[lf==c].reshape(-1,2).min(0).round(2),b.UV[lf==c].reshape(-1,2).max(0).round(2))

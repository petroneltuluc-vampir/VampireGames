import sys; src=open('bust3.py').read(); i=src.index("# ---- the skin: smoothed"); exec(compile(src[:i],'b','exec'))
from scipy.sparse.csgraph import connected_components; from scipy.sparse import coo_matrix
for n,k,V,F,c,m in EX:
    if k!='gloss' or not n.endswith('horn'): continue
    V,F,c=weld(V,F,c); l=connected_components(coo_matrix((np.ones(len(F)*2),(np.concatenate([F[:,0],F[:,1]]),np.concatenate([F[:,1],F[:,2]]))),shape=(len(V),)*2),directed=False)[1]
    A=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; a=np.bincount(l[F[:,0]],A); 
    for j in np.argsort(-a)[:14]: p=V[l==j]; print('%.2f'%a[j],np.round(p.min(0),2),np.round(p.max(0),2),len(p))
print([ (e['c'],e['R']) for e in EY])

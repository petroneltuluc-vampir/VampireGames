import sys; sys.path.insert(0,'.'); from vscene import *; import v_cube,numpy as np
R=v_cube.lowmesh()
for V,F in R: n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); print(len(V),'points',len(F),'triangles, box',V.min(0).round(3),V.max(0).round(3),'thin',int((np.linalg.norm(n,axis=1)<1e-5).sum()))
V,F=R[0]; e={}
for f in F:
    for a in range(3): k=tuple(sorted((f[a],f[(a+1)%3]))); e[k]=e.get(k,0)+1
print('open edges',sum(v==1 for v in e.values()),'of',len(e),'more than two',sum(v>2 for v in e.values()))

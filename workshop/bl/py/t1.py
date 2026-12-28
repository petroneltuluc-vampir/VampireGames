import sys,time,numpy as np; sys.path.insert(0,'.')
import mh
h=mh.Human('male',{'caucasian':1.},muscle=.7,weight=.45)
for g in ['body','helper-l-eye','helper-r-eye','helper-upper-teeth','helper-hair','joint-head','joint-neck','joint-jaw','joint-mouth','helper-l-eyelashes-1','helper-l-eyelashes-2']:
    v=h.V[h.verts(g)]; print(g,len(v),v.min(0).round(2),v.max(0).round(2))
for n in ['scalp_solid','lips_solid','face_solid','eyelids_solid']:
    f=mh.faces_of(n); v=h.V[np.unique(h.F[f])]; print(n,len(f),v.min(0).round(2),v.max(0).round(2),set(h.G[f]))

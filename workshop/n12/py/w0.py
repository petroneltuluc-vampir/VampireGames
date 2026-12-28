import sys; sys.path.insert(0,'.')
from fig import *
import figs_scrubs as mod
reset(64,64,4); f=mod.build(); print(BN); J=f.b.J
for n in BN: print(n,np.round(J.get(n,f.b.RB[n]),2))
print('eye',f.hv.T(np.array([[0,8.13,1.1]])).round(2),'V',f.b.V.min(0).round(2),f.b.V.max(0).round(2))
for k in ('scrubs_h_shirt','scrubs_h_band','scrubs_h_plast','scrubs_h_white','scrubs_h_red'):
    P,F,C=sculpted.load(OUT+k+'.bin'); print(k,len(P),P.min(0).round(2),P.max(0).round(2))

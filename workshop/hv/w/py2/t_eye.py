import sys; sys.path.insert(0,'.')
from fig import *
z=np.load(OUT+'me.low.npz'); P=z['P']*10; F=z['F']; N=z['N']; e=z['eye']*10; print('eye',e.round(3)); k=(np.abs(P[:,0]-e[0])<.35)&(np.abs(P[:,1]-e[1])<.35)&(P[:,2]>.6); 
for p,n in zip(P[k],N[k]): print(p.round(3),n.round(2))
f=Fig('me',__import__('faces').vlad(2),'m',curl=[.25,.35,.42,.48,.52],spread=.05,headk=1.04,shape=slim(waist=.13,belly=.20,chest=.03)); V=f.b.V[f.b.used]
T=cKDTree(V[:,:2]*1); 
for x,y in ((.34,16.69),(.34,16.55),(.34,16.85),(0,15.55),(0,15.65),(0,15.75),(0,15.45),(0,15.3)): i=[j for j in T.query_ball_point([x,y],.06) if V[j,2]>.8]; print((x,y),'front z',V[i][:,2].max().round(3) if i else None)

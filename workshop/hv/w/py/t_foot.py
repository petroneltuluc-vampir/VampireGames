import sys; sys.path.insert(0,'.')
from fit import *; import faces
for sex,f in (('m',faces.vlad(2)),('f',faces.nocta(1))):
    b=Full(f,sex); V=b.V[b.used]; A=b.J['L_Foot']; T=b.J['L_Toe0']; k=(V[:,0]>.2)&(V[:,1]<1.6); q=V[k]; d=T-A; l=np.hypot(d[0],d[2]); c,s=d[2]/l,d[0]/l; p=q-np.array([A[0],0,A[2]]); L=np.stack([p[:,0]*c-p[:,2]*s,p[:,1],p[:,0]*s+p[:,2]*c],1); print(sex,'foot box',L[L[:,1]<.6].min(0).round(2),L[L[:,1]<.6].max(0).round(2),'ankle',A.round(2),'toe',T.round(2),'len',l.round(2))
    for z in np.arange(-.6,2.2,.3): m=(np.abs(L[:,2]-z)<.12)&(L[:,1]<1.2); print('  z%.1f'%z,'x',L[m][:,0].min().round(2),L[m][:,0].max().round(2),'top',L[m][:,1].max().round(2))
    print('  levels:'); 
    for y in (2,3,4,5,6,7,8,8.5,9,9.5,10,10.5,11,12,13,14,14.5,15,15.5): m=(np.abs(V[:,1]-y)<.13)&(np.abs(V[:,0])<(2.4 if y<14.6 else 1.2)); w=V[m]; print('  y%.1f'%y,'x',w[:,0].min().round(2),w[:,0].max().round(2),'z',w[:,2].min().round(2),w[:,2].max().round(2),'| left leg x',w[w[:,0]>0][:,0].min().round(2))
    M=b.marks if hasattr(b,'marks') else None; e=b.eyes['l']; print('  eye',e[0].round(2),e[1].round(3),'top',V[:,1].max().round(2),'k',round(b.k,3),'hk',round(b.hk,3))

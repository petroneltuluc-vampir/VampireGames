import sys; sys.path.insert(0,'.')
from fit import *
import faces
for sx,h in (('m',faces.vlad(0)),('f',faces.nocta(1))):
    b=Full(h,sx); print(sx,{k:tuple(np.round(v,2)) for k,v in b.J.items() if k[0]!='R'}); V=b.V[b.used]; arm=np.abs(V[:,0])>b.J['L_UpperArm'][0]-.25+np.maximum(0,b.J['L_UpperArm'][1]-1.3-V[:,1])*.55
    for y in np.arange(1,18.5,1.): k=(np.abs(V[:,1]-y)<.12)&~arm; print(' y %4.1f x %.2f  z %.2f .. %.2f'%(y,np.abs(V[k][:,0]).max() if k.any() else 0,V[k][:,2].min() if k.any() else 0,V[k][:,2].max() if k.any() else 0),end=';')
    e=b.eyes['l']; print('\n eye',e[0].round(2),round(e[1],3),'top',V[:,1].max().round(2)); T=np.where(vm:=(np.abs(V[:,0])<.1)&(V[:,2]>0))[0]; print(' front line',[(round(float(y),1),round(float(V[T][np.abs(V[T][:,1]-y)<.12][:,2].max()),2)) for y in np.arange(9,17,.5) if (np.abs(V[T][:,1]-y)<.12).any()])

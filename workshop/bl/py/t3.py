import time,sys; sys.path.insert(0,'.')
import faces,numpy as np; from body import *
t=time.time(); b=Body(faces.vlad(2)); print('k',b.k,'shoulder',b.shoulder,b.eyes['l'],time.time()-t); b.grid(); print(b.D.shape,b.D.min(),b.D.max(),time.time()-t); b.save('../cc/vlad.grid')
for p in [(0,8.2,1.9),(0,9.4,.4),(0,6.4,.2),(1.5,6,.2),(0,5,.9),(0,5,2.)]: print(p,b.d(np.array([p]))[0].round(3))
v=b.V[b.V[:,1]>5]; print('widest above 5',np.abs(v[:,0]).max(), 'chest z',b.V[(np.abs(b.V[:,0])<.2)&(np.abs(b.V[:,1]-5.5)<.2)][:,2].max())
b=Body(faces.nocta(1)); b.grid(); b.save('../cc/nocta.grid')

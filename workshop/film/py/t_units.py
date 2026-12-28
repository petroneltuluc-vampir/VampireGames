# every mouth muscle alone on the bare face: how far do corners, lips and cheeks move
import sys,os; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; W0=S+'hv/w/py'; os.chdir(W0); sys.path.insert(0,W0); sys.path.insert(1,S+'bl/py')
import numpy as np,glob; from kit import *; import figs_drac as D
base=CAST['drac']; h0=base(); V0=h0.V.copy(); lips=h0.verts('helper-upper-teeth')
b=base(); V=b.V; 
# corner of the mouth: most sideways points of the lips; upper and lower lip in the middle
import re
T=[os.path.basename(f).split('.target')[0] for f in glob.glob(S+'bl/dl/mpfb2/src/mpfb/data/targets/expression/units/caucasian/*')]; M=[t for t in T if re.search('mouth|cheek|neck|chin|nose',t)]
h=base(); a=h.V.copy(); h.e('mouth-open:1'); d=h.V-a
y=a[:,1]; z=a[:,2]; 
up=np.argmax(d[:,1]*0+ (-d[:,1])) # the point that falls most: chin / lower lip
print('scale',np.ptp(a,0)); 
h=base(); h.e('mouth-corner-puller:1'); dc=np.linalg.norm(h.V-a,axis=1); c=np.argsort(-dc)[:40]; print('corner region',a[c].mean(0),a[c][:,0].min(),a[c][:,0].max())
cl=c[a[c][:,0]>0][:8]
for t in sorted(M):
    h=base(); h.e(t+':1'); q=(h.V-a)[cl].mean(0); print('%-34s corner out %+.3f up %+.3f forward %+.3f | most %.3f'%(t,q[0],q[1],q[2],np.linalg.norm(h.V-a,axis=1).max()))

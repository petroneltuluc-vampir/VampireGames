import sys; from cuts import *
exec(open('old.py').read().split('for n,r in F.items()')[0].split('import *',1)[1])
for n,r in F.items():
    X,L=resample(np.stack([cos(th)*r,sin(th)*r],1),1.); print('old',n,[q for q in rampsAt(X,140,5)])

# where the triangles of a near house part are: tris.py name...
import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ct/py')
import lowkit; from collections import Counter
import numpy as np
for n,k,W,H,cp,ry,F in lowkit.parts():
    if n not in sys.argv[1:]: continue
    c=Counter(); m=Counter()
    for p in k.P:
        t=sum(len(f)-2 for f in p['F']); sz=np.ptp(p['V'],axis=0); key=(p['mat'],len(p['F']),tuple(np.round(sz,2))); c[key]+=t; m[key]+=1
    print(n,sum(c.values()),[(k_,m[k_],v) for k_,v in c.most_common(14)])

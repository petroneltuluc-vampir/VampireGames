import numpy as np, sys, collections; from fold import load
for who in sys.argv[1:]:
    V,F,M=load(who); T=V[F]; N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); A=np.linalg.norm(N,axis=1); N/=A[:,None]+1e-12
    ids={}; I=np.array([ids.setdefault(tuple(np.round(p,4)),len(ids)) for p in V]); E=collections.defaultdict(list)
    for t,f in enumerate(F):
        a=I[f]
        for q in range(3): E[tuple(sorted((a[q],a[(q+1)%3])))].append(t)
    nb=collections.defaultdict(list)
    for e,t in E.items():
        if len(t)==2: nb[t[0]].append(t[1]); nb[t[1]].append(t[0])
    L=[]
    for t,l in nb.items():
        if len(l)>=2:
            c=[float(N[t]@N[q]) for q in l]
            if np.mean(c)<-.15 and max(c)<.35: L.append((M[t][1],np.round(T[t].mean(0),2).tolist(),'area %.3f'%A[t],[round(x,2) for x in c]))
    print(who,len(L)); 
    for x in L: print('   ',*x)

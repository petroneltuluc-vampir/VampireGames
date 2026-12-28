import numpy as np, sys, collections
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/lo/'
for who in sys.argv[1:]:
    z=np.load(S+'out/%s.npz'%who,allow_pickle=True); V=[];F=[];M=[];o=0
    for i in range(int(z['n'])):
        k=str(z['k%d'%i]); m=str(z['m%d'%i]); v=z['V%d'%i]; f=z['F%d'%i]; V.append(v); F.append(f+o); M+= [m]*len(f); o+=len(v)
    V=np.concatenate(V); F=np.concatenate(F); key=[tuple(np.round(p,4)) for p in V]; ids={}; I=np.array([ids.setdefault(k,len(ids)) for k in key]); P=np.array(list(ids.keys()))
    E=collections.defaultdict(list)
    for t,f in enumerate(F):
        a=I[f]
        for q in range(3): E[tuple(sorted((a[q],a[(q+1)%3])))].append(t)
    op=[(e,t) for e,t in E.items() if len(t)==1]; hi=np.percentile(P[:,2],99); print(who,'points',len(P),'tri',len(F),'open edges',len(op),'box',P.min(0),P.max(0))
    c=collections.Counter(M[t[0]] for e,t in op); print(c)
    if len(sys.argv)==2:
        for e,t in op:
            a,b=P[e[0]],P[e[1]]
            if a[2]<.6 and b[2]<.6 and a[1]>8.3 and M[t[0]] in ('skin','metal','gold2','suit','dark'): print(M[t[0]],np.round(a,2),np.round(b,2))

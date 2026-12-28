import numpy as np, sys, collections
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/lo/'
def load(who):
    z=np.load(S+'out/%s.npz'%who,allow_pickle=True); V=[];F=[];M=[];o=0
    for i in range(int(z['n'])):
        m=str(z['m%d'%i]); v=z['V%d'%i]; f=z['F%d'%i]; V.append(v); F.append(f+o); M+=[(i,m,q) for q in range(len(f))]; o+=len(v)
    return np.concatenate(V),np.concatenate(F),M
if __name__=='__main__':
    for who in sys.argv[1:]:
        V,F,M=load(who); T=V[F]; N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); A=np.linalg.norm(N,axis=1); N/=A[:,None]+1e-12
        key=[tuple(np.round(p,4)) for p in V]; ids={}; I=np.array([ids.setdefault(k,len(ids)) for k in key]); P=np.array(list(ids.keys())); E=collections.defaultdict(list)
        for t,f in enumerate(F):
            a=I[f]
            for q in range(3): E[tuple(sorted((a[q],a[(q+1)%3])))].append(t)
        n=0
        for e,t in E.items():
            if len(t)==2 and N[t[0]]@N[t[1]]<.2:
                a,b=P[e[0]],P[e[1]]
                if a[1]>8 and a[2]<-.2 and abs(a[0])<.9: n+=1; print(who,M[t[0]],M[t[1]],np.round(a,2),np.round(b,2),'cos %.2f'%(N[t[0]]@N[t[1]]),'area',np.round(A[t],4),'normals',np.round(N[t[0]],2),np.round(N[t[1]],2))
        print(who,n)

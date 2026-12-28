import sys; sys.path.insert(0,sys.argv[1]); from geo import *
def islands(p):
    n=len(p['pos']); par=list(range(n))
    def f(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for a,b,c in p['i']: par[f(b)]=f(a); par[f(c)]=f(a)
    key={}
    for i in range(n):
        k=(round(p['uv'][i,0],4),round(p['uv'][i,1],4),*np.round(p['pos'][i],3)); 
        if k in key: par[f(i)]=f(key[k])
        else: key[k]=i
    return np.array([f(i) for i in range(n)])
if __name__=='__main__':
    B,P=load()
    for k,p in P.items():
        if k in('vampM','hum2','zom3','zom1') and 0: continue
        L=islands(p); print(k)
        for r in np.unique(L):
            m=L==r
            if m.sum()<30: continue
            u=p['uv'][m]; q=p['pos'][m]; b=np.bincount((p['bone'][m][:,0]),minlength=23).argmax()
            print('  ',m.sum(),'uv',u.min(0).round(2).tolist(),u.max(0).round(2).tolist(),'y',q[:,1].min().round(2),q[:,1].max().round(2),'x',np.abs(q[:,0]).min().round(2),np.abs(q[:,0]).max().round(2),B[b][6:])

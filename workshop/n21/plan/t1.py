from dust2 import *
E,X,bad,Sh,v,sel,G=plan(); T=tangent(X); N=len(X)
def tryit(lo,hi,rmin):
    out=[]
    for a in range(lo,hi-90,5):
        for b in range(a+90,hi,5):
            c=np.linalg.norm(X[b]-X[a]); n=b-a
            if n-c<14: continue
            for k in (.2,.26,.32,.4,.5):
                Q=bez(X[a],T[a],X[b],T[b],k); L=plen(Q); r=minrad(Q)
                if n-L<14 or r<rmin: continue
                I=np.arange(max(0,a-80),min(N,b+80),2); s=sep(Q,X[I]); apart=float((s>13).mean())
                if s.max()<18 or apart<.4: continue
                out.append((round((n-L)+s.max()*.5+apart*30+min(r,40)*.4,1),a,b,k,'gain',round(n-L),'r',round(r),'apart',round(apart,2),'sep',round(float(s.max()))))
    return sorted(out,reverse=True)[:4]
for nm,lo,hi in (('315..590',316,596),('2085..2300',2087,2296),('2455..2645',2455,2645),('2850..3060',2850,3060),('1220..1500',1232,1496)): print(nm,tryit(lo,hi,24))

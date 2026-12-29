# moves the corners a little at random until every ship has its straight piece, no two ways come too close and the length is right
import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n21/plan'); import numpy as np, math
from concurrent.futures import ProcessPoolExecutor
from dust import C,PUT,SH
N=len(C); NEED=np.full(N,26.); WIDE=np.full(N,8.)
for leg,name,sh,rev in PUT: h,hw=SH[name]; NEED[leg]=2*h+30+(26 if name=='battleship' else 0)+(92 if leg==0 else 0); WIDE[leg]=hw
for leg,l in ((1,60),(5,110),(7,100),(9,70)): NEED[leg]=l
def geo(P):
    X=P[:,:2]; r=P[:,2]; D=np.roll(X,-1,0)-X; L=np.hypot(*D.T); U=D/L[:,None]; V=np.roll(U,1,0); a=np.arctan2(V[:,0]*U[:,1]-V[:,1]*U[:,0],(V*U).sum(1)); t=r*np.tan(np.abs(a)/2); s=L-t-np.roll(t,-1); return X,U,L,a,t,s
def cost(P,full=False):
    X,U,L,a,t,s=geo(P); r=P[:,2]; c=(np.maximum(0,NEED-s)**2).sum()*.6+(s.sum()+(r*np.abs(a)).sum()-3072)**2*.05
    c+=(np.maximum(0,56-r)**2).sum()*6+(np.maximum(0,r-88)**2).sum()+(np.maximum(0,np.abs(a)-2.2)**2).sum()*4000
    Q=[];W=[];K=[]
    for i in range(N):
        n=max(2,int(max(0,s[i])/16)); u=np.linspace(t[i],L[i]-t[(i+1)%N],n); Q.append(X[i]+U[i]*u[:,None]); W+= [WIDE[i]]*n; K+=[i]*n
        # the middle of the bend
        b=-np.roll(U,1,0)[i]+U[i]; b/=np.linalg.norm(b)+1e-9; Q.append((X[i]+b*(r[i]/math.cos(a[i]/2)-r[i]))[None]); W.append(8.); K.append(i-.5)
    Q=np.concatenate(Q); W=np.array(W); K=np.array(K); D=np.hypot(Q[:,None,0]-Q[None,:,0],Q[:,None,1]-Q[None,:,1]); k=np.abs(K[:,None]-K[None]); k=np.minimum(k,N-k); need=np.where(k<=1,0,W[:,None]+W[None]+58); need=np.where((k>1),np.maximum(need,112),0); c+=(np.maximum(0,need-D)**2).sum()*.12
    R=np.hypot(*Q.T); c+=(np.maximum(0,R-424)**2).sum()*.5+(np.maximum(0,70-R)**2).sum()*.1
    return c
def run(seed):
    g=np.random.default_rng(seed); P=np.array(C,float); P[:,:2]*=.93; P[:,2]=np.minimum(P[:,2],64); c=cost(P); T=400.
    for k in range(9000):
        Q=P.copy(); i=g.integers(N); s=22*(1-k/9000)+1.2; Q[i,:2]+=g.normal(0,s,2)
        if g.random()<.4: Q[i,2]+=g.normal(0,4)
        if g.random()<.2: Q[(i+1)%N,:2]+=g.normal(0,s,2)
        d=cost(Q); t=T*(1-k/9000)**3+.01
        if d<c or g.random()<math.exp((c-d)/t): P,c=Q,d
    return c,P
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: R=sorted(ex.map(run,range(8)),key=lambda q:q[0])
    for c,P in R[:3]:
        X,U,L,a,t,s=geo(P); print(round(c,2),'straights',[f'{x:.0f}/{n:.0f}' for x,n in zip(s,NEED)],'length',round(s.sum()+(P[:,2]*np.abs(a)).sum())); print('  ',[tuple(round(float(v)) for v in p) for p in P])

# a closed course that winds like a river, with three straight pieces for the jumps. The start lies 215 m behind the last jump
import numpy as np, sys, time, pickle
rng=np.random.default_rng(int(sys.argv[1])); T0=time.time(); best=[]
th=np.linspace(0,2*np.pi,2001); K=np.array([2,3,4,5,6,7])
def resample(x,z):
    d=np.hypot(np.diff(np.append(x,x[0])),np.diff(np.append(z,z[0]))); s=np.concatenate([[0],np.cumsum(d)]); L=s[-1]; n=int(round(L)); t=np.arange(n)*L/n
    return np.interp(t,s,np.append(x,x[0])),np.interp(t,s,np.append(z,z[0])),L
def tang(x,z,w=3):
    a=np.roll(x,-w)-np.roll(x,w); b=np.roll(z,-w)-np.roll(z,w); l=np.hypot(a,b); return a/l,b/l
def curv(x,z,w=4):
    tx,tz=tang(x,z,w); a=np.arctan2(tz,tx); d=np.roll(a,-w)-np.roll(a,w); return np.arctan2(np.sin(d),np.cos(d))/(2*w)
def selfd(x,z,gap=130):
    q=np.stack([x,z],1)[::10]; D=np.hypot(q[:,None,0]-q[None,:,0],q[:,None,1]-q[None,:,1]); i=np.arange(len(q)); g=np.abs(i[:,None]-i[None]); g=np.minimum(g,len(q)-g); D[g<gap//10]=1e9; return D.min()
ss=lambda t: np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
N=0
if __name__=='__main__':
  while time.time()-T0<48:
    N+=1
    a=np.array([rng.uniform(-60,60),rng.uniform(-45,45),rng.uniform(-28,28),rng.uniform(-15,15),rng.uniform(-9,9),rng.uniform(-6,6)]); p=rng.uniform(0,6.28,6); R=rng.uniform(225,262)
    r=R+sum(a[i]*np.sin(K[i]*th+p[i]) for i in range(6))
    if r.min()<110 or r.max()>345: continue
    x,z,L=resample(np.cos(th[:-1])*r[:-1],np.sin(th[:-1])*r[:-1]); n=len(x)
    if not 1560<L<1900: continue
    k=curv(x,z)
    if np.abs(k).max()>1/46: continue
    # three straight places at the right distances
    cs=np.concatenate([[0],np.cumsum(np.abs(np.concatenate([k,k,k])))]); W=145; st=cs[W:W+n]-cs[:n]
    ok=None
    for t3 in np.argsort(st)[:60]:
        c1=(t3+np.arange(470,640,6))%n; t1=c1[np.argmin(st[c1])]; c2=(t1+np.arange(480,720,6))%n; t2=c2[np.argmin(st[c2])]; m=max(st[t1],st[t2],st[t3])
        if ((t3-t2)%n)<360: continue
        if ok is None or m<ok[0]: ok=(m,t1,t2,t3)
    if ok is None or ok[0]>.36: continue
    # meanders everywhere but there
    env=np.ones(n); i=np.arange(n)
    for t in ok[1:]:
        q=(i-t+n//2)%n-n//2; env*=1-ss((q+35)/35)*ss((W+30-q)/35)
    lam=rng.uniform(105,150); m=round(n/lam); fm=rng.uniform(0,.9); ph=2*np.pi*(i/n*m)+fm*np.sin(2*np.pi*i/n*rng.integers(2,5)+rng.uniform(0,6))*2
    A=rng.uniform(8,17); off=A*env*np.sin(ph+rng.uniform(0,6.28)); tx,tz=tang(x,z); X,Z,L2=resample(x-tz*off,z+tx*off)
    k2=curv(X,Z); tight=1/np.abs(k2).max()
    if tight<34 or not 1820<L2<2120 or np.hypot(X,Z).max()>362: continue
    if selfd(X,Z)<112: continue
    f=len(X)/n; T=[int(t*f) for t in ok[1:]]; o=(T[2]+45+215)%len(X); X=np.roll(X,-o); Z=np.roll(Z,-o); k2=np.roll(k2,-o); T=[(t+45-o)%len(X) for t in T]
    wind=np.abs(k2).sum(); sc=wind-10*max(0,ok[0]-.25)
    best.append((sc,wind,ok[0],tight,L2,X,Z,k2,T)); best.sort(key=lambda t:-t[0]); best=best[:5]
  print(N,'tried'); [print('score %.1f bends %.1f rad, straight %.2f, tightest %.0f m, length %.0f'%b[:5],'lips',b[8]) for b in best]
  pickle.dump(best,open(f'c2_{sys.argv[1]}.pkl','wb'))

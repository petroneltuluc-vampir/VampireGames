# looks for a closed course: many bends, none too tight, with straight pieces for the jumps
import numpy as np, sys, time
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1); T0=time.time(); best=[]
th=np.linspace(0,2*np.pi,3001)
K=np.array([2,3,4,5,7,9])
def path(R,a,p):
    r=R+sum(a[i]*np.sin(K[i]*th+p[i]) for i in range(len(K))); x=np.cos(th)*r; z=np.sin(th)*r
    d=np.hypot(np.diff(x),np.diff(z)); s=np.concatenate([[0],np.cumsum(d)]); L=s[-1]; n=int(L); t=np.arange(n)*L/n
    return np.interp(t,s,x),np.interp(t,s,z),L
def curv(x,z):
    tx=np.roll(x,-4)-np.roll(x,4); tz=np.roll(z,-4)-np.roll(z,4); a=np.unwrap(np.arctan2(tz,tx)); a2=np.concatenate([a,a[:20]+np.round((a[-1]-a[0])/(2*np.pi))*2*np.pi]); k=(a2[8:8+len(a)]-a)/8.; return k
def run(k,n,wide): # largest bend within each window
    c=np.concatenate([[0],np.cumsum(np.concatenate([k,k]))]); w=c[wide:wide+n]-c[:n]; return w
N=0
while time.time()-T0<50:
    N+=1
    a=np.array([rng.uniform(-60,60),rng.uniform(-50,50),rng.uniform(-34,34),rng.uniform(-22,22),rng.uniform(-13,13),rng.uniform(-8,8)]); p=rng.uniform(0,6.28,6); R=rng.uniform(250,285)
    x,z,L=path(R,a,p); n=len(x)
    if not 1880<L<2060 or np.hypot(x,z).max()>375 or np.hypot(x,z).min()<120: continue
    k=curv(x,z); m=np.abs(k).max()
    if m>1/39.: continue
    # own distance to itself
    q=np.stack([x,z],1)[::12]; D=np.hypot(q[:,None,0]-q[None,:,0],q[:,None,1]-q[None,:,1]); i=np.arange(len(q)); g=np.abs(i[:,None]-i[None]); g=np.minimum(g,len(q)-g); D[g<14]=1e9
    if D.min()<95: continue
    kk=np.concatenate([k,k]); cs=np.concatenate([[0],np.cumsum(np.abs(kk))])
    def turn(a,b): return cs[a+b]-cs[a]      # sum of bending from a over b metres
    st=np.array([turn(i,150) for i in range(n)]) # 40 m run-up, 110 m flight
    o=np.argsort(st); took=[]
    for i in o:
        if all(min(abs(i-t),n-abs(i-t))>380 for t in took): took.append(int(i))
        if len(took)==3: break
    worst=st[took[2]]; wind=np.abs(k).sum()
    sc=wind-9*max(0,worst-.42)-3*max(0,st[took[1]]-.3)
    best.append((sc,wind,worst,1/m,L,R,a,p,took)); best.sort(key=lambda t:-t[0]); best=best[:6]
print(N,'tried')
for b in best: print('score %.2f bends %.2f rad, straightest three %.2f, tightest %.0f m, length %.0f'%b[:5],'R',round(b[5],1),'a',b[6].round(1).tolist(),'p',b[7].round(2).tolist(),sorted(b[8]))
import pickle; pickle.dump(best,open('course%s.pkl'%(sys.argv[1] if len(sys.argv)>1 else ''),'wb'))

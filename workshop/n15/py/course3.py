# a closed course from bends and straight pieces: the bends are drawn at random, then changed as little as possible until the loop closes
import numpy as np, sys, time, pickle
rng=np.random.default_rng(int(sys.argv[1])); T0=time.time(); best=[]
STR=[(-20,72),(300,456),(1032,1186),(1668,1836)]           # straight: the start, and the three jumps (lips at 345, 1077, 1713)
LEN=1980
def zones(): # bends lie between the straight pieces: [from, to] of each one
    B=[]
    for (a,b),n in [((72,300),3),((456,1032),7),((1186,1344),1),((1344,1668),4),((1836,LEN-20),1)]:
        w=rng.uniform(.75,1.3,n); w*= (b-a)/w.sum(); e=a
        for q in w: B.append((e,e+q)); e+=q
    return B
i=np.arange(LEN)
def shape(B): return np.array([np.where((i>=a)&(i<=b),(1-np.cos(2*np.pi*np.clip((i-a)/(b-a),0,1)))/(b-a),0) for a,b in B]) # each adds up to 1
def walk(ang,F):
    k=ang@F; h=np.cumsum(k); return k,h,np.cumsum(np.cos(h)),np.cumsum(np.sin(h))
if __name__=='__main__':
  N=0; good=0
  while time.time()-T0<45:
    N+=1; B=zones(); F=shape(B); n=len(B); l=np.array([b-a for a,b in B]); amax=l/2/37.
    sg=np.where(rng.random(n)<.62,1,-1); 
    for q in range(1,n):
        if sg[q]==sg[q-1] and rng.random()<.6: sg[q]*=-1
    ang=sg*np.minimum(rng.uniform(.55,1.75,n),amax)
    ang[10]=np.clip(ang[10],-.7,.7); ang[15]=np.clip(ang[15],-.6,.6)
    P=np.cumsum(F,1); ok=False
    for it in range(14):
        k,h,x,z=walk(ang,F); r=np.array([h[-1]-2*np.pi,x[-1],z[-1]])
        if np.abs(r).max()<.02: ok=True; break
        c,s=np.cos(h),np.sin(h); J=np.stack([np.ones(n),-(s*P).sum(1),(c*P).sum(1)]); J[1:]/=60; rr=r.copy(); rr[1:]/=60
        d=-np.linalg.lstsq(J,rr,rcond=None)[0]; m=np.abs(d).max(); ang=ang+d*min(1,.5/m); 
    if not ok: continue
    if (np.abs(ang)>amax*1.03).any() or abs(ang[10])>.75 or abs(ang[15])>.8: continue
    x=x-x.mean(); z=z-z.mean(); R=np.hypot(x,z).max()
    if R>400: continue
    q=np.stack([x,z],1)[::10]; D=np.hypot(q[:,None,0]-q[None,:,0],q[:,None,1]-q[None,:,1]); g=np.abs(np.arange(len(q))[:,None]-np.arange(len(q))[None]); g=np.minimum(g,len(q)-g); D[g<14]=1e9; md=D.min()
    if md<100: continue
    good+=1; wind=np.abs(k).sum(); weak=np.sum(np.abs(ang)<.45); turns=np.sum(np.sign(ang[1:])!=np.sign(ang[:-1])); sc=wind-.9*weak+.35*turns
    best.append((sc,wind,md,1/np.abs(k).max(),R,x,z,k,[345,1077,1713],ang.tolist(),B)); best.sort(key=lambda t:-t[0]); best=best[:5]
  print(N,'tried',good,'good'); [print('score %.1f bends %.1f rad, own distance %.0f, tightest %.0f m, radius %.0f'%b[:5],np.round(b[9],2).tolist()) for b in best]
  pickle.dump(best,open(f'c3_{sys.argv[1]}.pkl','wb'))

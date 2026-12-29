# a closed line for the longer canyon: the old bends stay close to what they were, the new ones are drawn at random, then all change as little as possible until the loop closes
import numpy as np,sys,time,pickle
rng=np.random.default_rng(int(sys.argv[1])); T0=time.time(); LEN=2970; i=np.arange(LEN)
L1,L2,L3=370,280,340
OLD=[[72,139.03,.92888],[139.03,225.71,-.55777],[225.71,300,1.00644],[456,552.07,1.25709],[552.07,643.28,-1.26154],[643.28,708.22,.84054],[708.22,798.44,-.75349],[798.44,881.07,1.06795],[881.07,940.56,.75633],[940.56,1032,.86375],[1186,1344,-.70432],[1344,1436.06,1.25538],[1436.06,1508.83,-.96365],[1508.83,1593.94,1.17996],[1593.94,1668,.7383],[1836,1960,.62933]]
sh=lambda s:0 if s<456 else L1 if s<1344 else L1+L2 if s<1668 else L1+L2+L3
B=[]                                              # (pieces [a,b], old angle or None, largest angle)
for a,b,q in OLD: o=sh(a+1); B.append(([(a+o,b+o)],q,(b-a)/2/36.))
B.append(([(459,522)],None,.87)); B.append(([(522,585)],None,.87))                              # the slot
B.append(([(596+40*k,676+40*k) for k in range(4)],'fork',2.15))                                 # the first fork: the same bend for 120 m
B.append(([(1894,1990)],None,1.3)) # behind the basin of the new cliff
B.append(([(2342+40*k,2422+40*k) for k in range(4)],'fork',2.15)); B.append(([(2560,2654)],None,.9))
B.sort(key=lambda t:t[0][0][0]); n=len(B)
F=np.array([sum(np.where((i>=a)&(i<=b),(1-np.cos(2*np.pi*np.clip((i-a)/(b-a),0,1)))/(b-a),0) for a,b in p)/len(p) for p,_,_ in B]); P=np.cumsum(F,1); amax=np.array([t[2] for t in B])
W=np.interp(i,[0,40,72,300,345,378,452,490,560,650,742,830,1430,1474,1556,1690,1730,1775,1805,1880,1930,2300,2390,2490,2576,2700,2742,2935,2970],[25,21,12.5,13,13,27,25,12,12,30,30,13,13,18,20,20,13,13,28,28,13,13,30,30,13,14,28,28,25])
OUT=(W+21)[::10]; g=np.abs(np.arange(297)[:,None]-np.arange(297)[None]); g=np.minimum(g,297-g); need=OUT[:,None]+OUT[None]; best=[]; N=good=0
while time.time()-T0<45:
    N+=1; ang=np.zeros(n)
    for k,(p,q,m) in enumerate(B): ang[k]=q+rng.normal(0,.22) if isinstance(q,float) else rng.choice([1,1,-1])*rng.uniform(1.85,m) if q=='fork' else rng.choice([-1,1])*rng.uniform(.3,m)
    ang=np.clip(ang,-amax,amax); ok=False
    for it in range(14):
        h=np.cumsum(ang@F); c,s=np.cos(h),np.sin(h); r=np.array([h[-1]-2*np.pi,c.sum(),s.sum()])
        if np.abs(r).max()<.02: ok=True; break
        # the derivative of the end point: a bend turns everything that comes after it
        J=np.stack([np.ones(n),-(s*P).sum(1),(c*P).sum(1)]); J[1:]/=80; rr=r.copy(); rr[1:]/=80; w=np.where([isinstance(t[1],float) for t in B],.6,1.); d=-np.linalg.lstsq(J*w,rr,rcond=None)[0]*w; ang=ang+d*min(1,.5/np.abs(d).max())
    if not ok or (np.abs(ang)>amax*1.04).any(): continue
    fk=[abs(ang[k]) for k,t in enumerate(B) if t[1]=='fork']
    if min(fk)<1.8: continue
    x,z=np.cumsum(c),np.cumsum(s); cx,cz=(x.min()+x.max())/2,(z.min()+z.max())/2; R=max(np.ptp(x),np.ptp(z))/2
    if R>470: continue
    q=np.stack([x,z],1)[::10]; D=np.hypot(q[:,None,0]-q[None,:,0],q[:,None,1]-q[None,:,1])-need; D[g<16]=1e9; md=D.min()
    if md<0: continue
    good+=1; k=ang@F; weak=np.sum(np.abs(ang)<.4); turns=np.sum(np.sign(ang[1:])!=np.sign(ang[:-1])); sc=np.abs(ang).sum()-.9*weak+.3*turns-.012*max(0,R-380)+.01*min(md,40)
    best.append((sc,md,R,1/np.abs(k).max(),x-cx,z-cz,ang.copy(),fk)); best.sort(key=lambda t:-t[0]); best=best[:4]
print(N,'tried',good,'good'); [print('score %.1f room %.0f half size %.0f tightest %.0f m'%b[:4],np.round(b[6],2).tolist()) for b in best]
pickle.dump((best,[(t[0],t[1]) for t in B]),open(sys.argv[2],'wb'))

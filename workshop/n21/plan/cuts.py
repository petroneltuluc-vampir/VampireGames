# looks for places for ramps (straight pieces) and shortcuts (small ways that cut a bend)
import numpy as np, math
from course import *
def bez(P0,T0,P3,T3,k,m=60):
    h=np.linalg.norm(P3-P0)*k; P1=P0+T0*h; P2=P3-T3*h; t=np.linspace(0,1,m)[:,None]
    return (1-t)**3*P0+3*(1-t)**2*t*P1+3*(1-t)*t*t*P2+t**3*P3
def plen(Q): return float(np.hypot(*np.diff(Q,axis=0).T).sum())
def minrad(Q):
    d1=np.diff(Q,axis=0); L=np.hypot(*d1.T); a=np.arctan2(d1[:,0],d1[:,1]); da=np.abs(np.angle(np.exp(1j*np.diff(a)))); return float((.5*(L[1:]+L[:-1])/np.maximum(da,1e-6)).min())
def sep(Q,X): # how far each point of the small way is from the road
    return np.sqrt(((Q[:,None]-X[None])**2).sum(2)).min(1)
def cutsOf(X,lo=100,hi=215,gain=14,ks=(.2,.26,.32)):
    N=len(X); T=tangent(X); out=[]
    for a in range(60,N-60,8):
        for n in range(lo,hi,10):
            b=a+n
            if b>N-40: continue
            c=np.linalg.norm(X[b]-X[a])
            if n-c<gain: continue
            for k in ks:
                Q=bez(X[a],T[a],X[b],T[b],k); L=plen(Q)
                if n-L<gain: continue
                r=minrad(Q)
                if r<30: continue
                I=np.arange(max(0,a-80),min(N,b+80),2); s=sep(Q,X[I]); apart=float((s>13).mean())
                if s.max()<19 or apart<.42: continue
                J=np.r_[0:max(0,a-90),min(N,b+90):N][::4]; far=float(sep(Q[::4],X[J]).min())
                if far<40: continue
                out.append(dict(a=a,b=b,k=k,len=round(L),gain=round(n-L),r=round(r),sep=round(float(s.max())),apart=round(apart,2),far=round(far),score=(n-L)*1.+s.max()*.5+apart*30-max(0,n-L-34)*2+min(r,45)*.3))
    out.sort(key=lambda q:-q['score']); pick=[]
    for q in out:
        if all(q['b']<p['a']-30 or q['a']>p['b']+30 for p in pick): pick.append(q)
    return pick
def rampsOf(X,n=134,lim=9.):
    N=len(X); T=tangent(X); A=np.arctan2(T[:,0],T[:,1]); d=np.abs(np.degrees(np.angle(np.exp(1j*(np.roll(A,-24)-A))))); out=[]
    for a in range(125,N-150,2):
        m=d[a:a+n-24].max()
        if m<lim: out.append((round(float(m),1),a))
    out.sort(); pick=[]
    for m,a in out:
        if all(abs(a-p[1])>175 for p in pick): pick.append((m,a))
    return sorted(pick,key=lambda q:q[1])
def rampsAt(X,lo=112,need=8):
    # a: foot of the ramp. The road under the ramp may bend a little; the road behind its end has to lie straight ahead of whoever jumps
    N=len(X); T=tangent(X); A=np.arctan2(T[:,0],T[:,1]); d=np.abs(np.degrees(np.angle(np.exp(1j*(np.roll(A,-24)-A))))); out=[]
    for a in range(lo,N-190,2):
        e=a+58; P=X[e:e+84]-X[e]; dev=np.abs(P[:,0]*T[e,1]-P[:,1]*T[e,0]); b=d[a:a+36].max(); back=d[a-14:a].max(); out.append((round(float(dev.max()+max(0,b-6)*.5+max(0,back-14)*.3),1),a,round(float(dev.max()),1),round(float(b),1)))
    out.sort(); pick=[]
    for q in out:
        if len(pick)<need and all(abs(q[1]-p[1])>215 for p in pick): pick.append(q)
    return sorted(pick,key=lambda q:q[1])

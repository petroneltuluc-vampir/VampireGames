# picks ramps, hills with a way through below ("pass") and shortcuts that do not get in each other's way, then sets the gates
import numpy as np, math, functools
from cuts import *
def allRamps(X,lo=124,foot=58,fly=80,lim=8):
    N=len(X); T=tangent(X); A=np.arctan2(T[:,0],T[:,1]); d=np.abs(np.degrees(np.angle(np.exp(1j*(np.roll(A,-24)-A))))); J=[]; H=[]
    for a in range(lo,N-190,2):
        e=a+foot; P=X[e:e+fly]-X[e]; dev=np.abs(P[:,0]*T[e,1]-P[:,1]*T[e,0]).max(); b=d[a:a+36].max(); back=d[a-14:a].max(); c=dev+max(0,b-6)*.5+max(0,back-14)*.3
        if c<lim: J.append((a,round(float(c),1)))
        m=d[a:a+98].max()
        if m<17: H.append((a,round(float(m),1)))
    return J,H
def allCuts(X):
    N=len(X); T=tangent(X); out=[]
    for a in range(130,N-120,6):
        for n in range(110,216,8):
            b=a+n
            if b>N-46: continue
            c=np.linalg.norm(X[b]-X[a])
            if n-c<14: continue
            for k in (.2,.26,.32):
                Q=bez(X[a],T[a],X[b],T[b],k); L=plen(Q)
                if n-L<15: continue
                r=minrad(Q)
                if r<31: continue
                I=np.arange(max(0,a-80),min(N,b+80),2); s=sep(Q,X[I]); apart=float((s>13).mean())
                if s.max()<20 or apart<.42: continue
                J=np.r_[0:max(0,a-90),min(N,b+90):N][::4]; far=float(sep(Q[::4],X[J]).min())
                if far<44: continue
                out.append((a,b,k,round(n-L),round(float(s.max())),round(r),round(apart,2),round(L)))
    return out
def choose(X,maxPass=2,maxCut=3,maxJump=9,titan=False,lo=124,fix=(),foot=58,fly=80,lim=8):
    J,H=allRamps(X,lo,foot,fly,lim); K=allCuts(X); N=len(X); E={}
    if titan: # a straight piece where the giant can stand over the road
        T=tangent(X); A=np.arctan2(T[:,0],T[:,1])
        for a in range(200,N-200,2):
            w=np.degrees(np.abs(np.angle(np.exp(1j*(A[a-40:a+41]-A[a]))))).max()
            if w<14: E.setdefault(a-52,[]).append((a+52,30-w*.4,'titan',(a,round(float(w),1))))
    for s,e,v,k,q in fix:
        for z in range(s,e): E.pop(z,None) if z!=s else None
        E[s]=[(e,v,k,q)]
    for a,c in J: E.setdefault(a-16,[]).append((a+foot+fly+2,10-c*.7,'jump',(a,c)))
    for a,m in H: E.setdefault(a-16,[]).append((a+128,6.5-m*.06,'pass',(a,m)))
    for q in K: E.setdefault(q[0]-4,[]).append((q[1]+8,6.5+min(q[3],36)*.1+min(q[4],36)*.03+min(q[5],45)*.03-(q[1]-q[0])*.012,'cut',q))
    @functools.lru_cache(None)
    def best(s,p,c,j,t=0):
        if s>=N-40: return (0.,())
        b=best(s+1,p,c,j,t)
        for e,v,k,q in E.get(s,()):
            if k=='pass' and p>=maxPass or k=='cut' and c>=maxCut or k=='jump' and j>=maxJump or k=='titan' and t: continue
            r=best(min(e,N),p+(k=='pass'),c+(k=='cut'),j+(k=='jump'),t+(k=='titan'))
            w=r[0]+v
            if w>b[0]: b=(w,((k,q),)+r[1])
        return b
    import sys; sys.setrecursionlimit(20000)
    for s in range(N,107,-60): 
        for p in range(maxPass+1):
            for c in range(maxCut+1):
                pass
    return best(108,0,0,0)
def gates(N,sel,step=150):
    G=[]; Z=[]
    for k,q in sel:
        if k=='cut': G+= [q[0]-2,q[1]+6]; Z.append((q[0]-2,q[1]+6))
        elif k=='ship': G+= [q[0]-q[1]-(34 if q[2]=='battleship' else 9),q[0]+q[1]+9]; Z.append((q[0]-q[1]-(34 if q[2]=='battleship' else 9),q[0]+q[1]+9))
        elif k=='titan': G.append(q[0]-50); Z.append((q[0]-50,q[0]+50))
        else: G.append(q[0]-14); Z.append((q[0]-14,q[0]+(126 if k=='jump' else 122)))
    G.sort(); out=[]; 
    if not G or G[0]>210: G=[140]+G
    for i,g in enumerate(G):
        out.append(g); e=G[i+1] if i+1<len(G) else N-60+0
        inside=[z for z in Z if z[0]==g]; a=max([g]+[z[1] for z in inside])  # nothing inside a piece
        gap=e-g; 
        if any(z==(g,e) for z in Z): continue
        last=i+1==len(G); n=max(0,round(gap/step)-1) if not last else max(0,round((N-g)/step)-1)
        end=e if not last else N+30 # the line counts like a gate
        for k in range(1,n+1):
            t=round(g+(end-g)*k/(n+1)); t=max(t,a); 
            if t<N-45: out.append(t)
    out=sorted(set(out)); r=[out[0]]
    for g in out[1:]:
        if g-r[-1]>=48: r.append(g)
    return r

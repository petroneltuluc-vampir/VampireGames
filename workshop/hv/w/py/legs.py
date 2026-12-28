# trouser legs that touch each other were one surface: cut along x = 0 below the crotch, close both inner sides, each leg follows its own bones
import numpy as np
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def ears(P):
    "triangles of a simple polygon (z,y)"
    n=len(P); A=.5*sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n)); I=list(range(n)) if A>0 else list(range(n))[::-1]; T=[]; cr=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    while len(I)>3:
        best=None
        for k in range(len(I)):
            a,b,c=I[k-1],I[k],I[(k+1)%len(I)]; q=cr(P[a],P[b],P[c])
            if q<=1e-9: continue
            if any(cr(P[a],P[b],P[j])>=-1e-9 and cr(P[b],P[c],P[j])>=-1e-9 and cr(P[c],P[a],P[j])>=-1e-9 for j in I if j not in(a,b,c)): continue
            L=[np.hypot(*(np.subtract(P[u],P[v]))) for u,v in((a,b),(b,c),(c,a))]; s=q/(max(L)**2); best=max(best or (-1,0),(s,k))
        if best is None: break
        k=best[1]; T.append((I[k-1],I[k],I[(k+1)%len(I)])); I.pop(k)
    if len(I)==3: T.append(tuple(I))
    return T
def cut(z,BN,yc=None,say=''):
    P=z['P']*10.; N=z['N'].astype(float); U=z['U'].astype(float); F=z['F'].astype(int); C=z['C'].astype(float); nb=len(BN); n=len(P); n0=int(z['n0']); W=np.zeros((n,nb)); np.add.at(W,(np.arange(n)[:,None],z['B'].astype(int)),z['W']); bi=lambda x:BN.index('Bip01_'+x)
    pairs=[[bi(s+'_'+b) for s in 'LR'] for b in('Thigh','Calf','Foot','Toe0')]; yc=yc or z['yc']
    X=P[:,0].copy(); hull=(F<n0).all(1); X[(np.abs(X)<.012)&(np.arange(n)<n0)]=0.; low=(P[F][:,:,1].min(1)<yc+.6); sg=np.sign(X[F]); cross=hull&low&(sg.min(1)<0)&(sg.max(1)>0); mid=hull&low&~cross&((sg==0).sum(1)>=1)
    nP,nN,nU,nW=[],[],[],[]; new={}; out=[]; side={} # side of every used point, points of the middle are doubled
    def add(p,no,u,w,s): nP.append(p); nN.append(no); nU.append(u); nW.append(w); i=n+len(nP)-1; side[i]=s; return i
    def on(a,b,s): # the point of an edge on the middle plane, own copy for each side
        k=(min(a,b),max(a,b),s)
        if k not in new: a,b=k[0],k[1]; t=X[a]/(X[a]-X[b]); m=N[a]*(1-t)+N[b]*t; new[k]=add(np.r_[0,(P[a]*(1-t)+P[b]*t)[1:]],m/(np.linalg.norm(m)+1e-9),U[a]*(1-t)+U[b]*t,W[a]*(1-t)+W[b]*t,s)
        return new[k]
    def cp(a,s): # a point that lies on the plane already
        k=(a,a,s)
        if k not in new: new[k]=add(np.r_[0,P[a][1:]],N[a],U[a],W[a],s)
        return new[k]
    keep=F[~cross&~mid]
    for f in F[cross|mid]:
        for s in(1,-1):
            poly=[]
            for i in range(3):
                a,b=f[i],f[(i+1)%3]; xa,xb=X[a]*s,X[b]*s
                if xa>0: poly.append(a)
                elif xa==0: poly.append(cp(a,s))
                if xa*xb<0: poly.append(on(a,b,s))
            if len(poly)>=3 and any(X[f[i]]*s>0 for i in range(3)):
                for i in range(1,len(poly)-1): out.append((poly[0],poly[i],poly[i+1]))
    T=np.array(out,int).reshape(-1,3); A=lambda o,l:np.concatenate([o,np.array(l).reshape(-1,o.shape[1])]) if l else o; P2=A(P,nP); N2=A(N,nN); U2=A(U,nU); W2=A(W,nW)
    # the outline of the place where both legs touch
    key=lambda i:(round(P2[i][1]*400),round(P2[i][2]*400)); E={}; pos={}; isn=lambda i:i>=n
    for t in T:
        for i in range(3):
            a,b=t[i],t[(i+1)%3]
            if isn(a) and isn(b) and side[a]==1 and side[b]==1 and key(a)!=key(b): E.setdefault(key(a),set()).add(key(b)); E.setdefault(key(b),set()).add(key(a)); pos[key(a)]=a; pos[key(b)]=b
    ok={k for k in E if k[0]/400<yc}; seen=set(); loops=[]
    deg=lambda k:[q for q in E[k] if q in ok]
    for start in sorted(ok,key=lambda k:(len(deg(k))!=1,-k[0])):
        if start in seen: continue
        L=[start]; seen.add(start)
        while True:
            q=[x for x in deg(L[-1]) if x not in seen]
            if not q: break
            q=min(q,key=lambda k:(k[0]-L[-1][0])**2+(k[1]-L[-1][1])**2); L.append(q); seen.add(q)
        if len(L)>=3: loops.append(L)
    cap=[]; mU=None
    for L in loops:
        Q=[(k[1]/400,k[0]/400) for k in L]; tri=ears(Q)
        for s in(1,-1):
            ids=[]
            for k in L:
                i0=pos[k]; u=U2[i0] if mU is None else mU; mU=u; ids.append(add(np.r_[0,k[0]/400,k[1]/400],np.array([-s,0,0.]),mU,W2[i0],s))
            for a,b,c in tri: cap.append((ids[a],ids[b],ids[c]) if s>0 else (ids[a],ids[c],ids[b]))
    P2=A(P,nP); N2=A(N,nN); U2=A(U,nU); W2=A(W,nW); G=np.concatenate([keep,T,np.array(cap,int).reshape(-1,3)]) if cap else np.concatenate([keep,T])
    if cap: # the inner sides look at each other
        q=np.array(cap); nn=np.cross(P2[q[:,1]]-P2[q[:,0]],P2[q[:,2]]-P2[q[:,0]])[:,0]; w=N2[q[:,0]][:,0]; bad=nn*w<0; q[bad]=q[bad][:,::-1]; G=np.concatenate([keep,T,q])
    m=len(P2); s=np.sign(P2[:,0]); [s.__setitem__(i,v) for i,v in side.items()]; h=np.ones(m,bool); h[n0:n]=False; k=ss(yc-.05,yc-1.3,P2[:,1])*h
    for l,r in pairs:
        a=W2[:,r]*k*(s>0); b=W2[:,l]*k*(s<0); W2[:,l]+=a-b; W2[:,r]+=b-a
    o=np.argsort(-W2,1)[:,:3]; w=np.take_along_axis(W2,o,1); w/=w.sum(1,keepdims=True); use=np.unique(G); re=np.full(m,-1); re[use]=np.arange(len(use)); r=dict(z); C2=np.r_[C,np.zeros(m-n)]
    r.update(P=P2[use]/10,N=N2[use],U=U2[use],F=re[G],B=o[use],W=w[use],C=C2[use]); print(say,'points',n,'->',len(use),'triangles',len(F),'->',len(G),'places',[len(L) for L in loops]); return r

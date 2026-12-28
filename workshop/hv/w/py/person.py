# a whole person: body on the game skeleton, simulated clothes, distance grids for the sculptor
import sys,os,time,hashlib,math,subprocess
from cloth import *
from scipy.ndimage import map_coordinates, gaussian_filter
from body import vmask
TMP=W+'tmp/'; OUT=W+'out/'; CCD=W+'cc/'; LO=np.array([-7.5,-.4,-3.6]); HI=np.array([7.5,20.4,4.0]); H=.05
def fine(V,F,N,n):
    u=(np.arange(n)+.5)/n; a,b=np.meshgrid(u,u); a=a.ravel()[None,:,None]; b=b.ravel()[None,:,None]; q=lambda X:(X[F[:,0]][:,None]*(1-a)*(1-b)+X[F[:,1]][:,None]*a*(1-b)+X[F[:,2]][:,None]*a*b+X[F[:,3]][:,None]*(1-a)*b).reshape(-1,3); M=q(N); return q(V),M/(np.linalg.norm(M,axis=1,keepdims=True)+1e-12)
FLOOD=os.environ.get('FLOOD','')!=''
def outer(D,U0,near,r,h,w=.075):
    "a thin edge (big ears) can turn the sign in the air behind it: what the air reaches from the corner is outside"
    from scipy.ndimage import label,distance_transform_edt as edt
    U=U0
    for axis in range(3): m=D.shape[axis]; x=np.arange(m)/4; j=np.minimum(x.astype(int),U.shape[axis]-2); f=(x-j).astype(np.float32); sh=[1,1,1]; sh[axis]=m; f=f.reshape(sh); U=np.take(U,j,axis)*(1-f)+np.take(U,j+1,axis)*f
    U=np.maximum(U,.10); U[near]=np.abs(r); l,n=label(U>w); out=l==l[0,0,0]; e=edt(~out)*h; neg=np.where(U>w,~out,(D<0)&(e>=w)); R=np.where(neg,-U,U).astype(np.float32); print('sign: %d cells inside before, %d now, %d turned'%((D<0).sum(),neg.sum(),((D<0)!=neg).sum()),flush=True); return R
def field(V,F,N,solid=True,th=.03,band=.35,lo=LO,hi=HI,h=H,n=3):
    "distance to a closed body (below 0 inside) or to a sheet (th thick)"
    dim=[int(math.ceil((b-a)/h))+1 for a,b in zip(lo,hi)]; P0,N0=fine(V,F,N,2); T0=cKDTree(P0); ax=[np.arange(m)*h+a for m,a in zip(dim,lo)]; cs=4; X,Y,Z=np.meshgrid(*[np.append(a[::cs],a[::cs][-1]+cs*h) for a in ax],indexing='ij'); Q=np.stack([X,Y,Z],-1).reshape(-1,3); d,i=T0.query(Q,workers=-1)
    if solid: d=d*np.sign(((Q-P0[i])*N0[i]).sum(1))
    co=d.reshape(X.shape).astype(np.float32); D=co
    U0=np.abs(co)
    for axis in range(3): # blow up to the fine grid
        m=dim[axis]; x=np.arange(m)/cs; j=np.minimum(x.astype(int),D.shape[axis]-2); f=(x-j).astype(np.float32); sh=[1,1,1]; sh[axis]=m; f=f.reshape(sh); D=np.take(D,j,axis)*(1-f)+np.take(D,j+1,axis)*f
    near=np.abs(D)<band; I=np.argwhere(near); Q=I*h+lo; P,M=fine(V,F,N,n); T=cKDTree(P); d,i=T.query(Q,k=4,workers=-1,distance_upper_bound=band*2.5); i=np.minimum(i,len(P)-1); v=Q[:,None]-P[i]; pl=(v*M[i]).sum(-1); w=1/(np.minimum(d,9)+1e-3); q=(pl*w).sum(1)/w.sum(1); d0=np.minimum(d[:,0],band*3)
    r=np.where(d0<.09,q,np.sign(q)*d0) if solid else np.where(d0<.09,np.maximum(np.abs(q),np.sqrt(np.maximum(0,d0**2-.045**2))),d0)-th
    if not solid: D=D-th
    D[near]=r; return outer(D,U0,near,r,h) if solid and FLOOD else D
def savegrid(D,f,lo=LO,h=H):
    with open(f,'wb') as o: np.array(D.shape,np.int32).tofile(o); np.array([*lo,h],np.float32).tofile(o); D.transpose(2,1,0).astype(np.float32).tofile(o)
class Field:
    "distance and direction at any point; read from a grid"
    def __init__(s,D,lo=LO,h=H): s.D=np.clip(D,-1.2,2.5); s.o=np.asarray(lo,float); s.h=h; s.G=None
    @staticmethod
    def file(f): # from the sculptor (uni)
        with open(f,'rb') as o: nx,ny,nz,x0=np.fromfile(o,np.int32,4); g=np.fromfile(o,np.float32,4); d=np.fromfile(o,np.float32).reshape(nz,ny,nx).transpose(2,1,0)
        F=Field(gaussian_filter(np.clip(d,-1.2,2.5),.6),g[:3],float(g[3])); return F
    def d(s,P): return map_coordinates(s.D,((np.asarray(P)-s.o)/s.h).reshape(-1,3).T,order=1,mode='nearest').reshape(np.shape(P)[:-1])
    def g(s,P):
        P=np.asarray(P,float); e=s.h; g=np.stack([s.d(P+np.eye(3)[i]*e)-s.d(P-np.eye(3)[i]*e) for i in range(3)],-1); return g/(np.linalg.norm(g,axis=-1,keepdims=True)+1e-9)
class Person:
    def __init__(s,name,h,sex,**k):
        s.name=name; s.b=b=Full(h,sex,**k); s.A=Areas(b); r=np.full(len(b.V),-1); r[b.used]=np.arange(len(b.used)); s.V0=b.V[b.used]; s.F0=r[b.F]; im=vmask(b,'inside-mouth')[b.used]; s.V1,s.F1,s.W1=subdivide(s.V0,s.F0,np.concatenate([b.WT[b.used],im[:,None]],1),1); s.im=s.W1[:,-1]; s.W1=s.W1[:,:-1]; s.F1b=s.F1[s.im[s.F1].mean(1)<.5]; s.N1=vnormals(s.V1,s.F1); s.cl={}; s.key=hashlib.md5(s.V0.astype(np.float32).tobytes()).hexdigest()[:8]; s.t0=time.time()
    def say(s,*a): print('%5.1fs'%(time.time()-s.t0),*a,flush=True)
    def tag(s,*a): return hashlib.md5((s.key+repr(a)).encode()).hexdigest()[:10]
    def garment(s,name,val,off,pin,grow=.08,over=(),key='',growmap=None,rough=0.,**sim):
        """val(P)>0: where the cloth is; off: how far out it starts; pin(P): where it is held; over: clothes that lie below; key: change it when val or pin change"""
        import inspect
        src=lambda f:inspect.getsource(f) if callable(f) else repr(f); k=s.tag(name,src(val),src(pin),src(off),src(growmap),grow,over,key,rough,sorted(sim.items()),[s.cl[o]['key'] for o in over]); f=TMP+'g_%s_%s_%s.npz'%(s.name,name,k)
        if os.path.exists(f): z=np.load(f); c=dict(V=z['V'],F=z['F'],W=z['W'],R=z['R'],key=k); s.cl[name]=c; return c
        u,fa=region(s.V1,s.F1,None,val(s.V1)); o=off(s.V1[u]) if callable(off) else off; P=s.V1[u]+s.N1[u]*(o[:,None] if np.ndim(o) else o); P,_=snap(P,fa,val); 
        if over:
            for n in over: # start outside of what lies below
                c=s.cl[n]; T=cKDTree(c['V']); M=vnormals(c['V'],c['F']); d,i=T.query(P,k=3); w=1/(d+.02); w/=w.sum(1,keepdims=True); q=c['V'][i]; h=((P[:,None]-q)*M[i]).sum(-1); h=(h*w).sum(1); near=d[:,0]<.45; need=np.where(near,np.maximum(0,.07-h),0); nn=(M[i]*w[...,None]).sum(1); P=P+nn*need[:,None]
        W_=s.W1[u]; t=time.time(); Q=simulate(P,fa,[(s.V0,s.F0)]+[(s.cl[n]['V'],s.cl[n]['F']) for n in over],pin=pin(P) if pin else None,grow=grow,growmap=growmap(P) if growmap else None,**sim); s.say('garment',name,len(P),'points %.1fs'%(time.time()-t)); np.savez(f,V=Q,F=fa,W=W_,R=P); s.cl[name]=dict(V=Q,F=fa,W=W_,R=P,key=k); return s.cl[name]
    def grids(s,skip=()):
        "bare and dressed, for the sculptor; plus joints"
        b=s.b; kb=s.tag('bare3'); f=TMP+'bare_%s_%s.npy'%(s.name,kb)
        if os.path.exists(f): D=np.load(f)
        else: D=field(s.V1,s.F1b,s.N1,True); D=gaussian_filter(D,.5).astype(np.float32); np.save(f,D); s.say('bare grid')
        savegrid(D,TMP+s.name+'-b.grid'); s.bare=Field(D); C=D.copy()
        for n,c in s.cl.items():
            if n in skip: continue
            f=TMP+'gf_%s_%s_%s.npy'%(s.name,n,c['key'])
            if os.path.exists(f): d=np.load(f)
            else: d=field(c['V'],c['F'],vnormals(c['V'],c['F']),False).astype(np.float32); np.save(f,d); s.say('grid of',n)
            C=np.minimum(C,d)
        savegrid(gaussian_filter(C,.45),TMP+s.name+'-c.grid'); s.dress=Field(C); s.joints()
    def joints(s):
        b=s.b; h=b.h; b.joints(TMP+s.name+'.jts')
        with open(TMP+s.name+'.jts','a') as o:
            for f in range(1,6):
                for j in range(1,5): q=s.fing(f,j); o.write('%f %f %f\n'%tuple(q))
        A=b.J['L_Foot']; T=b.J['L_Toe0']; d=T-A; l=np.hypot(d[0],d[2]); c,sn=d[2]/l,d[0]/l; V=s.V0; q=V[(V[:,0]>.2)&(V[:,1]<.6)]-np.array([A[0],0,A[2]]); z=q[:,0]*sn+q[:,2]*c; open(TMP+s.name+'.ft','w').write('%f %f\n'%(z.min(),z.max())); s.ft=(z.min(),z.max())
    def fing(s,f,j,sd='l'): return s.b.h.center('joint-%s-finger-%d-%d'%(sd,f,j))
    def sculpt(s,prog,cell,out,uni=False,extra=()):
        a=[CCD+prog,str(cell),s.name,out]+(['uni'] if uni else [])+list(extra); t=time.time(); r=subprocess.run(a,cwd=CCD,capture_output=True,text=True); s.say('sculpt',out,'%.1fs'%(time.time()-t),r.stderr.strip().split('\n')[-1][:120]); assert r.returncode==0,r.stderr[-800:]

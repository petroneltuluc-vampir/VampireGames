# hair: guides that follow a flow and never go through the body, then many strands in locks around them
import numpy as np, math
from scipy.spatial import cKDTree
def nz(v): return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return t*t*(3-2*t)
def scatter(V,N,F,n,rng,dens=None):
    "n random points on faces, by area times dens(points)"
    a=V[F[:,0]]; b=V[F[:,1]]; c=V[F[:,2]]; d=V[F[:,3]]; ar=np.linalg.norm(np.cross(c-a,d-b),axis=1)/2; mid=(a+b+c+d)/4
    if dens is not None: ar=ar*np.clip(dens(mid),0,None)
    i=rng.choice(len(F),n,p=ar/ar.sum()); u=rng.rand(n,1); v=rng.rand(n,1); f=F[i]; q=lambda X:X[f[:,0]]*(1-u)*(1-v)+X[f[:,1]]*u*(1-v)+X[f[:,2]]*u*v+X[f[:,3]]*(1-u)*v
    P=q(V); M=nz(q(N))
    if dens is not None:
        k=rng.rand(n)<np.clip(dens(P)/np.maximum(dens(mid)[i],1e-6),0,1); P,M=P[k],M[k]
    return P,M
def grow(P,N,L,flow,body=None,steps=34,off=.02,layer=None,stiff=.55,lift=.35,step_pow=1.):
    """guides. flow(p,t,root)->direction; body.d/.g keep them outside; layer: height above the skin each guide keeps"""
    n=len(P); L=np.broadcast_to(np.asarray(L,float),(n,)).copy(); Q=np.zeros((n,steps,3)); Q[:,0]=P; d=nz(N*lift+flow(P,0.,P)*(1-lift)); layer=np.zeros(n) if layer is None else layer
    for i in range(1,steps):
        t=i/(steps-1); h=(L/(steps-1))[:,None]; f=flow(Q[:,i-1],t,P); d=nz(d*stiff+f*(1-stiff)); q=Q[:,i-1]+d*h
        if body is not None:
            for _ in range(2):
                D=body.d(q); need=(off(q) if callable(off) else off)+layer*np.minimum(1,t*5)-D; k=need>0; 
                if not k.any(): break
                g=body.g(q); q=q+g*(np.where(k,need,0)[:,None])
        Q[:,i]=q; d=nz(q-Q[:,i-1])
    return Q
def children(G,P,N,rng,clump=.7,spread=.05,curl=0.,curlf=3.,frizz=.01,lenvar=.15,k=3,body=None,off=.006,clump_pow=1.2,wave=0.,wavef=2.,near=None):
    "strands P in the locks of guides G: mix of the k nearest guides, pulled together to the tip"
    n=len(P); m=G.shape[1]; T=cKDTree(G[:,0]); d,i=T.query(P,k=k); d=d.reshape(n,-1); i=i.reshape(n,-1); w=1/(d+1e-3)**2; w/=w.sum(1,keepdims=True); t=np.linspace(0,1,m)[None,:,None]
    rel=G-G[:,:1]; base=(rel[i]*w[...,None,None]).sum(1); own=rel[i[:,0]]; S=P[:,None]+base*(1-clump*t**clump_pow*.0)+0*own
    tip=G[i[:,0]]; c=clump*np.power(t,clump_pow); S=S*(1-c)+(tip+ (P-G[i[:,0],0])[:,None]*.12)*c
    # a frame along the strand
    T1=nz(np.gradient(S,axis=1)); up=np.array([.3,.9,.3]); a=nz(np.cross(T1,up)); b=np.cross(T1,a); ph=rng.rand(n,1,1)*6.283; r=np.sqrt(rng.rand(n,1,1))*spread*(.35+.65*t)
    S=S+a*np.cos(ph)*r+b*np.sin(ph)*r
    if curl: 
        gp=(i[:,0]*1.7)[:,None,None]; L=t*curlf*6.283+gp; S=S+(a*np.cos(L)+b*np.sin(L))*curl*ss(0,.25,t)
    if wave:
        gp=(np.sin(i[:,0]*12.9)*43.)[:,None,None]; S=S+a*np.sin(t*wavef*6.283+np.mod(gp,1.2))*wave*ss(0.05,.35,t)
    f=rng.randn(n,5,3)*frizz; x=np.linspace(0,4,m); j=np.minimum(x.astype(int),3); u=(x-j)[None,:,None]; u=u*u*(3-2*u); fz=np.concatenate([np.zeros((n,1,3)),np.cumsum(f,1)[:,:4]],1); S=S+(fz[:,j]*(1-u)+fz[:,j+1]*u)
    if lenvar:
        l=1-lenvar*rng.rand(n,1)**1.5; x=np.linspace(0,1,m)[None]*l*(m-1); j=np.minimum(x.astype(int),m-2); u=(x-j)[...,None]; ii=np.arange(n)[:,None]; S=S[ii,j]*(1-u)+S[ii,j+1]*u
    if body is not None:
        q=S[:,1:]; D=body.d(q); need=(off(q) if callable(off) else off)-D; kk=need>0; g=body.g(q); S[:,1:]=q+g*np.where(kk,need,0)[...,None]
    return S,i[:,0]
def fur(P,N,L,dirv,rng,seg=8,lift=.35,grav=.3,clump=.12,cl_amt=.6,frizz=.12,spread=.25,lenvar=.4):
    "short coat: strands from points, combed along dirv, in small locks"
    n=len(P); L=np.broadcast_to(np.asarray(L,float),(n,)); D=np.broadcast_to(np.asarray(dirv,float),(n,3)); D=D-N*(D*N).sum(1,keepdims=True); cid=np.floor(P/np.maximum(np.broadcast_to(np.asarray(clump,float),(n,))[:,None],1e-3)); hsh=np.modf(np.abs(np.sin(cid@np.array([127.1,311.7,74.7]))*43758.5453))[0]; r=lambda k:np.modf(hsh*k)[0]-.5
    cd=np.stack([r(91.7),r(57.3),r(23.9)],1); cc=(cid+.5+np.stack([r(311.),r(177.),r(719.)],1)*.6)*np.broadcast_to(np.asarray(clump,float),(n,))[:,None]; d=nz(nz(D)+N*np.broadcast_to(np.asarray(lift,float),(n,))[:,None]+cd*.45+rng.randn(n,3)*spread); l=L*(1-lenvar*rng.rand(n))*(.85+.3*(hsh)); S=np.zeros((n,seg,3)); S[:,0]=P; h=(l/(seg-1))[:,None]; pull=cc-P; pull-=N*(pull*N).sum(1,keepdims=True)*.8; g=np.broadcast_to(np.asarray(grav,float),(n,))[:,None]; w=rng.randn(n,3)*frizz
    for i in range(1,seg):
        t=i/(seg-1); d=nz(d+np.array([0,-1.,0])*g*(1/(seg-1))*2+w*(1 if i%3 else -1)*.5); S[:,i]=S[:,i-1]+d*h+pull*(cl_amt*1.6*t/(seg-1))
    return S
def hair_mat(name,G,col=None,melanin=None,red=.3,tint=None,rough=.28,rrough=.35,rnd=.25,coat=0.,ior=1.55):
    g=G(name); nd=g.t.nodes.new('ShaderNodeBsdfHairPrincipled')
    try: nd.model='CHIANG'
    except Exception: pass
    if melanin is not None:
        nd.parametrization='MELANIN'; g.put(nd.inputs['Melanin'],melanin); g.put(nd.inputs['Melanin Redness'],red)
        if tint is not None: g.put(nd.inputs['Tint'],tint)
        g.put(nd.inputs['Random Color'],rnd)
    else: nd.parametrization='COLOR'; g.put(nd.inputs['Color'],col if col is not None else g.attr('Col'))
    g.put(nd.inputs['Roughness'],rough); g.put(nd.inputs['Radial Roughness'],rrough); g.put(nd.inputs['Coat'],coat); g.put(nd.inputs['IOR'],ior); g.put(nd.inputs['Random Roughness'],.2); return g.out(nd.outputs[0])
class Solid:
    "distance to a finished figure, from a file of the sculptor: the hair stays outside"
    def __init__(s,f):
        from scipy.ndimage import gaussian_filter
        with open(f,'rb') as o: n=np.fromfile(o,np.int32,3); q=np.fromfile(o,np.float32,4); D=np.fromfile(o,np.float32)
        s.D=np.clip(D.reshape(n[2],n[1],n[0]).transpose(2,1,0),-.6,1.5); s.D=gaussian_filter(s.D,.7); s.o=q[:3].astype(float); s.h=float(q[3]); s.G=np.stack(np.gradient(s.D,s.h),0)
    def d(s,P):
        from scipy.ndimage import map_coordinates
        return map_coordinates(s.D,((P-s.o)/s.h).reshape(-1,3).T,order=1,mode='nearest').reshape(P.shape[:-1])
    def g(s,P):
        from scipy.ndimage import map_coordinates
        c=((P-s.o)/s.h).reshape(-1,3).T; g=np.stack([map_coordinates(s.G[i],c,order=1,mode='nearest') for i in range(3)],-1); return nz(g).reshape(P.shape)
class Head:
    "the place and direction of a creature's head"
    def __init__(s,f): v=[float(x) for x in open(f).read().split()]; s.o=np.array(v[:3]); s.s,s.yaw,s.pit,s.rol=v[3:7]
    @staticmethod
    def rY(p,a): c,q=math.cos(a),math.sin(a); return np.stack([c*p[...,0]-q*p[...,2],p[...,1],q*p[...,0]+c*p[...,2]],-1)
    @staticmethod
    def rX(p,a): c,q=math.cos(a),math.sin(a); return np.stack([p[...,0],c*p[...,1]+q*p[...,2],-q*p[...,1]+c*p[...,2]],-1)
    @staticmethod
    def rZ(p,a): c,q=math.cos(a),math.sin(a); return np.stack([c*p[...,0]+q*p[...,1],-q*p[...,0]+c*p[...,1],p[...,2]],-1)
    def dirin(s,v): return s.rZ(s.rX(s.rY(np.asarray(v,float),s.yaw),s.pit),s.rol)
    def dirout(s,v): return s.rY(s.rX(s.rZ(np.asarray(v,float),-s.rol),-s.pit),-s.yaw)
    def inn(s,p): return s.dirin((np.asarray(p,float)-s.o)/s.s)
    def out(s,h): return s.dirout(np.asarray(h,float)*s.s)+s.o
def normals(V,F):
    n=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]); N=np.zeros_like(V)
    for i in range(4): np.add.at(N,F[:,i],n)
    return nz(N)
def hair2(name,G,rough=.32,rrough=.45,root=.30,coat=0.,rnd=.2,to=.75):
    "colour per strand, darker at the root"
    g=G(name); nd=g.t.nodes.new('ShaderNodeBsdfHairPrincipled')
    try: nd.model='CHIANG'
    except Exception: pass
    nd.parametrization='COLOR'; c=g.attr('Col'); t=g.attr('t','Fac'); g.put(nd.inputs['Color'],g.mix(g.ss(.0,to,t),g.mix(1.,c,(root,root,root),'MULTIPLY'),c)); g.put(nd.inputs['Roughness'],rough); g.put(nd.inputs['Radial Roughness'],rrough); g.put(nd.inputs['Coat'],coat); g.put(nd.inputs['IOR'],1.55); g.put(nd.inputs['Random Roughness'],.2); return g.out(nd.outputs[0])
def braid(path,r,n,turns,rng,k=140,strand=.35,start=(.55,4.)):
    "a real plait: three locks that go round each other in a figure of eight"
    p=np.asarray(path,float); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]); u=np.linspace(0,L[-1],k); c=np.stack([np.interp(u,L,p[:,i]) for i in range(3)],1); T=nz(np.gradient(c,axis=0)); up=np.array([0,0,1.]); a=nz(np.cross(T,up)); b=np.cross(a,T); t=np.linspace(0,1,k); R=r*(1-.45*t**2)*np.minimum(1,start[0]+t*start[1]); out=[]
    for j in range(3):
        ph=2*np.pi*turns*t+j*2*np.pi/3; o=a*(np.sin(ph)*R*.62)[:,None]+b*(np.sin(2*ph)*R*.30)[:,None]; m=n//3; q=rng.rand(m)*2*np.pi; rr=np.sqrt(rng.rand(m))*.62; tw=q[:,None]+ph[None]*.5; f=1+.10*np.sin(ph*3)[None]; S=c[None]+o[None]+a[None]*(np.cos(tw)*rr[:,None]*R*f)[...,None]+b[None]*(np.sin(tw)*rr[:,None]*R*f*.75)[...,None]+rng.randn(m,1,3)*.004; out.append(S)
    return np.concatenate(out),c,T,R

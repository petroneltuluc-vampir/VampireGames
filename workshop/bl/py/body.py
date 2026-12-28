# a human from the free base mesh: set to a fixed place and size, arms down, distance field for clothes and hair
import numpy as np, json, math
import mh
from scipy.spatial import cKDTree
from scipy.ndimage import map_coordinates, gaussian_filter
RIG=mh.D+'rigs/standard/weights.default.json'
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return t*t*(3-2*t)
class Body:
    def __init__(s,h,arm=40.,scale=None,shrug=0.):
        s.h=h; e=(h.center('helper-l-eye')+h.center('helper-r-eye'))/2; body=h.verts('body'); top=h.V[body][:,1].max(); 
        chin=h.V[np.unique(h.F[mh.faces_of('face_solid')])][:,1].min(); hh=top-chin; k=scale or 2.27/hh; s.k=k; h.V=(h.V-np.array([0,e[1],e[2]]))*k+np.array([0,8.2,1.30])
        W=json.load(open(RIG))['weights']
        for sd,sg in (('L',-1),('R',1)):
            w=np.zeros(len(h.V))
            for b,l in W.items():
                if b.endswith('.'+sd) and any(b.startswith(q) for q in('upperarm','lowerarm','wrist','finger','metacarpal')): 
                    a=np.array(l); w[a[:,0].astype(int)]+=a[:,1]
            c=h.center('joint-%s-shoulder'%sd.lower()); a=math.radians(arm)*sg*np.clip(w,0,1); q=h.V-c; h.V=np.stack([q[:,0]*np.cos(a)-q[:,1]*np.sin(a),q[:,0]*np.sin(a)+q[:,1]*np.cos(a),q[:,2]],1)+c
        s.shoulder=h.center('joint-l-shoulder'); s.V=h.V; k=h.G=='body'; s.fi=np.where(k)[0]; s.F=h.F[k]; s.UV=h.VT[h.FT[k]]
        s.eyes={}
        for sd in 'lr':
            v=h.V[h.verts(f'helper-{sd}-eye')]; ce=(v.min(0)+v.max(0))/2; R=(v[:,0].max()-v[:,0].min())/2; s.eyes[sd]=(np.array([ce[0],ce[1],v[:,2].max()-R*1.02]),R)
        s.normals()
    def normals(s):
        V,F=s.V,s.F; n=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]); N=np.zeros_like(V)
        for i in range(4): np.add.at(N,F[:,i],n)
        s.N=N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
    def faces(s,layer): return mh.faces_of(layer)
    def fine(s,F,n=6,V=None):
        "points and normals on faces, n x n per face"
        V=s.V if V is None else V; u=(np.arange(n)+.5)/n; a,b=np.meshgrid(u,u); a=a.ravel()[None,:,None]; b=b.ravel()[None,:,None]; q=lambda X:(X[F[:,0]][:,None]*(1-a)*(1-b)+X[F[:,1]][:,None]*a*(1-b)+X[F[:,2]][:,None]*a*b+X[F[:,3]][:,None]*(1-a)*b).reshape(-1,3); N=q(s.N); return q(V),N/np.linalg.norm(N,axis=1,keepdims=True)
    def grid(s,lo=(-3.4,3.6,-2.6),hi=(3.4,9.9,2.8),h=.045,smooth=.6,V=None):
        F=s.F; V=s.V if V is None else V; k=(V[F][:,:,1].max(1)>lo[1]-.6)&(np.abs(V[F][:,:,0]).min(1)<hi[0]+.6); P0,N0=s.fine(F[k],2,V); T0=cKDTree(P0); n=[int(math.ceil((b-a)/h))+1 for a,b in zip(lo,hi)]; ax=[np.arange(m)*h+a for m,a in zip(n,lo)]
        X,Y,Z=np.meshgrid(*[a[::3] for a in ax],indexing='ij'); Q=np.stack([X,Y,Z],-1).reshape(-1,3); d,i=T0.query(Q,workers=-1); sg=np.sign(((Q-P0[i])*N0[i]).sum(1)); co=(sg*d).reshape(X.shape); X,Y,Z=np.meshgrid(*[np.arange(m) for m in n],indexing='ij'); D=map_coordinates(co,np.stack([X,Y,Z]).reshape(3,-1)/3.,order=1,mode='nearest'); Q=np.stack([ax[0][X.ravel()],ax[1][Y.ravel()],ax[2][Z.ravel()]],-1)
        P,N=s.fine(F[k],5,V); T=cKDTree(P); k=np.abs(D)<.30; d,i=T.query(Q[k],k=4,workers=-1); v=Q[k][:,None]-P[i]; pl=(v*N[i]).sum(-1); w=1/(d+1e-3); q=(pl*w).sum(1)/w.sum(1); D[k]=np.where(d[:,0]<.08,q,np.sign(q)*d[:,0]); D=D.reshape(n); s.D=gaussian_filter(D,smooth).astype(np.float32); s.o=np.array(lo); s.gh=h; s.G3=np.stack(np.gradient(s.D,h),0); return s
    def save(s,f):
        with open(f,'wb') as o: np.array(s.D.shape,np.int32).tofile(o); np.array([*s.o,s.gh],np.float32).tofile(o); s.D.transpose(2,1,0).astype(np.float32).tofile(o)
    def d(s,P): return map_coordinates(s.D,((P-s.o)/s.gh).reshape(-1,3).T,order=1,mode='nearest').reshape(P.shape[:-1])
    def g(s,P): 
        c=((P-s.o)/s.gh).reshape(-1,3).T; g=np.stack([map_coordinates(s.G3[i],c,order=1,mode='nearest') for i in range(3)],-1); return (g/(np.linalg.norm(g,axis=1,keepdims=True)+1e-9)).reshape(P.shape)
    def drop(s,P,off=0.,n=4):
        "put points on the skin"
        P=np.array(P,float)
        for _ in range(n): P=P-s.g(P)*(s.d(P)-off)[...,None]
        return P
def make_pose(yaw=0.,pitch=0.,roll=0.,body=0.,pivot=(0,7.0,.15),y0=6.0,y1=7.5,axis=(0,0,0)):
    pv=np.array(pivot)
    def pose(P,w=None):
        P=np.asarray(P,float); sh=P.shape; Q=P.reshape(-1,3); w=ss(y0,y1,Q[:,1]) if w is None else np.full(len(Q),float(w)) if np.isscalar(w) else np.asarray(w).reshape(-1)
        q=Q-pv; a=roll*w; q=np.stack([q[:,0]*np.cos(a)-q[:,1]*np.sin(a),q[:,0]*np.sin(a)+q[:,1]*np.cos(a),q[:,2]],1); a=pitch*w; q=np.stack([q[:,0],q[:,1]*np.cos(a)-q[:,2]*np.sin(a),q[:,1]*np.sin(a)+q[:,2]*np.cos(a)],1); a=yaw*w; q=np.stack([q[:,0]*np.cos(a)+q[:,2]*np.sin(a),q[:,1],-q[:,0]*np.sin(a)+q[:,2]*np.cos(a)],1); q=q+pv
        c,k=math.cos(body),math.sin(body); q=np.stack([q[:,0]*c+q[:,2]*k,q[:,1],-q[:,0]*k+q[:,2]*c],1); return q.reshape(sh)
    return pose
def mask_at(name,UV):
    from PIL import Image
    im=np.asarray(Image.open(mh.D+f'textures/mpfb_{name}.jpg').convert('L'),float)/255; h,w=im.shape; return im[np.clip(((1-UV[...,1])*(h-1)).astype(int),0,h-1),np.clip((UV[...,0]*(w-1)).astype(int),0,w-1)]
def vmask(b,name):
    m=mask_at(name,b.UV); o=np.zeros(len(b.V)); c=np.zeros(len(b.V)); np.add.at(o,b.F.ravel(),m.ravel()); np.add.at(c,b.F.ravel(),1); return o/np.maximum(c,1)
def marks(b):
    L=vmask(b,'lips')>.5; v=b.V[L]; r={}; r['lips']=(v.min(0).round(3),v.max(0).round(3)); e=vmask(b,'ears')>.5; q=b.V[e&(b.V[:,0]>0)]; r['ear']=(q.min(0).round(3),q.max(0).round(3)); f=b.V[(np.abs(b.V[:,0])<.03)&(b.V[:,2]>.9)&(b.V[:,1]>6.6)]; 
    r['nose']=f[(f[:,1]>7.5)&(f[:,1]<8.1)][f[(f[:,1]>7.5)&(f[:,1]<8.1)][:,2].argmax()].round(3); r['prof']=[(round(y,2),round(float(f[np.abs(f[:,1]-y).argmin()][2]),2)) for y in np.arange(6.8,9.3,.15)]
    for y in (6.4,6.6,6.8,7.0): k=np.abs(b.V[:,1]-y)<.07; w=b.V[k&(np.abs(b.V[:,0])<1.)]; r['neck%.1f'%y]=(w.min(0).round(2),w.max(0).round(2))
    r['top']=b.V[:,1].max().round(3); 
    for x in (.0,.6,1.2,1.8,2.4): k=(np.abs(b.V[:,0]-x)<.12)&(b.V[:,1]>4.5)&(b.V[:,1]<7); r['shoulder x%.1f'%x]=None if not k.any() else (b.V[k][:,1].max().round(2),b.V[k][:,2].min().round(2),b.V[k][:,2].max().round(2))
    return r

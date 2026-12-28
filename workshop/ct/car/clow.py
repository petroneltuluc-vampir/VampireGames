# light copies of the car bodies (half, x >= 0):  clow.py names...
import sys,os,subprocess,time,numpy as np
from scipy.ndimage import distance_transform_edt as edt,label,gaussian_filter
from skimage.measure import marching_cubes
D=os.path.dirname(os.path.abspath(__file__))+'/'; QEM=D+'../../bl/lo/qem'
# grid step; triangles of the half: near, middle, far
CARS=dict(city=(.0125,1900,620,150),sedan=(.0125,2000,660,160),pickup=(.015,2300,760,190),hearse=(.014,2300,760,170),ambu=(.018,2000,700,150),bus=(.024,2100,700,150))
def grid(n,h,far=False):
    f='/tmp/cg_%s_%d'%(n,os.getpid()); subprocess.check_call([D+n,'grid',f,str(h)]+(['far'] if far else [])); o=open(f,'rb'); nx,ny,nz=np.fromfile(o,np.int32,3); g=np.fromfile(o,np.float32,4); d=np.fromfile(o,np.float32).reshape(nz,ny,nx); o.close(); os.remove(f); return d,g
def hull(d,g,close,sm=2):
    "one closed skin; gaps up to twice 'close' are filled; open at x = 0"
    h=float(g[3]); d=np.clip(d,-1,1)
    full=np.concatenate([d[:,:,:2:-1],d[:,:,2:]],2) # mirrored: the grid has 2 columns left of 0
    if close>0:
        m=int(close/h)+3; e=np.pad(full,m,constant_values=9.); out=edt(e>0)*h; ins=edt(out<close)*h; c=gaussian_filter((close-ins).astype(np.float32),.8); full=np.minimum(e,c+.55*h)[m:-m,m:-m,m:-m]
    l,n=label(full>0); full=np.where((full>0)&(l!=l[0,0,0]),-h*.5,full)
    l,n=label(full<=0); 
    if n>1: s=np.bincount(l.ravel()); s[0]=0; big=s>(.12/h)**3*.02; full=np.where((full<=0)&~big[l],h*.5,full)
    c=(full.shape[2]-1)//2; q=full[:,:,c:]; V,F,_,_=marching_cubes(q.astype(np.float32),0.); V=V[:,::-1]*h+np.array([0,g[1],g[2]]); F=F[:,::-1].astype(int); return V.astype(float),F
def lap(V,F,n,l=.5,mu=-.53):
    from scipy.sparse import coo_matrix
    a=np.concatenate([F[:,0],F[:,1],F[:,2]]); b=np.concatenate([F[:,1],F[:,2],F[:,0]]); M=coo_matrix((np.ones(len(a)*2),(np.concatenate([a,b]),np.concatenate([b,a]))),shape=(len(V),)*2).tocsr(); M.data[:]=1; d=np.asarray(M.sum(1)).ravel()[:,None]+1e-9; fix=V[:,0]<1e-6
    for _ in range(n):
        for k in(l,mu): q=(M@V/d-V)*k; q[fix,0]=0; V=V+q
    return V
def qem(V,F,n,W=None,el=2e-5):
    fn='/tmp/qc_%d'%os.getpid(); W=np.ones(len(V)) if W is None else W; f=open(fn+'.i','wb'); f.write(np.array([len(V),len(F)],np.int32).tobytes()); f.write(V.astype(np.float32).tobytes()); f.write(F.astype(np.int32).tobytes()); f.write(np.zeros(len(F),np.int32).tobytes()); f.write(np.asarray(W,np.float32).tobytes()); f.close(); subprocess.check_call([QEM,fn+'.i',fn+'.o',str(n),str(el)]); d=open(fn+'.o','rb').read(); nv,nf=np.frombuffer(d[:8],np.int32); V=np.frombuffer(d[8:8+nv*12],np.float32).reshape(-1,3).astype(float); F=np.frombuffer(d[8+nv*12:8+nv*12+nf*12],np.int32).reshape(-1,3).astype(int); os.remove(fn+'.i'); os.remove(fn+'.o'); return V,F
def comps(V,F,least):
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    i=np.concatenate([F[:,0],F[:,1]]); j=np.concatenate([F[:,1],F[:,2]]); n,l=connected_components(coo_matrix((np.ones(len(i)),(i,j)),shape=(len(V),)*2),directed=False); lf=l[F[:,0]]; lo=np.full((n,3),9e9); hi=-lo; np.minimum.at(lo,l,V); np.maximum.at(hi,l,V); e=np.linalg.norm(hi-lo,axis=1); F=F[e[lf]>least]; u=np.unique(F); r=np.zeros(len(V),int); r[u]=np.arange(len(u)); return V[u],r[F]
def fn(V,F): n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); a=np.linalg.norm(n,axis=1); return n/(a[:,None]+1e-12),a/2
def bottom(V,F,y): # nobody ever sees the underside; a flat dark cover replaces it
    n,a=fn(V,F); c=V[F].mean(1); return (n[:,1]<-.55)&(c[:,1]<y)
if __name__=='__main__':
    for n in sys.argv[1:]:
        t=time.time(); h,*N=CARS[n]; d,g=grid(n,h); out={}; dF,_=grid(n,h,True)
        low=dict(city=.30,sedan=.32,pickup=.62,hearse=.36,ambu=.66,bus=.44)[n]
        for k,(num,close) in enumerate(zip(N,(.020,.045,.07))):
            V,F=hull(dF if k==2 else d,g,close); V,F=comps(V,F,(.06,.14,.30)[k]); V=lap(V,F,(2,3,4)[k]); w=np.where(V[:,1]<low-.05,.12,1.); v,f=qem(V,F,num,w,(4e-6,8e-6,3e-5)[k]); v[np.abs(v[:,0])<.012,0]=0
            b=bottom(v,f,low); f0=len(f); f=f[~b]; u=np.unique(f); r=np.zeros(len(v),int); r[u]=np.arange(len(u)); v,f=v[u],r[f]; out[f'V{k}']=v; out[f'F{k}']=f; print(n,'copy',k,len(F),'->',f0,'->',len(f),'triangles',len(v),'points %.1fs'%(time.time()-t),flush=True)
        np.savez(D+'low/'+n+'.npz',**out)

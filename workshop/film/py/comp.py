# comp.py in_dir out_dir first last step [workers index]: calm the noise with the neighbours, glow, light shafts, dust, grain, vignette
import sys,os,math,types; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; sys.path.insert(0,S+'film/py'); sys.modules.setdefault('bpy',types.ModuleType('bpy'))
os.environ.setdefault('MIDMODE','flow'); import numpy as np,cv2; import motion as mo, mid; from functools import lru_cache
cv2.setNumThreads(2); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); lum=lambda a:a@np.array([.30,.55,.15],np.float32)
IN=sys.argv[1]; OUT=sys.argv[2]; A,B_,ST=[int(x) for x in sys.argv[3:6]]; W,I=(int(sys.argv[6]),int(sys.argv[7])) if len(sys.argv)>7 else (1,0); CALM=int(os.environ.get('CALM','2')); os.makedirs(OUT,exist_ok=True)
@lru_cache(maxsize=12)
def load(f):
    p=IN+'/%04d'%f
    if not os.path.exists(p+'.png'): return None
    im=cv2.imread(p+'.png',cv2.IMREAD_UNCHANGED).astype(np.float32)[...,2::-1]; im/=65535. if im.max()>300 else 255.; z=np.load(p+'.npz') if os.path.exists(p+'.npz') else None
    if z is None: return im,None,None,None,None
    D=np.minimum(z['Depth'],2000.).astype(np.float32); D=D if D.ndim==2 else D[...,0]; m=z['matte'].astype(np.float32); m=m if m.ndim==2 else m[...,0]; return im,D,np.clip(m,0,1),z['cam'],float(z['fov'])
def grid(n): x=(np.arange(n)+.5)/n*2-1; X,Y=np.meshgrid(x,-x); return X.astype(np.float32),Y.astype(np.float32)
@lru_cache(maxsize=5)
def calm(f):
    c=load(f); im,D,m,M,fv=c
    if D is None or not CALM: return im
    n=im.shape[0]; X,Y=grid(n); k=math.tan(fv/2); Dz=D # depth along the view
    P=np.stack([X*k*Dz,Y*k*Dz,-Dz,np.ones_like(Dz)],-1)@M.T.astype(np.float32); acc=im.copy(); wt=np.ones_like(D); bg=1-ss(.02,.30,cv2.GaussianBlur(m,(0,0),1.2)); ref=cv2.GaussianBlur(im,(0,0),1.6)
    near=[[d for d in(range(1,5) if s>0 else range(-1,-5,-1)) if os.path.exists(IN+'/%04d.npz'%(f+d))][:CALM] for s in(1,-1)] # the nearest pictures on both sides that exist
    for d in near[0]+near[1]:
        q=load(f+d)
        if q is None or q[1] is None: continue
        i2,D2,m2,M2,f2=q; V=P@np.linalg.inv(M2).T.astype(np.float32); k2=math.tan(f2/2); z=-V[...,2]; u=(V[...,0]/(z*k2)*.5+.5)*n-.5; v=(.5-V[...,1]/(z*k2)*.5)*n-.5; u=u.astype(np.float32); v=v.astype(np.float32)
        wi=cv2.remap(i2,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(-9,-9,-9)); wd=cv2.remap(D2,u,v,cv2.INTER_LINEAR,borderValue=0); wm=cv2.remap(m2,u,v,cv2.INTER_LINEAR,borderValue=1); ok=(z>1)&(wi[...,0]>=0); e=np.abs(wd-z)/np.maximum(z,1); dc=np.abs(cv2.GaussianBlur(wi,(0,0),1.6)-ref).max(-1); w=ok*bg*(1-ss(.02,.30,wm))*np.exp(-(e/.02)**2)*np.exp(-(dc/(.030+.10*lum(ref)))**2); w*={1:.95,2:.85,3:.7,4:.6}[abs(d)]; acc+=wi*w[...,None]; wt+=w
    return acc/wt[...,None]
rng0=np.random.RandomState(77); DU=np.stack([rng0.uniform(-46,46,520),rng0.uniform(1,34,520),rng0.uniform(-190,62,520)],-1); DS=rng0.uniform(.5,1.,520); DP=rng0.uniform(0,6.28,(520,3))
def dust(f,D,M,fv,n):
    t=f/mo.FPS; g=1-ss(mo.DARK,mo.DARK+.9,t); q=DU+np.stack([.9*np.sin(t*.45+DP[:,0]),.8*np.sin(t*.33+DP[:,1])+.18*t,.9*np.sin(t*.38+DP[:,2])],-1); B3=np.stack([q[:,0],-q[:,2],q[:,1],np.ones(len(q))],-1); V=B3@np.linalg.inv(M).T; z=-V[:,2]; k=math.tan(fv/2); o=np.zeros((n,n),np.float32)
    for i in np.where((z>6)&(z<120))[0]:
        x=(V[i,0]/(z[i]*k)*.5+.5)*n; y=(.5-V[i,1]/(z[i]*k)*.5)*n
        if not(3<x<n-3 and 3<y<n-3) or D[int(y),int(x)]<z[i]: continue
        r=n/900*(1.1+38./z[i]*abs(z[i]-26)/26*.5+18./z[i]); a=.20*DS[i]*min(1,(1.6*n/900/r)**1.1)*(.6+.4*math.sin(t*1.7+DP[i,0]*3)); R=int(r*2.6)+2; x0,y0=int(x),int(y); yy,xx=np.mgrid[y0-R:y0+R+1,x0-R:x0+R+1]; s=np.exp(-((xx+.5-x)**2+(yy+.5-y)**2)/(r*r*.9)); ya,xa=max(0,y0-R),max(0,x0-R); yb,xb=min(n,y0+R+1),min(n,x0+R+1); o[ya:yb,xa:xb]+=(a*s)[ya-(y0-R):yb-(y0-R),xa-(x0-R):xb-(x0-R)]
    return o*(g*.92+.08)
def proj(p,M,fv,n): V=np.array([p[0],-p[2],p[1],1.])@np.linalg.inv(M).T; k=math.tan(fv/2); return (V[0]/(-V[2]*k)*.5+.5)*n,(.5-V[1]/(-V[2]*k)*.5)*n,-V[2]
SH=float(os.environ.get('SH','.15'))
def got(f): # a calculated picture, or the one between its two neighbours
    if load(f) is not None: return (calm(f),)+tuple(load(f)[1:])
    im,D,m,M,fv=mid.between((calm(f-1),)+tuple(load(f-1)[1:]),(calm(f+1),)+tuple(load(f+1)[1:]))
    if SH: im=np.clip(im+SH*(im-cv2.GaussianBlur(im,(0,0),.9)),0,None)
    return im.astype(np.float32),D,m,M,fv
def finish(f):
    im,D,m,M,fv=got(f); n=im.shape[0]; s=n/900.; t=f/mo.FPS; Y=im.max(-1); br=im*ss(.80,.99,Y)[...,None]; G=lambda a,q:cv2.GaussianBlur(a,(0,0),q*s); sm=cv2.resize(br,(n//4,n//4),interpolation=cv2.INTER_AREA); up=lambda a:cv2.resize(a,(n,n),interpolation=cv2.INTER_CUBIC)
    gl=G(br,3.)*.35+up(G(sm,2.4))*.45+up(G(sm,7.))*.55+up(G(sm,20.))*.60; gl=np.clip(gl,0,None)*np.array([1.,.80,.58],np.float32); out=1-(1-np.clip(im,0,1))*(1-np.clip(gl*.62,0,.9))
    if M is not None: # light from the big window falls through the smoke
        x,y,z=proj((0,58,-197),M,fv,n)
        if z>20 and -n*.4<x<n*1.4:
            wn=cv2.resize(br*(ss(150,190,D)*(1-m))[...,None] if D is not None else br,(n//4,n//4),interpolation=cv2.INTER_AREA); acc=np.zeros_like(wn); wsum=0
            for i in range(26): k=1+i*.055; H=np.array([[k,0,x/4*(1-k)],[0,k,y/4*(1-k)]],np.float32); w=.90**i; acc+=cv2.warpAffine(wn,H,(n//4,n//4))*w; wsum+=w
            sh=up(G(acc/wsum,3.))*np.array([1.,.55,.62],np.float32); out=1-(1-out)*(1-np.clip(sh*.85,0,.6)*(1-.65*m)[...,None])
        du=dust(f,D,M,fv,n); out=1-(1-out)*(1-du[...,None]*np.array([1.,.84,.66],np.float32))
    X,Yg=grid(n); v=1-.42*ss(.55,1.5,np.sqrt((X*1.0)**2+(Yg*1.0)**2)); out=out*v[...,None]; l=lum(out)[...,None]; out=l+(out-l)*1.04; out=np.clip(out,0,1); out=out*(1-.10)+.10*ss(0,1,out) # a little more depth
    r=np.random.RandomState(f+5); gr=G(r.randn(n,n).astype(np.float32),.75)*1.9; out=out+(gr*.0125*(.35+1.3*np.sqrt(np.clip(lum(out),0,1))*(1-lum(out))))[...,None]; fade=float(ss(0,.75,t)*(1-ss(mo.END-.75,mo.END-.08,t))); return np.clip(out,0,1)*fade
if __name__=='__main__':
    L=list(range(A,B_,ST)); L=L[len(L)*I//W:len(L)*(I+1)//W] # every worker takes one stretch, so the neighbours are read only once
    for f in L:
        if load(f) is None and (load(f-1) is None or load(f+1) is None): print('missing',f,flush=True); continue
        o=finish(f); r=np.random.RandomState(f); cv2.imwrite(OUT+'/%04d.png'%f,np.clip(o[...,::-1]*255+r.uniform(0,1,o.shape[:2])[...,None],0,255).astype(np.uint8))

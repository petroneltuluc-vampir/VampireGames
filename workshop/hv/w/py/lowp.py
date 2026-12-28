# the light copy of a figure for the game:  lowp.py who [size]  -> out/<who>-c.png, -m.png, .low.npz
import sys,importlib; sys.path.insert(0,'.')
from fig import *
import fig,human,groom,lib,kit,meshoptimizer,xatlas
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as edt,label
from skimage.measure import marching_cubes
who=sys.argv[1]; RES=int(sys.argv[2]) if len(sys.argv)>2 else 1024; T0=time.time(); say=lambda *a:print('%5.1fs'%(time.time()-T0),*a,flush=True)
mod=importlib.import_module('figs_'+who); L=dict(tris=4200,far=1400,sheets={},Q=.30,close=.17,cell=.028,ucell=.042,face=1.9,hand=1.15,cage=.10,reach=.60,shade=1.,gain=1.,hairthr=.16); L.update(getattr(mod,'LOW',{}))
# ---- hair as thin tubes with a painted shine, because the painter does not see curves
MEL=[(0,(.80,.74,.62)),(.25,(.56,.38,.20)),(.45,(.27,.145,.07)),(.65,(.105,.052,.028)),(.85,(.030,.019,.015)),(1.,(.011,.009,.009))]
HAIRS=[]
def hcol(col=None,melanin=None,red=.3,**k):
    if melanin is None: return np.array(col if col is not None and not hasattr(col,'is_output') else (.5,.5,.5))[:3]
    x=[m for m,_ in MEL]; c=np.array([np.interp(melanin,x,[v[i] for _,v in MEL]) for i in range(3)]); return c*np.array([1+.35*red,1.,1-.35*red])
def hair_mat_(name,G_,**k): g=G(name); m=g.out(g.pbr(base=g.attr('Col'),rough=.45,coat=.3)); m['hc']=[float(x) for x in hcol(**k)]; m['own']=1 if (k.get('col') is not None and hasattr(k.get('col'),'is_output')) or (k.get('col') is None and k.get('melanin') is None) else 0; return m
def hair2_(name,G_,**k): g=G(name); m=g.out(g.pbr(base=g.attr('Col'),rough=.45,coat=.3)); m['own']=1; m['hc']=[.5,.5,.5]; return m
def tubes(name,P,r0,r1,mat,col=None,taper=.6,rand=None):
    P=np.asarray(P,float); n,k=P.shape[:2]
    if not n: return None
    j=np.unique(np.round(np.linspace(0,k-1,min(k,12))).astype(int)); P=P[:,j]; k=len(j); t=j/j[-1]; w=np.where(t<taper,1.,1-(t-taper)/(1-taper))[None]; r=(r1+(np.broadcast_to(np.asarray(r0,float).reshape(-1,1),(n,1))-r1)*w); T=nz(np.gradient(P,axis=1)); a=nz(np.cross(T,np.array([.31,.52,.79]))); b=np.cross(T,a); ph=np.arange(3)*2*np.pi/3; V=P[:,:,None]+(a[:,:,None]*np.cos(ph)[None,None,:,None]+b[:,:,None]*np.sin(ph)[None,None,:,None])*r[:,:,None,None]
    i=np.arange(n*k*3).reshape(n,k,3); F=np.stack([i[:,:-1],np.roll(i,-1,2)[:,:-1],np.roll(i,-1,2)[:,1:],i[:,1:]],-1).reshape(-1,4); rg=np.random.RandomState(len(P)); base=np.asarray(col,float)[:,None] if col is not None else np.array(mat.get('hc',(.5,.5,.5)))[None,None]
    Lt=nz(np.array([.0,1.,.42])); tl=(T*Lt).sum(-1); sn=np.sqrt(np.clip(1-tl**2,0,1)); br=(.72+.56*rg.rand(n,1)); up=ss(-.6,.6,(P-P.mean((0,1)))[...,1]); shine=sn**14*(.35+.65*rg.rand(n,1))*ss(.0,.12,t)[None]; lum=base@np.array([.3,.5,.2]); C=base*(br*(.45+.65*sn)*(.55+.45*ss(0,.18,t)[None]))[...,None]+(shine*L.get('shine',.10)*(.35+lum**.5))[...,None]*np.array([1.,.96,.94]); C=np.repeat(C[:,:,None],3,2)
    if name not in('lash','brow') and not name.startswith('nohull'): HAIRS.append((name,P))
    if F_.rec is not None: q=P[:,::3].reshape(-1,3); W_=F_.b.weights(q); F_.rec.append((q,W_)) if name in('lash','brow') or not hasattr(mod,'hairw') else F_.rec.append((q,mod.hairw(F_,name,q,W_)))
    return mesh('hr_'+name,V.reshape(-1,3),F,mat,attrs={'Col':np.clip(C.reshape(-1,3),0,1)})
for m in (lib,human,groom,fig,kit,mod,*getattr(mod,'PATCH',())): 
    m.strands=tubes
    if hasattr(m,'hair_mat'): m.hair_mat=hair_mat_
    if hasattr(m,'hair2'): m.hair2=hair2_
fig.BAKE=True; reset(64,64,1); f=F_=mod.build(); f.rec=[]
if hasattr(mod,'rigid'): mod.rigid(f)
f.sculpt(getattr(mod,'PROG',who),L['cell'],who+'_h'); f.sculpt(getattr(mod,'PROG',who),L['ucell'],who+'_v',uni=True); mod.mats_(f)
if hasattr(mod,'sheets'): mod.sheets(f)
f.pose({}); f.cloth(1); f.parts(who+'_h'); mod.head(f,L['Q']); 
if hasattr(mod,'extra'): mod.extra(f)
if L.get('plug',True): # something dark red behind the lips
    b=f.hv; ly=b.V[vmask(b,'lips')>.5]; c=(ly.min(0)+ly.max(0))/2; u_,v_=np.meshgrid(np.linspace(0,np.pi,9),np.linspace(0,2*np.pi,17)[:-1],indexing='ij'); q=np.stack([np.sin(u_)*np.cos(v_)*(ly[:,0].max()*.80),np.cos(u_)*.10,np.sin(u_)*np.sin(v_)*.10],-1).reshape(-1,3); front=ly[np.abs(ly[:,0])<.08][:,2].max(); q[:,2]+=-1.35*q[:,0]**2; q=q+np.array([0,c[1],front-.20]); FV_=b.V[(b.V[:,2]>.6)&(b.V[:,1]>6.6)&(b.V[:,1]<8.4)]; T2_=cKDTree(FV_[:,:2]); zm_=np.array([FV_[k_,2].max() if len(k_) else 9. for k_ in T2_.query_ball_point(q[:,:2],.065)]); q[:,2]=np.minimum(q[:,2],zm_-.075); i=np.arange(9*16).reshape(9,16); Fp=np.stack([i[:-1],np.roll(i,-1,1)[:-1],np.roll(i,-1,1)[1:],i[1:]],-1).reshape(-1,4); g=G('plug'); f.put('plug',b.T(q),Fp,g.out(g.pbr(base=L.get('plugcol',(.060,.010,.012)),rough=.5)),f.hw(q,1.))
HI=[o for o in bpy.data.objects if o.type=='MESH']; say('big model: %d objects %d faces'%(len(HI),sum(len(o.data.polygons) for o in HI)))
# ---- one closed skin round everything
with open(OUT+who+'_v.grid','rb') as o: nx,ny,nz_,x0=np.fromfile(o,np.int32,4); g=np.fromfile(o,np.float32,4); d=np.fromfile(o,np.float32).reshape(nz_,ny,nx)
h=float(g[3]); o3=g[:3].astype(float); d=np.minimum(d,3.)
# loose clothes are thin sheets: fill the hollow behind them, or they vanish from the hull
import person
for n_,c_ in f.cl.items():
    if f.M.get(n_) is None or n_ in L.get('thin',()): continue
    N_=vnormals(c_['V'],c_['F']); P_,M_=person.fine(c_['V'],c_['F'],N_,2); T_=cKDTree(P_); fl_=person.Field(np.load(TMP+'gf_%s_%s_%s.npy'%(f.name,n_,c_['key']))); bz,by,bx=[np.arange(0,m,4) for m in d.shape]; Zc,Yc,Xc=np.meshgrid(bz+1.5,by+1.5,bx+1.5,indexing='ij'); co_=fl_.d(np.stack([Xc,Yc,Zc],-1).reshape(-1,3)*h+o3).reshape(Zc.shape)<.55; m_=np.repeat(np.repeat(np.repeat(co_,4,0),4,1),4,2)[:d.shape[0],:d.shape[1],:d.shape[2]]&(d>-.1); I_=np.argwhere(m_); Q_=I_[:,::-1]*h+o3; dd_,ii_=T_.query(Q_,workers=-1,distance_upper_bound=.46); ok_=np.isfinite(dd_); I_,Q_,dd_,ii_=I_[ok_],Q_[ok_],dd_[ok_],ii_[ok_]; s_=((Q_-P_[ii_])*M_[ii_]).sum(1); g_=(s_<0)&(-s_>.72*dd_)&(f.bare.d(Q_)<f.bare.d(P_[ii_])+.012); I_=I_[g_]; d[I_[:,0],I_[:,1],I_[:,2]]=np.minimum(d[I_[:,0],I_[:,1],I_[:,2]],s_[g_].astype(np.float32))
say('hollows filled')
if L.get('mouthfill',True): # in the hull the lips close; the mouth is painted on
    b=f.hv; ly=b.V[vmask(b,'lips')>.5]; xw=np.abs(ly[:,0]).max(); xs=np.linspace(-xw,xw,25); bn=[ly[np.abs(ly[:,0]-x)<xw*.10] for x in xs]; zf=np.array([q[:,2].max() for q in bn]); yc=np.array([(q[:,1].min()+q[:,1].max())/2 for q in bn]); k_=np.array([.25,.5,.25]); zf,yc=[np.convolve(np.pad(v_,1,mode='edge'),k_,'valid') for v_ in(zf,yc)]; r_=L.get('mouthr',.085); X2=np.linspace(-xw*1.02,xw*1.02,160); Pm=b.T(np.stack([X2,np.interp(X2,xs,yc),np.interp(X2,xs,zf)-r_-.022],1)); lo_m=np.floor((Pm.min(0)-.3-o3)/h).astype(int); hi_m=np.ceil((Pm.max(0)+.3-o3)/h).astype(int); zz,yy,xx=np.meshgrid(np.arange(lo_m[2],hi_m[2]),np.arange(lo_m[1],hi_m[1]),np.arange(lo_m[0],hi_m[0]),indexing='ij'); dm,_=cKDTree(Pm).query(np.stack([xx,yy,zz],-1).reshape(-1,3)*h+o3,workers=-1); s_m=np.s_[lo_m[2]:hi_m[2],lo_m[1]:hi_m[1],lo_m[0]:hi_m[0]]; d[s_m]=np.minimum(d[s_m],(dm.reshape(zz.shape)-r_*b.sc).astype(np.float32))
# hair as a volume
vol=np.zeros(d.shape,np.float32); rho=np.zeros(d.shape,np.float32)
for n,P in HAIRS:
    q=P; m=int(np.ceil(np.linalg.norm(np.diff(P,axis=1),axis=-1).max()/h))+1; tt=np.linspace(0,1,m,endpoint=False); q=np.concatenate([P[:,:-1]+(P[:,1:]-P[:,:-1])*u for u in tt]).reshape(-1,3); i=np.round((q-o3)/h).astype(int); ok=((i>=0)&(i<np.array([nx,ny,nz_]))).all(1); i=i[ok]; r=np.bincount((i[:,2]*ny+i[:,1])*nx+i[:,0],minlength=rho.size).reshape(rho.shape).astype(np.float32); r=gaussian_filter(r,1.15); s_=np.percentile(r[r>r.max()*.02],85) if r.max()>0 else 1; thr=L['hairthr']*(1.7 if n.startswith(('beard','silver2','fur')) else 1.); rho=np.maximum(rho,r/s_/thr)
if rho.max()>0: b=rho>1.; l,n=label(b); c=np.bincount(l.ravel()); big=c>60; big[0]=False; b=big[l]; sd=(edt(~b)-edt(b)+np.where(b,.5,-.5))*h; sd=gaussian_filter(sd.astype(np.float32),1.0)+.012; d=np.where(sd<.4,np.minimum(d,np.maximum(sd,-3)),d)
from scipy.ndimage import zoom
cl=L['close']; X=o3[0]+np.arange(nx)*h; Y=o3[1]+np.arange(ny)*h
if cl>0: # fill gaps and tunnels (coarse), but not between the fingers and not in the face
    e=np.pad(d[::2,::2,::2],5,constant_values=9.); h2=h*2; out=edt(e>0)*h2; ins=edt(out<cl)*h2; c=gaussian_filter((cl-ins).astype(np.float32),.7)[5:-5,5:-5,5:-5]
    for ax_,m in enumerate(d.shape): x=np.arange(m)/2; j=np.minimum(x.astype(int),c.shape[ax_]-2); fr_=(x-j).astype(np.float32); sh=[1,1,1]; sh[ax_]=m; c=np.take(c,j,ax_)*(1-fr_.reshape(sh))+np.take(c,j+1,ax_)*fr_.reshape(sh)
    hd0=f.hv.T([[0,6.75,0]])[0,1]; k=ss(5.2,5.6,np.abs(X))[None,None]; k=np.maximum(k,(ss(hd0-.2,hd0+.2,Y)[:,None]*ss(1.35,1.15,np.abs(X))[None])[None]); d=np.minimum(d,c+.35*h+k*2.)
    j0=int((hd0-.5-o3[1])/h); e=np.pad(np.minimum(d[:,j0:],1.),3,constant_values=1.); r=L.get('hclose',.085); out=edt(e>0)*h; ins=edt(out<r)*h; c=gaussian_filter((r-ins).astype(np.float32),.6)[3:-3,3:-3,3:-3]; d[:,j0:]=np.minimum(d[:,j0:],c+.45*h+2.*ss(.5,.1,Y[j0:]-Y[j0])[None,:,None])
d=gaussian_filter(np.clip(d,-.25,.25),.85); l,n=label(d>0); d=np.where((d>0)&(l!=l[0,0,0]),-h*.5,d); l,n2=label(d<0); c=np.bincount(l.ravel()); c[0]=0; d=np.where((d<0)&(c[l]<400),h*.5,d); say('gaps filled',n,n2)
V,F,_,_=marching_cubes(np.clip(d,-1,1),0.); V=V[:,::-1]*h+o3; F=F[:,::-1].astype(int)
def comps(V,F,least):
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    i=np.concatenate([F[:,0],F[:,1]]); j=np.concatenate([F[:,1],F[:,2]]); n,l=connected_components(coo_matrix((np.ones(len(i)),(i,j)),shape=(len(V),)*2),directed=False); lf=l[F[:,0]]; lo=np.full((n,3),9e9); hi=-lo; np.minimum.at(lo,l,V); np.maximum.at(hi,l,V); e=np.linalg.norm(hi-lo,axis=1); F=F[e[lf]>least]; u=np.unique(F); r=np.zeros(len(V),int); r[u]=np.arange(len(u)); return V[u],r[F]
def lap(V,F,n,l=.5,mu=-.53,k=None):
    from scipy.sparse import coo_matrix
    a=np.concatenate([F[:,0],F[:,1],F[:,2]]); b=np.concatenate([F[:,1],F[:,2],F[:,0]]); M=coo_matrix((np.ones(len(a)*2),(np.concatenate([a,b]),np.concatenate([b,a]))),shape=(len(V),)*2).tocsr(); M.data[:]=1; d=np.asarray(M.sum(1)).ravel()[:,None]+1e-9
    for _ in range(n):
        for q in(l,mu): V=V+(M@V/d-V)*q*(1 if k is None else k[:,None])
    return V
V,F=comps(V,F,L.get('least',.5)); V=lap(V,F,3); say('hull',len(F)); hd=f.hv.I(V); fc=ss(.45,.75,hd[:,2])*ss(6.75,7.0,hd[:,1])*ss(9.1,8.9,hd[:,1])*ss(1.0,.85,np.abs(hd[:,0])); hr=ss(8.0,8.4,hd[:,1])*ss(1.5,1.3,np.abs(hd[:,0])); W=1+7*fc+2.2*hr+1.5*ss(5.7,6.,np.abs(V[:,0]))
if hasattr(mod,'lowweight'): W=W*mod.lowweight(f,V)
hid=np.zeros(len(V))
for n,c in f.sheets.items(): # what lies under hanging cloth needs little
    if n in L.get('nohide',()): continue
    T=cKDTree(c['V']); dd,i=T.query(V,distance_upper_bound=.5,workers=-1); hid=np.maximum(hid,(dd<.5)*1.)
W=W*(1-.75*hid*(1-fc)); v,t=qem(V,F,L['tris'],W); v=v.astype(float); say('light hull',len(t),'triangles',len(v),'points')
KT=cKDTree(V); VNF=vnormals(np.asarray(V,float),F); BA=np.array([[1/3,1/3,1/3],[.5,.5,0],[0,.5,.5],[.5,0,.5],[.66,.17,.17],[.17,.66,.17],[.17,.17,.66]]); v00=v.copy() # no triangle may cut deep into the figure
for _ in range(9):
    X_=np.einsum('bk,tkc->tbc',BA,v[t]).reshape(-1,3); _,ii=KT.query(X_,workers=-1); sd=((X_-V[ii])*VNF[ii]).sum(1).reshape(len(t),-1); de=np.clip(-sd.min(1)-.022,0,.16); mv=np.zeros(len(v)); [np.maximum.at(mv,t[:,j],de) for j in range(3)]; v=v+vnormals(v,t)*(mv*.55)[:,None]
say('pushed out',round(float(np.linalg.norm(v-v00,axis=1).max()),3),'mean',round(float(np.linalg.norm(v-v00,axis=1).mean()),4))
# ---- the parts: hull, then both sides of every sheet
parts=[('hull',v,t,None,None)]; flat=[]; SKN=lambda n:n.startswith(('sk','ap','tab'))
def rows(n):
    "which columns and rows of the fine cloth stay"
    c=f.sheets[n]; su,sv=L['sheets'].get(n,(6,5)); nu,nv=c['nu'],c['nv']; iu=np.unique(np.append(np.arange(0,nu,su),nu-1)); iv=np.unique(np.concatenate([[1,3] if SKN(n) else [1,2],np.arange(0,nv,sv),[nv-1]]).astype(int)); return iu,iv
def dense(V,T_,m=6):
    b=np.array([(i/m,j/m) for i in range(m+1) for j in range(m+1-i)]); b=np.stack([1-b.sum(1),b[:,0],b[:,1]],1); N_=vnormals(V,T_); X=np.einsum('bk,tkc->tbc',b,V[T_]).reshape(-1,3); M=np.einsum('bk,tkc->tbc',b,N_[T_]).reshape(-1,3); return X,M/(np.linalg.norm(M,axis=1,keepdims=True)+1e-9)
XH,MH=dense(v,t); OBS=[(XH,MH)]
def away(P,T_,X,M,far=.9): # height over the light copy, and the way out
    d_,i_=T_.query(P,k=3,workers=-1); w_=1/(d_+.02); w_/=w_.sum(1,keepdims=True); h_=(((P[:,None]-X[i_])*M[i_]).sum(-1)*w_).sum(1); g_=(M[i_]*w_[...,None]).sum(1); return np.where(d_[:,0]<far,h_,9.),g_/(np.linalg.norm(g_,axis=1,keepdims=True)+1e-9)
for n,c in sorted(f.sheets.items(),key=lambda q:0 if SKN(q[0]) else 1):
    nu,nv=c['nu'],c['nv']; iu,iv=rows(n); Q=c['V'].reshape(nv,nu,3); Q=Q[iv][:,iu].reshape(-1,3); a,b_=len(iu),len(iv); i=np.arange(a*b_).reshape(b_,a); q=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); ix=(iv[:,None]*nu+iu[None]).ravel(); 
    if hasattr(f,'full') and L.get('push',.13): # the coarse cloth must not cut into the figure
        def cen(Q): R=Q.reshape(b_,a,-1); return (R[:-1,:-1]+R[1:,:-1]+R[1:,1:]+R[:-1,1:]).reshape(-1,R.shape[2])/4
        tt_=c['t'][ix]; tk_=n not in L.get('notuck',()); top_=tt_<1e-6; wt_=L.get('push',.13)*ss(.02,.16,tt_); wl_=np.where(top_,-.02,.035+.05*ss(.03,.2,tt_)); wc_,wm_=cen(wt_).ravel(),cen(wl_).ravel(); XO,MO=[np.concatenate(z_) for z_ in zip(*OBS)]; TO=cKDTree(XO)
        Q=Q.copy()
        for _ in range(8):
            for wh_,X_ in ((0,Q),(1,cen(Q))):
                de=np.clip((wt_ if wh_==0 else wc_)-f.full.d(X_),0,.2); g_=f.full.g(X_)*de[:,None]; h_,m_=away(X_,TO,XO,MO); e_=np.clip((wl_ if wh_==0 else wm_)-h_,0,.2); g_=np.where((e_>de)[:,None],m_*e_[:,None],g_); de=np.maximum(de,e_)
                if wh_==0:
                    if tk_: g_=np.where((top_&(np.abs(h_)<.5))[:,None],m_*np.clip(-.02-h_,-.15,.15 if SKN(n) else 0.)[:,None],g_)
                    Q=Q+g_
                else: A_=np.zeros_like(Q); N_=np.zeros(len(Q))+1e-9; [ (np.add.at(A_,q[:,j],g_),np.add.at(N_,q[:,j],(de>0)*1.)) for j in range(4)]; A_=np.where((top_&tk_)[:,None],0,A_); Q=Q+A_/np.maximum(N_,1)[:,None]*.8
    if SKN(n) and tk_: # the upper edge lies flush on the figure, seen from its middle
        TV=v[t]; y0_,y1_=TV[:,:,1].min(1),TV[:,:,1].max(1); CZ=np.array([0,0,.15])
        def rad(P):
            o_=np.full(len(P),np.nan)
            for k_,p_ in enumerate(P):
                d_=np.array([p_[0],0,p_[2]-.15]); d_/=np.linalg.norm(d_)+1e-9; T3=TV[(y0_<=p_[1])&(y1_>=p_[1])]; O_=np.array([0,p_[1],.15])+d_*3.3; e1=T3[:,1]-T3[:,0]; e2=T3[:,2]-T3[:,0]; h_=np.cross(-d_,e2); a_=(e1*h_).sum(1); a_=np.where(np.abs(a_)<1e-9,1e-9,a_); s_=O_-T3[:,0]; u_=(s_*h_).sum(1)/a_; q_=np.cross(s_,e1); w_=(q_@-d_)/a_; l_=(e2*q_).sum(1)/a_; ok_=(u_>=-1e-4)&(w_>=-1e-4)&(u_+w_<=1.0001)&(l_>0)&(l_<3.3)
                if ok_.any(): o_[k_]=3.3-l_[ok_].min()
            return o_
        def setr(P,r_): d_=(P-CZ)*np.array([1,0,1]); k_=r_/(np.linalg.norm(d_,axis=1)+1e-9); return np.stack([P[:,0]*k_,P[:,1],(P[:,2]-.15)*k_+.15],1)
        rr=np.linalg.norm((Q-CZ)*np.array([1,0,1]),axis=1); hh=rad(Q); row=np.repeat(iv,a); ok_=~np.isnan(hh); lo_=np.where(row==0,.012,np.where(row==1,.035,.05)); up_=np.where(row==0,.012,np.where(row==1,.07,np.where(row==3,.17,9.))); r2=np.where(ok_,np.clip(rr,hh+lo_,hh+up_),rr); Q=setr(Q,r2)
        for _ in range(3): # middle of the fields near the edge
            Xc=cen(Q); m_=np.repeat(np.arange(b_-1),a-1)<4; hc=np.full(len(Xc),np.nan); hc[m_]=rad(Xc[m_]); rc=np.linalg.norm((Xc-CZ)*np.array([1,0,1]),axis=1); e_=np.where(np.isnan(hc),0,np.clip(hc+.03-rc,0,.2)); add=np.zeros(len(Q)); [np.maximum.at(add,q[:,j],e_) for j in range(4)]; add=np.where(top_,0,add); Q=setr(Q,np.linalg.norm((Q-CZ)*np.array([1,0,1]),axis=1)+add)
    if SKN(n): # a cape lies outside of the skirt
        t3=np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]]); X3,M3=dense(Q,t3,4); s3=np.sign((M3*(X3-np.array([0,0,.15]))*np.array([1,0,1])).sum(1).mean()); OBS.append((X3,M3*s3))
    n0=vnormals(c['V'],c['F'])[ix]; fl=(vnormals(Q,q)*n0).sum()<0; q=q[:,::-1] if fl else q
    if c['keep'] is not None: q=q[c['keep'](c['u'][ix],c['t'][ix])[q].all(1)]
    D0=np.linalg.norm(Q.reshape(b_,a,3)[:,1:]-Q.reshape(b_,a,3)[:,:-1],axis=2).mean(0); D1=np.linalg.norm(Q.reshape(b_,a,3)[1:]-Q.reshape(b_,a,3)[:-1],axis=2).mean(1); X=np.concatenate([[0],np.cumsum(D0)]); Y=np.concatenate([[0],np.cumsum(D1)]); UV0=np.stack([np.tile(X,b_),-np.repeat(Y,a),0*np.tile(X,b_)],1)
    for side in (0,1):
        qq=q if side==0 else q[:,::-1]; e=n0*(.012 if side==0 else -.012); tr=np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]]); tr=tr if side==0 else tr[:,::-1]; parts.append((n+str(side),Q+e,tr,c['W'][ix],c['wave'][ix])); flat.append(UV0*np.array([1 if side==0 else -1,1,1])*(L.get('sheetk',.62) if side==0 else L.get('innerk',.42)))
# ---- weights from the big model
P=np.concatenate([a for a,_ in f.rec]); WW=np.concatenate([w for _,w in f.rec]).astype(np.float32); T=cKDTree(P); dd,i=T.query(v,k=6,workers=-1); w=1/(dd+.03)**2; w/=w.sum(1,keepdims=True); HW=(WW[i]*w[...,None]).sum(1); say('weights from',len(P),'points')
# ---- unfold everything into one picture; the face gets more room
wh=HW[:,BI['Head']]; piv=f.b.J['Neck']; k=1+(L['face']-1)*ss(.3,1.,wh); fr=ss(-.35,.35,f.hv.I(v)[:,2]); k=1+(k-1)*(.35+.65*fr); hu=HW[:,[BI['L_Hand'],BI['R_Hand']]].sum(1); k=k*(1+(L['hand']-1)*hu); Vx=piv+(v-piv)*k[:,None]; Vx=np.where(wh[:,None]>.05,Vx,v)
PV=[(Vx.astype(np.float32),t.astype(np.uint32))]+[(fl.astype(np.float32),p[2].astype(np.uint32)) for fl,p in zip(flat,parts[1:])]
co=xatlas.ChartOptions(); co.max_cost=L.get('cost',2.6); co.max_iterations=3; co.normal_deviation_weight=1.6; co.roundness_weight=.01; co.straightness_weight=6.; po=xatlas.PackOptions(); po.padding=2; po.resolution=RES; po.bruteForce=False; po.rotate_charts=True; po.bilinear=True; a0=xatlas.Atlas(); [a0.add_mesh(*q) for q in PV]; po.texels_per_unit=20.; po.resolution=0; a0.generate(co,po); M0=[a0[k] for k in range(len(PV))]; say('pieces',a0.chart_count,a0.width,a0.height)
wm=np.array([a0.width,a0.height],np.float32); UVM=[(u*(wm if u.max()<=1.001 else 1.)).astype(np.float32) for _,_,u in M0]; at=None; lo_,hi_=.5,40.
def pack(t):
    p=xatlas.PackOptions(); p.padding=2; p.resolution=RES; p.bruteForce=False; p.rotate_charts=True; p.bilinear=True; p.texels_per_unit=t; a=xatlas.Atlas(); [a.add_uv_mesh(u,i.astype(np.uint32)) for (_,i,_),u in zip(M0,UVM)]; a.generate(co,p); return a
for _ in range(11):
    t_=(lo_*hi_)**.5; a2=pack(t_)
    if a2.atlas_count==1 and a2.width<=RES and a2.height<=RES: lo_=t_; at=a2
    else: hi_=t_
say('unfolded into',at.chart_count,'pieces,',round(lo_*20,1),'points per unit, page',at.width,at.height)
OBJ=[]; off=0; aP=[];aU=[];aF=[];aW=[];aC=[]
for (n,p,tr,w,c),kk in zip(parts,range(len(parts))):
    vm2,ix,uv=at[kk]; vm=M0[kk][0][vm2]; uv=uv*np.array([at.width/RES,at.height/RES]) if uv.max()<=1.001 else uv/RES; aP.append(p[vm]); aU.append(uv); aF.append(ix.astype(int)+off); off+=len(vm); aW.append((HW if w is None else w)[vm]); aC.append(np.zeros(len(vm)) if c is None else c[vm])
aP,aU,aF,aW,aC=[np.concatenate(x) for x in(aP,aU,aF,aW,aC)]
me=bpy.data.meshes.new('low'); me.vertices.add(len(aP)); me.vertices.foreach_set('co',B(aP).astype(np.float32).ravel()); me.loops.add(aF.size); me.loops.foreach_set('vertex_index',aF.astype(np.int32).ravel()); me.polygons.add(len(aF)); me.polygons.foreach_set('loop_start',np.arange(0,aF.size,3,dtype=np.int32)); me.update(calc_edges=True); ul=me.uv_layers.new(name='uv'); ul.uv.foreach_set('vector',aU[aF.ravel()].astype(np.float32).ravel()); me.polygons.foreach_set('use_smooth',np.ones(len(aF),bool))
# smooth normals over the seams: points at the same place share one normal
key=np.round(aP*2000).astype(np.int64); part=np.concatenate([np.full(len(at[k][0]),k) for k in range(len(parts))]); _,inv=np.unique(np.concatenate([key,part[:,None]],1),axis=0,return_inverse=True); inv=inv.ravel(); fn=np.cross(aP[aF[:,1]]-aP[aF[:,0]],aP[aF[:,2]]-aP[aF[:,0]]); N=np.zeros((inv.max()+1,3)); 
for i in range(3): np.add.at(N,inv[aF[:,i]],fn)
N=N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12); aN=N[inv]; me.normals_split_custom_set_from_vertices(B(aN).tolist())
low=bpy.data.objects.new('low',me); bpy.context.collection.objects.link(low)
# ---- paint
def src(bs,name): k=bs.inputs[name]; return (k.links[0].from_socket if k.links else None),(k.default_value if not k.links else None)
class GG(G):
    def __init__(s,t): s.t=t
LOV=[]
def wire(m):
    "red: colour (10 bits behind the point) + shine (6 bits) + 64 x light (8 bits); green: colour + glow, blue: colour + metal"
    t=m.node_tree; out=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0]; mix=[n for n in t.nodes if n.type=='MIX_SHADER']; g=GG(t); g.link=lambda a,b: t.links.new(a,b); BS=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED']; nm=m.name.rstrip('0123456789.'); gl=nm.startswith('glow')
    def vals(bs):
        def val(name,alt):
            if bs is None: return alt
            a,b=src(bs,name); return a if a is not None else b
        em=val('Emission Strength',0.); N=val('Normal',None); return val('Base Color',(.5,.5,.5,1)),val('Metallic',0.),val('Roughness',.5),val('Coat Weight',0.),N if hasattr(N,'is_output') else None,val('Emission Color',(1,1,1,1)),em
    if len(mix) and len(BS)>1: # two cloths in one: same mix of the numbers
        fa=mix[0].inputs[0]; fa=fa.links[0].from_socket if fa.links else fa.default_value; a=mix[0].inputs[1].links[0].from_node; b=mix[0].inputs[2].links[0].from_node; x,y=vals(a),vals(b); c=g.mix(fa,x[0],y[0]); mt,ro,co=[g.add(g.mul(p,g.add(1.,g.mul(fa,-1.))),g.mul(q,fa)) for p,q in zip(x[1:4],y[1:4])]; N=x[4]; ec=(1,1,1,1)
    else: c,mt,ro,co,N,ec,em=vals(BS[0] if BS else None)
    if gl: c=ec
    tn=m.get('tn')
    if tn: c=g.mix(1.,c,(.50/tn,)*3,'MULTIPLY')
    if nm.startswith('eyeball'): ro=.1; co=1.
    q=lambda x,n: g.m('FLOOR',g.mul(g.m('MINIMUM',g.m('MAXIMUM',x,0.),1.),n)); c=g.n('ShaderNodeSeparateColor',Color=c); N=N or g.n('ShaderNodeNewGeometry').outputs['Normal']
    mi=0. if gl else g.m('MAXIMUM',g.mul(mt,g.add(1.,g.mul(ro,-.9))),g.m('MAXIMUM',g.mul(co,.35),g.mul(g.ss(.55,.15,ro),.40)))
    ao=g.n('ShaderNodeAmbientOcclusion',Distance=L.get('aodist',1.3)); ao.samples=L.get('ao',14); t.links.new(N,ao.inputs['Normal']); sp=g.n('ShaderNodeSeparateXYZ',Vector=N).outputs; top=g.map(sp['Z'],-1,1,.52,1.); fr=g.map(sp['Y'],1,-1,.90,1.06); z01=g.map(sp['Z'],-1,1,0.,1.); mc=g.ramp(z01,[(0.,.16),(.42,.30),(.56,.42),(.66,1.),(.74,.62),(.88,.50),(1.,.86)]); sh=1. if gl else .50 if nm.startswith('eyeball') else g.m('MAXIMUM',.03,g.mul(g.m('POWER',ao.outputs['AO'],1.15),g.mul(g.add(g.mul(top,g.add(1.,g.mul(mt,-1.))),g.mul(mc,mt)),fr))); fl=[g.mul(q(g.m('SQRT',c.outputs[k]),1023.),1/1024) for k in range(3)]
    if not gl: lo_=g.n('ShaderNodeValue'); lo_.outputs[0].default_value=0.; LOV.append(lo_); sh=g.add(g.mul(sh,g.add(1.,g.mul(lo_.outputs[0],-1.))),g.mul(lo_.outputs[0],1.))
    R=g.add(g.add(fl[0],q(mi,63.)),g.mul(q(g.mul(sh,.8),255.),64.)); w=g.n('ShaderNodeCombineColor'); g.put(w.inputs[0],R); g.put(w.inputs[1],g.add(fl[1],63. if gl else 20. if tn else 0.)); g.put(w.inputs[2],g.add(fl[2],g.add(64.,q(mt,63.)))); e=t.nodes.new('ShaderNodeEmission'); t.links.new(w.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],out.inputs[0])
HI=[o for o in HI if not o.data.materials[0].name.startswith(('cornea','glass'))]
for o in bpy.data.objects:
    if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith(('cornea','glass')): o.hide_render=True
for m in {o.data.materials[0] for o in HI}: wire(m)
def only(L_,act=None):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L_: o.select_set(True)
    bpy.context.view_layer.objects.active=act or L_[0]
SH=[o for o in HI if o.name.startswith('sh_')]; HI=[o for o in HI if not o.name.startswith('sh_')]
import fcntl; LK=open('../tmp/bake.lock','w'); fcntl.flock(LK,fcntl.LOCK_EX); say('my turn')
only(HI); bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); hi_=bpy.context.view_layer.objects.active; HI=[hi_]; say('joined',len(hi_.data.polygons),'faces',len(hi_.data.materials),'materials')
if SH:
    only(SH); bpy.ops.object.convert(target='MESH')
    from scipy.interpolate import RegularGridInterpolator as RGI
    for o in SH: # where every point of the fine cloth lies in the picture
        n=o.name[3:].split('.')[0]; k=[p[0] for p in parts].index(n); vm,ix,uv=at[k]; pv=M0[k][0][vm]; q=np.full((len(parts[k][1]),2),np.nan); uvn=uv*np.array([at.width/RES,at.height/RES]) if uv.max()<=1.001 else uv/RES; q[pv]=uvn; c=f.sheets[n[:-1]]; nu,nv=c['nu'],c['nv']; iu,iv=rows(n[:-1]); q=q.reshape(len(iv),len(iu),2)
        if len(np.unique(pv))!=len(pv): print('sheet',n,'was cut into pieces')
        ok=~np.isnan(q[...,0]); 
        if not ok.all(): # missing corners: continue the map in a straight line
            U_,T_=np.meshgrid(iu/(nu-1),iv/(nv-1)); A_=np.stack([U_[ok],T_[ok],np.ones(ok.sum())],1); X_=np.linalg.lstsq(A_,q[ok],rcond=None)[0]; q[~ok]=np.stack([U_[~ok],T_[~ok],np.ones((~ok).sum())],1)@X_
        R_=RGI((iv/(nv-1),iu/(nu-1)),q,bounds_error=False,fill_value=None); d_=o.data; w=np.empty(len(d_.loops)*2,np.float32); d_.uv_layers['uv'].uv.foreach_get('vector',w); w=w.reshape(-1,2); xy=R_(np.stack([1-w[:,1],w[:,0]],1)); ul2=d_.uv_layers.new(name='atlas'); ul2.uv.foreach_set('vector',xy.astype(np.float32).ravel()); d_.uv_layers.active=ul2; ul2.active_render=False; d_.uv_layers['uv'].active_render=True
    only(SH); bpy.ops.object.join(); SH=[bpy.context.view_layer.objects.active]; d_=SH[0].data; d_.uv_layers.active=d_.uv_layers['atlas']; d_.uv_layers['uv'].active_render=True
s=bpy.context.scene; s.world=bpy.data.worlds.new('w'); vl=bpy.context.view_layer; R2=RES*2; bk=s.render.bake; bk.use_selected_to_active=True; bk.cage_extrusion=L['cage']; bk.max_ray_distance=L['reach']; bk.margin=0; bk.use_clear=True; cy=s.cycles; cy.use_denoising=False; cy.use_adaptive_sampling=False; cy.samples=1; cy.max_bounces=0; cy.pixel_filter_type='BOX'
im=bpy.data.images.new('bake',R2,R2,alpha=False,float_buffer=True,is_data=True); lm=bpy.data.materials.new('lowm'); lm.use_nodes=True; tn=lm.node_tree.nodes.new('ShaderNodeTexImage'); tn.image=im; lm.node_tree.nodes.active=tn; me.materials.append(lm)
nh=len(at[0][1]); me2=me.copy(); low.data=me2 # the hull alone
import bmesh
bm=bmesh.new(); bm.from_mesh(me2); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in range(nh,len(bm.faces))],context='FACES'); bm.to_mesh(me2); bm.free(); low.hide_render=False
only(HI+[low],low); bpy.ops.object.bake(type='EMIT'); say('hull painted'); low.hide_render=True
if SH:
    bk.use_selected_to_active=False; bk.use_clear=False
    for m in SH[0].data.materials: t_=m.node_tree.nodes.new('ShaderNodeTexImage'); t_.image=im; m.node_tree.nodes.active=t_
    for v_ in LOV: v_.outputs[0].default_value=L.get('foldlight',.34)
    only(SH); bpy.ops.object.bake(type='EMIT')
if L.get('hang'): # what hangs in front of a cloth is painted on it
    pn,ms,y0,y1=L['hang']; d_=hi_.data; nf=len(d_.polygons); mi_=np.empty(nf,np.int32); d_.polygons.foreach_get('material_index',mi_); cz=np.empty(nf*3,np.float32); d_.polygons.foreach_get('center',cz); cz=cz.reshape(-1,3)[:,2]; ok=np.isin(mi_,[i for i,m_ in enumerate(d_.materials) if m_.name.startswith(ms)])&(cz>y0)&(cz<y1)
    def part_of(src_,keep): m_=src_.copy(); b_=bmesh.new(); b_.from_mesh(m_); b_.faces.ensure_lookup_table(); bmesh.ops.delete(b_,geom=[b_.faces[i] for i in np.where(~keep)[0]],context='FACES'); b_.to_mesh(m_); b_.free(); o_=bpy.data.objects.new('part',m_); bpy.context.collection.objects.link(o_); return o_
    k0=[p[0] for p in parts].index(pn); n0_=sum(len(at[k_][1]) for k_ in range(k0)); fk=np.zeros(len(aF),bool); fk[n0_:n0_+len(at[k0][1])]=True; oh=part_of(d_,ok); ol=part_of(me,fk); hi_.hide_render=True
    for v_ in LOV: v_.outputs[0].default_value=0.
    if SH: SH[0].hide_render=True
    bk.use_selected_to_active=True; bk.use_clear=False; bk.cage_extrusion=.55; bk.max_ray_distance=1.2; only([oh,ol],ol); bpy.ops.object.bake(type='EMIT'); say('hanging things',int(ok.sum()),'faces')
a=np.empty(R2*R2*4,np.float32); im.pixels.foreach_get(a); full=a.reshape(R2,R2,4)[::-1,:,:3]; say('painted')
cvi=Image.new('L',(R2,R2),0); dr=ImageDraw.Draw(cvi); U=aU*R2; U=np.stack([U[:,0],R2-U[:,1]],1)
for q in U[aF]: dr.polygon([tuple(x) for x in q],fill=255,outline=255)
cv=np.asarray(cvi)>0; fr=full-np.floor(full); it=np.floor(full); col=(np.round(fr*1024)/1023)**2; mi=np.mod(it[...,0],64)/63; li=np.floor(it[...,0]/64)/255/.8; gl=it[...,1]>30; tnt=(it[...,1]>10)&~gl; mt=np.mod(it[...,2],64)/63; hit=cv&(it[...,2]>=64); say('used %.0f%% of the picture, missed %.2f%%'%(100*cv.mean(),100*(1-hit.sum()/cv.sum())))
_,ix=edt(~hit,return_distances=True,return_indices=True); col,mi,li,gl,mt,tnt=[x[ix[0],ix[1]] for x in(col,mi,li,gl,mt,tnt)]
np.savez_compressed(OUT+who+'.bake.npz',col=(col**.5*255+.5).clip(0,255).astype(np.uint8),li=(li*200+.5).clip(0,255).astype(np.uint8),mi=(mi*255).astype(np.uint8),gl=gl,mt=(mt*255).astype(np.uint8),cv=cv,tn=tnt)
# ---- the far copy uses the same points
ix0=aF.astype(np.uint32).ravel(); dst=np.zeros(len(ix0),np.uint32); n=meshoptimizer.simplify(dst,ix0,aP.astype(np.float32),target_index_count=L['far']*3,target_error=.25); far=dst[:n].reshape(-1,3).astype(int); say('far copy',len(far),'triangles')
# three bones each
o=np.argsort(-aW,1)[:,:3]; w=np.take_along_axis(aW,o,1); w/=w.sum(1,keepdims=True); bp,bq=f.b.bindlocal(); e=f.b.eyes['l']
np.savez(OUT+who+'.low.npz',P=aP/10,N=aN,U=aU,F=aF,F1=far,B=o,W=w,C=aC,bp=np.array(bp),bq=np.array(bq),brow=np.array(f.browp[0]) if getattr(f,'browp',None) else np.zeros((0,2)),browc=np.array(f.browp[1]) if getattr(f,'browp',None) else np.zeros(3),hd=np.array([f.hv.sc,*f.hv.of]),eye=np.array([*(e[0]/10),e[1]/10]),sex=f.b.sex,n0=len(at[0][0])); print('triangles',len(aF),'points',len(aP)); say('done')

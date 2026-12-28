# a light 3D bust of a character for the race, from the same scene as the big picture:  bust.py who
import sys,os,math,time; sys.path.insert(0,'.')
import numpy as np, bpy, lib
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
from mathutils.bvhtree import BVHTree
from mathutils import Vector
who=sys.argv[1]; T0=time.time(); REC=[]; EY=[]; LIP={}
def mesh(name,V,F,mat=None,smooth=True,sub=0,attrs=None,uv=None): REC.append(dict(k='m',n=name,V=np.array(V,float),F=np.array(F),col=None if not attrs or 'Col' not in attrs else np.array(attrs['Col'],float)[:,:3],cav=None if not attrs or 'cav' not in attrs else np.array(attrs['cav']),uv=uv,mat=mat.name if mat else ''))
def strands(name,P,r0,r1,mat,col=None,taper=.6,rand=None): REC.append(dict(k='s',n=name,P=np.array(P,np.float32),col=None if col is None else np.array(col,float),mat=mat.name if mat else ''))
def eye(c,R,gaze,iris,*a,**k): EY.append(dict(c=np.array(c,float),R=float(R),iris=np.array(iris,float),slit=k.get('slit'),ir=k.get('iris_r',.5),sc=np.array(k.get('sclera',(.8,.74,.7)),float),inner=np.array(k['inner'],float) if k.get('inner') is not None else np.array(iris,float)*1.6)); return c,R
lib.mesh,lib.strands,lib.eye=mesh,strands,eye; lib.render=lambda *a,**k:None
import body; body.make_pose=lambda **k:(lambda P,w=None:np.asarray(P,float))
import human, sculpted; sculpted.CC=os.path.abspath('../cc/out')+'/'
_sk=human.skin_mat
def skin_mat(name,lips,*a,**k): LIP[name]=(np.array(lips,float),k.get('liner',0.)); return _sk(name,lips,*a,**k)
human.skin_mat=skin_mat
rgb=lib.rgb; ss=lib.ss if hasattr(lib,'ss') else body.ss
argv=sys.argv; sys.argv=[who+'.py','/tmp/x.png','96','4','.30']; src=open(who+'.py').read(); exec(compile(src,who,'exec'),{'__name__':'__main__'}); print(who,'scene',len(REC),'parts',len(EY),'eyes %.1fs'%(time.time()-T0))
# ---- heads look straight ahead
YAW={'krix':((0,.28),.36),'vespira':((0,.30),-.34),'ssar':((.02,.38),.44),'zsira':((-.02,.42),-.42),'ramor':((0,.34),.14)}.get(who)
def straight(P):
    if not YAW: return P
    (ox,oz),yw=YAW; a=yw*ss(6.3,7.3,P[...,1]); x=P[...,0]-ox; z=P[...,2]-oz; c,s=np.cos(a),np.sin(a); return np.stack([c*x-s*z+ox,P[...,1],s*x+c*z+oz],-1)
BODY=('w1','w2','ruff')
# ---- in the game: kind of surface, and a colour where the big picture gets it from the material
KIND={'cape':'matte','red':'matte','shirt':'matte','dark':'matte','hair':'gloss','braid':'gloss','horn':'gloss','suit':'metal','metal':'metal','gold':'metal','beard':'matte','mane':'matte','pelt':'matte','shawl':'matte','wreath':'matte','crest':'matte','goat':'matte','ruff':'matte','skin2':'matte'}
TINT={('vlad','cape'):'1b1522',('nocta','cape'):'1b1522',('vlad','red'):'b0101e',('nocta','red'):'b0101e',('vlad','suit'):'2a3142',('nocta','suit'):'2a3142',('vlad','metal'):'2c3548',('nocta','metal'):'2c3548',('vlad','dark'):'201a20',('nocta','dark'):'201a20',('ramor','dark'):'3a2822',('capra','dark'):'3a2822',
 ('volt','metal'):'35475f',('volt','suit'):'222a36',('volt','dark'):'16181e',('nyx','metal'):'463a6c',('nyx','suit'):'2c2540',('nyx','dark'):'17141e',('ssar','metal'):'4a4a50',('zsira','metal'):'4a3a8c',('ramor','metal'):'4a4e5a',('capra','metal'):'3c3646',('gogmog','metal'):'4a4e5a',('idada','metal'):'4a3a6a','gold':'c48e34'}
SMALL={'tooth':90,'mouth':40,'lip':56,'gem':70,'glow':130} # stay as they are, on top
VOX={'hair':.075,'beard':.050,'mane':.085,'pelt':.080,'shawl':.085,'wreath':.075,'braid':.050,'crest':.065,'goat':.045,'ruff':.080,'brow':.030}
SKIPS={'coat','coat2','velvet','velvet2','earfur','lash','goat2','silver'}
THICK={'cape':.034,'red':.034,'gold':.022,'metal':.016,'suit':.006,'skin2':.010,'dark':.010,'shirt':.014}
N_HORN={'ramor':300,'capra':380,'gogmog':300,'krix':260,'vespira':220,'ssar':300,'zsira':330}.get(who,120); N_GOLD={'nocta':360,'capra':300,'idada':300,'gogmog':160,'volt':90,'nyx':90}.get(who,160)
N_SKIN={'vlad':1150,'nocta':1150,'volt':1000,'nyx':1000,'capra':1150,'ramor':1100,'krix':1500,'vespira':1400,'ssar':1600,'zsira':1500,'gogmog':2300,'idada':2300}[who]; N_REST={'krix':1100,'vespira':1000,'ssar':1100,'zsira':1500,'volt':2000,'nyx':2000,'gogmog':1500,'idada':1600,'capra':1700}.get(who,1800)
YMIN=4.30; h=.036
OUTP=[] # name, kind, V, F, col
def tri(F): F=np.asarray(F); return F if F.shape[1]==3 else np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]])
def clean(V,F,*A):
    u=np.unique(F); r=-np.ones(len(V),int); r[u]=np.arange(len(u)); return (V[u],r[F])+tuple(a[u] for a in A)
def vol(V,F): a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; return (np.cross(a,b)*c).sum()/6
def nrm(V,F):
    fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); N=np.zeros_like(V)
    for i in range(3): np.add.at(N,F[:,i],fn)
    return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9)
def bvh(L):
    A=[]; o=0
    for V,F in L: A.append(F+o); o+=len(V)
    return BVHTree.FromPolygons(np.concatenate([V for V,F in L]).tolist(),np.concatenate(A).tolist(),epsilon=0.)
rng=np.random.RandomState(0); D=rng.randn(26,3); D[:,2]*=1.; D/=np.linalg.norm(D,axis=1,keepdims=True)
def seen(bv,V,N,L,far):
    "how open the place around each point is, 0..1"
    ao=np.zeros(len(V)); S=np.where((N@D.T)>0,1.,-1.); 
    for i in range(len(V)):
        o=Vector(V[i]+N[i]*.03); h=0.; g=0.
        for j in range(L):
            c=abs(float(N[i]@D[j])); q=bv.ray_cast(o,Vector(D[j]*S[i,j]),far); g+=c; h+=0 if q[0] is None else c*(1-q[3]/far)**.5
        ao[i]=1-h/max(g,1e-6)
    return ao

import subprocess
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates,binary_dilation,label,distance_transform_edt
OFF=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]])
def qem(V,F,L,W,n,el=2e-4):
    fn='/tmp/q_%s'%who; f=open(fn+'.i','wb'); f.write(np.array([len(V),len(F)],np.int32).tobytes()); f.write(V.astype(np.float32).tobytes()); f.write(F.astype(np.int32).tobytes()); f.write(np.asarray(L,np.int32).tobytes()); f.write(np.asarray(W,np.float32).tobytes()); f.close(); subprocess.check_call(['../qem',fn+'.i',fn+'.o',str(n),str(el)]); d=open(fn+'.o','rb').read(); nv,nf=np.frombuffer(d[:8],np.int32); o=8; V=np.frombuffer(d[o:o+nv*12],np.float32).reshape(-1,3).astype(float); o+=nv*12; F=np.frombuffer(d[o:o+nf*12],np.int32).reshape(-1,3).astype(int); o+=nf*12; L=np.frombuffer(d[o:o+nf*4],np.int32); os.remove(fn+'.i'); os.remove(fn+'.o'); return V,F,L
def weld(V,F,*A):
    g,i,r=np.unique(np.round(V/.0015).astype(int),axis=0,return_index=True,return_inverse=True); r=r.ravel(); F=r[F]; F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]; return (V[i],F)+tuple(a[i] for a in A)
def smooth(V,F,n,lam=.5):
    from scipy.sparse import coo_matrix
    a=np.concatenate([F[:,0],F[:,1],F[:,2]]); b=np.concatenate([F[:,1],F[:,2],F[:,0]]); M=coo_matrix((np.ones(len(a)*2),(np.concatenate([a,b]),np.concatenate([b,a]))),shape=(len(V),)*2).tocsr(); M.data[:]=1; d=np.asarray(M.sum(1)).ravel()[:,None]+1e-9
    for _ in range(n): V=V+lam*(M@V/d-V); V=V-(lam+.02)*(M@V/d-V)*1.
    return V
def lap(V,F,n):
    from scipy.sparse import coo_matrix
    a=np.concatenate([F[:,0],F[:,1],F[:,2]]); b=np.concatenate([F[:,1],F[:,2],F[:,0]]); M=coo_matrix((np.ones(len(a)*2),(np.concatenate([a,b]),np.concatenate([b,a]))),shape=(len(V),)*2).tocsr(); M.data[:]=1; d=np.asarray(M.sum(1)).ravel()[:,None]+1e-9
    for _ in range(n): V=V+.6*(M@V/d-V)
    return V
def shade(V0,col0,V): d,i=cKDTree(V0).query(V,k=min(4,len(V0))); w=1/(d+.015); return (col0[i]*w[...,None]).sum(1)/w.sum(1)[:,None]
# ---- gather
SK=[]; PT=[]; EX=[]
for r in REC:
    nm=r['n'].split('_')[-1] if r['n'].startswith(who+'_') else r['n']
    if r['k']=='m':
        if r['n'][:2] in('w1','w2'): EX.append((r['n'],'wing',r['V'],r['F'],r['col'],0)); continue
        V=straight(r['V']); F=tri(r['F']); base='gold' if nm=='ring' else 'tooth' if nm=='fang' else 'metal' if nm=='brow' and who in('volt','nyx') else 'suit' if nm=='brow' else nm; col=r['col'].copy() if r['col'] is not None else np.ones((len(V),3))*np.array(rgb('e8dcc0'))
        if base=='fur': continue
        if base=='glow': col=np.ones((len(V),3))*np.array(rgb({'volt':'9ae4ff','nyx':'cc90ff'}.get(who,'ffb060')))
        tn=TINT.get((who,base)) or TINT.get(base)
        if tn: l=col.mean(1); l=np.clip(l/(np.median(l)+1e-6),.45,1.6); col=np.array(rgb(tn))*(.45+.55*l)[:,None]
        if r['cav'] is not None: col=col*(.40+.60*ss(.55,.98,r['cav']))[:,None]
        if nm=='skin' and r['uv'] is not None and LIP:
            lp,ln=list(LIP.values())[0]; a=body.mask_at('lips',np.asarray(r['uv'])); b=body.mask_at('eyelids',np.asarray(r['uv'])); m=np.zeros(len(V)); m2=np.zeros(len(V)); k=np.zeros(len(V)); np.add.at(m,r['F'].ravel(),a.ravel()); np.add.at(m2,r['F'].ravel(),b.ravel()); np.add.at(k,r['F'].ravel(),1); m=ss(.25,.75,m/np.maximum(k,1))[:,None]; m2=ss(.2,.8,m2/np.maximum(k,1))[:,None]*max(ln,.35); col=col*(1-m2)+np.array([.012,.007,.010])*m2; col=col*(1-m)+lp*m; r['lab']=(m[:,0]>.5).astype(int)
        if base=='skin': SK.append((V,F,col,r.get('lab'))); continue
        if base in SMALL: F=F[V[F].mean(1)[:,1]>YMIN]; EX.append((r['n'],'glow' if base=='glow' else 'gloss' if base in('gem','tooth') else 'matte')+clean(V,F,col)+((24 if nm=='fang' else SMALL[base]),)) if len(F) else None; continue
        if base in('horn','gold'):
            if base=='gold' and who not in('ssar','krix','vespira'):
                cy=V[F].mean(1); hd=(cy[:,1]>(6.75 if who not in('zsira','ssar') else 7.2))
                if who in('vlad',): hd&=False
                if who in('nocta',): hd&=np.abs(cy[:,0])<1.15
            else: hd=np.ones(len(F),bool)&(base=='horn')
            if hd.sum()>60: a_=clean(V,F[hd],col); EX.append((r['n'],KIND[base])+a_+({'horn':N_HORN,'gold':N_GOLD}[base],)); F=F[~hd]
            if len(F)<60: continue
            V,F,col=clean(V,F,col)
        PT.append((base,V,F,col))
    else:
        if nm in SKIPS or nm not in VOX: continue
        hh=VOX[nm]*(1.5 if nm=='brow' and who=='gogmog' else 1); P=r['P']; c=r['col']
        if nm=='hair' and who=='vlad':
            for q in REC:
                if q['n']=='silver': c=np.concatenate([np.ones((len(P),3))*np.array(rgb('1a1416')),np.ones((len(q['P']),3))*np.array(rgb('b8bac4'))]); P=np.concatenate([P,q['P']])
        if r['n'] not in BODY: P=straight(P)
        m=max(6,int(np.linalg.norm(np.diff(P[:200],axis=1),axis=2).sum(1).mean()/(hh*.6))); t=np.linspace(0,P.shape[1]-1,m); i=np.minimum(t.astype(int),P.shape[1]-2); f=(t-i)[None,:,None]; X=P[:,i]*(1-f)+P[:,i+1]*f; c=np.ones((len(P),3))*np.array(rgb('1a1416')) if c is None else c; tt=np.linspace(0,1,m)
        if nm=='crest': g=np.array([[.30,.01,.01],[.85,.07,.01],[.95,.25,.02],[.98,.62,.12]]); cc=np.stack([np.interp(tt,np.linspace(0,1,4),g[:,j]) for j in range(3)],1)[None]*c[:,None]
        else: cc=c[:,None]*(.42+.58*ss(0,.7,tt))[None,:,None]
        X=X.reshape(-1,3); cc=np.broadcast_to(cc,(len(P),m,3)).reshape(-1,3); k=X[:,1]>YMIN-.4; X,cc=X[k],cc[k]; lo=X.min(0)-4*hh; N=((X.max(0)+4*hh-lo)/hh).astype(int)+1; Hd,_=np.histogramdd((X-lo)/hh,bins=N,range=[(0,a) for a in N]); Hd=gaussian_filter(np.minimum(Hd,np.quantile(Hd[Hd>0],.85)),.85); s=map_coordinates(Hd,((X-lo)/hh-.5).T,order=1); V,F,_,_=marching_cubes(Hd,np.quantile(s,{'crest':.22,'beard':.03,'hair':.05,'wreath':.08,'brow':.10}.get(nm,.12))); V=(V+.5)*hh+lo; F=F[:,::-1]
        if vol(V-V.mean(0),F)<0: F=F[:,::-1]
        from scipy.sparse.csgraph import connected_components; from scipy.sparse import coo_matrix
        nc,l=connected_components(coo_matrix((np.ones(len(F)*2),(np.concatenate([F[:,0],F[:,1]]),np.concatenate([F[:,1],F[:,2]]))),shape=(len(V),)*2),directed=False); sz=np.bincount(l); F=F[sz[l[F[:,0]]]>max(30,.02*len(V))]; V,F=clean(V,F)
        if len(F)<8: continue
        j=np.random.RandomState(1).permutation(len(X))[:60000]; d,i=cKDTree(X[j]).query(V,k=3); col=cc[j][i].mean(1); 
        if nm=='hair' and who=='vlad': q=cc[j][i]; col=q[np.arange(len(q)),q.sum(2).argmax(1)]
        # light and dark locks
        if nm in('hair','mane','pelt','shawl','beard','wreath','ruff','braid'): col=col*(.72+.5*np.random.RandomState(3).rand(400)[np.floor((V[:,0]*6.1+V[:,2]*5.3+V[:,1]*.8)).astype(int)%400])[:,None]
        if nm=='brow': EX.append((r['n'],'matte',V,F,col*.8,120 if who=='gogmog' else 44)); continue
        PT.append((nm,V,F,np.clip(col,0,1)))
EXN=len(EX)
print('gathered %.1fs'%(time.time()-T0)); 
# ---- the skin: smoothed a little, then fewer triangles; the face keeps more, lips keep a clean edge
bvA=[]
V,F,col,lab=SK[0]; F=F[V[F].mean(1)[:,1]>YMIN]; 
if vol(V-V.mean(0),F)<0: F=F[:,::-1]
A=(V,F,col,lab if lab is not None else np.zeros(len(V),int)); V,F,col,lab=clean(*A); V,F,col,lab=weld(V,F,col,lab); V0,c0=V,col
SKIN=[V,F,col,lab]
# ---- everything else as one closed skin: the distance to the nearest part
lo=np.array([min(p[1][:,i].min() for p in PT) for i in range(3)])-5*h; hi=np.array([max(p[1][:,i].max() for p in PT) for i in range(3)])+5*h; lo=np.maximum(lo,[-2.75,YMIN-.45,-2.4]); hi=np.minimum(hi,[2.75,12.,2.4]); N=((hi-lo)/h).astype(int)+1; best=np.full(N,9.,np.float32); 
allV=[]; allC=[]; allL=[]; names=[]
for q,(nm,V,F,col) in enumerate(PT):
    if vol(V-V.mean(0),F)<0: F=F[:,::-1]
    Nn=nrm(V,F); k=V[:,1]>YMIN-.6; 
    # extra points so that big triangles are covered
    X=[V]; C=[col]; NN=[Nn]; a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; sz=np.linalg.norm(np.cross(b-a,c-a),axis=1)
    for u in ((1/3,1/3),(.5,.5),(.5,0),(0,.5)): m=sz>(h*.9)**2; X.append((a+(b-a)*u[0]+(c-a)*u[1])[m]); n=np.cross(b-a,c-a)[m]; NN.append(n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)); C.append((col[F[:,0]]*(1-u[0]-u[1])+col[F[:,1]]*u[0]+col[F[:,2]]*u[1])[m])
    X,Nn,C=np.concatenate(X),np.concatenate(NN),np.concatenate(C); k=X[:,1]>YMIN-.55; X,Nn,C=X[k],Nn[k],C[k]
    if len(X)<20: continue
    g=np.round((X-lo)/h).astype(int); g=g[((g>=0)&(g<N)).all(1)]; near=np.zeros(N,bool); near[g[:,0],g[:,1],g[:,2]]=True; near=binary_dilation(near,np.ones((3,3,3),bool),2)
    I=np.argwhere(near); Y=I*h+lo; d,i=cKDTree(X).query(Y,k=5,workers=2); s=((Y[:,None]-X[i])*Nn[i]).sum(2); w=((d[:,:1]+.004)/(d+.004))**5; sg=np.sign((s/(d+1e-5)*w).sum(1)); sg[sg==0]=1; pd=(s*w).sum(1)/w.sum(1); tg=np.sqrt(np.maximum(d[:,0]**2-s[:,0]**2,0)); u=np.clip((tg-.020)/.025,0,1); f=np.where(np.sign(pd)==sg,pd*(1-u)+sg*d[:,0]*u,sg*.002).astype(np.float32); fld=np.zeros(N,np.float32); fld[near]=f; far=~near; lb,nl=label(far); so=np.zeros(nl+1); fc_=np.zeros(nl+1); 
    edge=binary_dilation(near)&far; _e=np.argwhere(edge); q0=np.clip(_e[:,None]+OFF[None],0,N-1); nn_=near[q0[...,0],q0[...,1],q0[...,2]]; va=np.where(nn_,fld[q0[...,0],q0[...,1],q0[...,2]],0).sum(1); np.add.at(so,lb[edge],np.sign(va)); fld[far]=np.where(so[lb[far]]>=0,.2,-.2); 
    if nm=='gold':
        core=distance_transform_edt(~(fld<-.030))*h; gx,gy,gz=np.meshgrid(*[np.arange(N[a_])*h+lo[a_] for a_ in range(3)],indexing='ij',sparse=True); thin=(core>.10)&(gz>.0)&(gy<{'vlad':5.35,'nocta':5.30,'capra':5.2,'idada':5.3,'zsira':5.2,'gogmog':4.9}.get(who,0.))&(np.abs(gx)<1.55); fld[thin]=np.maximum(fld[thin],.12)
    fld-=THICK.get(nm,0.)
    if os.environ.get('DBG'): 
        _v,_f,_,_=marching_cubes(np.where(np.isfinite(fld),fld,1),0.) if fld.min()<0<fld.max() else (V,F,0,0); print('  ',nm,'fine faces',len(F),'open edges',int((np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1),axis=0,return_counts=True)[1]==1).sum()),'field faces',len(_f),'vol %.2f'%vol(V-V.mean(0),F),'inside cells',int((fld<0).sum()),'pieces',nl)
        P=_v*h+lo; np.save('/tmp/dbg_%d_%s.npy'%(q,nm),np.concatenate([P[_f].mean(1),np.cross(P[_f[:,1]]-P[_f[:,0]],P[_f[:,2]]-P[_f[:,0]])],1))
    best=np.minimum(best,fld); allV.append(X+Nn*THICK.get(nm,0.)); allC.append(C); allL.append(np.full(len(X),q)); names.append(nm)
# narrow gaps and hollows that cannot be reached from outside are filled
fl=int(round((YMIN-.02-lo[1])/h)); free=best>.055; free[:,:fl]=False; lb,_=label(free); reach=lb==lb[0,-1,0]; dist=distance_transform_edt(~reach)*h; best=np.minimum(best,(.062-dist).astype(np.float32)); 
best[:,:1]=np.maximum(best[:,:1],.1); best[:1]=best[-1:]=.1; best[:,:,:1]=best[:,:,-1:]=.1; best[:,-1:]=.1
print('distance %.1fs'%(time.time()-T0),N); V,F,_,_=marching_cubes(best,0.); V=V*h+lo; F=F[:,::-1]
if vol(V-V.mean(0),F)<0: F=F[:,::-1]
nc=None
from scipy.sparse.csgraph import connected_components; from scipy.sparse import coo_matrix
l=connected_components(coo_matrix((np.ones(len(F)*2),(np.concatenate([F[:,0],F[:,1]]),np.concatenate([F[:,1],F[:,2]]))),shape=(len(V),)*2),directed=False)[1]; sz=np.bincount(l); F=F[sz[l[F[:,0]]]>150]; F=F[V[F].mean(1)[:,1]>YMIN]; V,F=clean(V,F)
AV,AC,AL=np.concatenate(allV),np.concatenate(allC),np.concatenate(allL); T=cKDTree(AV); d,i=T.query(V,k=1,workers=2); i=i[:,None]; L=AL[i[:,0]]
# thin lines of another colour go, big shapes stay: the most common part around each point
KDV=cKDTree(V); S=cKDTree(V); nb=S.query(V,k=22,workers=2)[1]; 
for _ in range(2):
    cnt=np.zeros((len(V),len(PT)),np.float32); 
    for j in range(22): np.add.at(cnt,(np.arange(len(V)),L[nb[:,j]]),1.)
    for q,p in enumerate(PT): cnt[:,q]*={'gold':1.12,'red':1.0}.get(p[0],1.)
    L=cnt.argmax(1)
FL=np.where((L[F[:,0]]==L[F[:,1]])|(L[F[:,0]]==L[F[:,2]]),L[F[:,0]],L[F[:,1]])
soft=np.isin(L,[q for q,p in enumerate(PT) if p[0] in('cape','red','shirt','ruff','pelt','shawl')]); Va=smooth(V,F,6); Vb=lap(V,F,14); V=np.where(soft[:,None],Vb,Va)
print('labels %.1fs'%(time.time()-T0),len(F)); 
# what nobody can see goes
FLOOR=(np.array([[-5,YMIN,-5],[5,YMIN,-5],[5,YMIN,5],[-5,YMIN,5.]]),np.array([[0,2,1],[0,3,2]])); bv=bvh([(V,F),(SKIN[0],SKIN[1]),FLOOR]); v=seen(bv,V,nrm(V,F),10,3.0)>.10; k=v[F].sum(1)>=2; F,FL=F[k],FL[k]; u=np.unique(F); r=-np.ones(len(V),int); r[u]=np.arange(len(u)); V,L=V[u],L[u]; F=r[F]
WL=np.array([{'cape':.16,'red':.22,'suit':.8,'shirt':.6,'metal':2.2,'gold':2.0,'hair':7.,'beard':5.,'horn':3.,'mane':1.2,'crest':1.6,'braid':2.}.get(p[0],1.) for p in PT]); W=WL[L]*np.where(V[:,1]>7.0,1.5,1.)*(np.where((np.abs(V[:,0])>.62)&(V[:,1]>5.9)&(V[:,1]<7.9),4.,1.) if who in('volt','nyx') else 1.)*np.where(V[:,2]>-.3,1.,.6); 
l=connected_components(coo_matrix((np.ones(len(F)*2),(np.concatenate([F[:,0],F[:,1]]),np.concatenate([F[:,1],F[:,2]]))),shape=(len(V),)*2),directed=False)[1]; ar=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; A_=np.bincount(l[F[:,0]],ar,minlength=l.max()+1); k=A_[l[F[:,0]]]>.05; F,FL=F[k],FL[k]; u=np.unique(F); r=-np.ones(len(V),int); r[u]=np.arange(len(u)); V,L,W=V[u],L[u],W[u]; F=r[F]; print('seen',len(F),'area %.1f'%ar[k].sum(),{PT[q][0]:round(float(ar[k][FL==q].sum()),1) for q in np.unique(FL)}); V2,F2,L2=qem(V,F,FL,W,N_REST)
print('rest %.1fs'%(time.time()-T0),len(F2)); V,F,col,lab=SKIN; v=seen(bv,V,nrm(V,F),10,2.0)>.10; k=v[F].sum(1)>=2; V,F,col,lab=clean(V,F[k],col,lab); V1=smooth(V,F,10 if who in('gogmog','idada') else 3) if who not in('volt','nyx') else V
fc=[straight(e['c'][None])[0] for e in EY]; W=np.ones(len(V)); mid=np.mean(fc,0)
if who in('gogmog','idada'): W+=4*np.max([np.exp(-(np.linalg.norm(V-c-np.array([0,-.3,.1]),axis=1)/.75)**4) for c in fc],0)
else: W+=6*np.exp(-(np.linalg.norm(V-np.array([0,mid[1]-.35,mid[2]+.1]),axis=1)/1.0)**4)
FL=(lab[F].sum(1)>=2).astype(int); V1,F1,L1=qem(V1,F,FL,W,N_SKIN); 
bv=bvh([(V2,F2),(V1,F1)])
def put(name,kind,V,F,col,far=1.2):
    a=seen(bv,V,nrm(V,F),26,far); OUTP.append((name,kind,V,F,col*(.28+.72*ss(.15,.90,a))[:,None]))
n1=nrm(V1,F1); ao=seen(bv,V1,n1,26,1.2); sh=(.28+.72*ss(.15,.90,ao))[:,None]
for l in np.unique(L1): # lips apart, so that their edge is sharp
    f=F1[L1==l]; k=lab==l; VV,FF,ss_=clean(V1,f,sh); OUTP.append(('skin' if l==0 else 'lips','matte' if who not in('krix','vespira') else 'gloss',VV,FF,shade(V[k],col[k],VV)*ss_))
n2=nrm(V2,F2); ao=seen(bv,V2,n2,26,1.2); sh=(.28+.72*ss(.15,.90,ao))[:,None]
for l in np.unique(L2):
    nm=PT[l][0]; k=AL==l; f=F2[L2==l]; VV,FF,ss_=clean(V2,f,sh); kd=KIND.get(nm,'matte'); 
    if who in('krix','vespira') and kd=='metal' and nm!='gold': kd='gloss'
    OUTP.append((nm,kd,VV,FF,shade(AV[k],AC[k],VV)*ss_))
# ---- small things on top
for n,k,V,F,c,m in EX:
    if k=='wing': continue
    V,F,c=weld(V,F,c); 
    if vol(V-V.mean(0),F)<0: F=F[:,::-1]
    out=.034 if k=='glow' else .02 if 'gem' in n else .01 if 'brow' in n else 0.; V3,F3,_=qem(V+nrm(V,F)*out,F,np.zeros(len(F),int),np.ones(len(V)),m); c3=shade(V,c,V3)
    if k=='glow': OUTP.append((n,k,V3,F3,c3))
    else: put(n,k,V3,F3,c3)
# ---- wings: an even net, with dark ribs
for n,k,V,F,c,m in EX:
    if k!='wing': continue
    G=V.reshape(420,200,3); K=c.reshape(420,200,3); iu=np.linspace(2,419,30).astype(int); iv=np.linspace(0,199,11).astype(int); X=G[np.ix_(iu,iv)].reshape(-1,3); C=np.stack([gaussian_filter(K[...,j],4)[np.ix_(iu,iv)] for j in range(3)],-1).reshape(-1,3); q=np.arange(330).reshape(30,11); f=np.stack([q[:-1,:-1],q[1:,:-1],q[1:,1:],q[:-1,1:]],-1).reshape(-1,4); OUTP.append((n,'wing',X,tri(f),np.clip(C*1.5,0,1)))
    VV=[]; FF=[]; ax=nz0=lambda a:a/(np.linalg.norm(a)+1e-9)
    for j,wd in ((0,.030),(199,.030),(20,.022),(52,.022),(83,.026),(110,.034),(150,.022)):
        L_=G[np.linspace(2,419,16).astype(int),j]; nn=np.cross(G[200,150]-G[200,40],G[300,100]-G[100,100]); nn/=np.linalg.norm(nn); o=len(VV)
        for i in range(16): t=L_[min(i+1,15)]-L_[max(i-1,0)]; sd_=np.cross(t,nn); sd_/=np.linalg.norm(sd_)+1e-9; w=wd*(1-.65*i/15); VV+=[L_[i]+sd_*w,L_[i]-sd_*w,L_[i]+nn*w*.8]
        for i in range(15):
            for a,b in((0,1),(1,2),(2,0)): p=o+i*3; FF+=[[p+a,p+b,p+3+b],[p+a,p+3+b,p+3+a]]
    VV=np.array(VV); FF=np.array(FF); FF=FF if vol(VV-VV.mean(0),FF)>0 else FF[:,::-1]; OUTP.append((n+'_glow','gloss',VV,FF,np.ones((len(VV),3))*np.array(rgb('3a1440'))))
# ---- eyes
for e in EY:
    c=straight(e['c'][None])[0]; R=e['R']; ir=e['ir']; rings=[0,ir*.38,ir*.45,ir*.86,ir*1.05,ir*1.5,1.45]; na=10; V=[]; C=[]; F=[]
    for q,th in enumerate(rings):
        cl=[(.004,.002,.002),(.004,.002,.002),e['inner'],e['iris'],e['sc']*.42,e['sc']*.5,e['sc']*.25][q]
        for a in range(na):
            an=a/na*2*math.pi; sx=.38 if e['slit'] and q in(1,2) else 1.; V.append(c+R*1.02*np.array([math.sin(th)*math.cos(an)*sx,math.sin(th)*math.sin(an),math.cos(th)])); C.append(np.array(cl,float))
    for q in range(len(rings)-1):
        for a in range(na): i=q*na+a; j=q*na+(a+1)%na; F+=[[i,i+na,j+na],[i,j+na,j]] if q else [[i,i+na,j+na]]
    OUTP.append(('eye','glow',np.array(V),np.array(F),np.array(C)))
# lashes of the big eyes
if who=='idada':
    for r in REC:
        if r['k']=='s' and r['n']=='lash':
            P=r['P'][::7]; V=[]; F=[]
            for S in P: a,b,cx=S[0],S[len(S)//2],S[-1]; w=np.array([.022,0,0]); i=len(V); V+=[a-w,a+w,b-w*.7,b+w*.7,cx]; F+=[[i,i+1,i+3],[i,i+3,i+2],[i+2,i+3,i+4],[i+1,i,i+3],[i+3,i,i+2],[i+3,i+2,i+4]]
            OUTP.append(('lash','matte',np.array(V),np.array(F),np.ones((len(V),3))*.012))

FIN=OUTP
if os.environ.get('DBG'):
    for i,(n,k,V,F,c) in enumerate(FIN[:0]): pass
    f=open('/tmp/dbg_all.npy','wb'); np.save(f,np.concatenate([np.concatenate([V[F].mean(1),np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])],1) for n,k,V,F,c in FIN])); f.close()
tot=sum(len(p[3]) for p in FIN); print(who,'triangles',tot,' '.join('%s:%d'%(p[0].replace(who+'_',''),len(p[3])) for p in FIN),'%.1fs'%(time.time()-T0))
np.savez_compressed('../out/'+who+'.npz',n=len(FIN),**{f'{a}{i}':x for i,p in enumerate(FIN) for a,x in (('k',p[1]),('m',p[0]),('V',p[2].astype(np.float32)),('F',p[3].astype(np.int32)),('C',np.clip(p[4],0,1).astype(np.float32)))})

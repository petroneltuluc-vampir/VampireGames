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
KIND.update({'under':'matte','collar':'gloss','glit':'metal','night':'gloss'}); SMALL['pearl']=60
TINT.update({('falx','gem'):'9a4cf0',('marea','gem'):'bfeee2',('marea','pearl'):'f6e6f6',('falx','under'):'22143f',('marea','under'):'2a1850',('rigel','gem'):'2a80ff',('vega','gem'):'2a80ff',('rigel','glit'):'2a4ca8',('vega','glit'):'2a4ca8',('rigel','night'):'101c54',('vega','night'):'101c54',('falx','dark'):'2a2438',('marea','dark'):'2a2438',('rigel','dark'):'1c2340',('vega','dark'):'1c2340'})
if who in('falx','marea','rigel','vega'): KIND['suit']='gloss'; KIND['metal']='gloss'
N_HORN={'ramor':240,'capra':300,'gogmog':240,'krix':220,'vespira':180,'ssar':260,'zsira':280}.get(who,120); N_GOLD={'falx':170,'marea':220,'rigel':170,'vega':150,'nocta':240,'capra':160,'idada':190,'gogmog':90,'volt':60,'nyx':60}.get(who,120)
N_SKIN={'vlad':950,'nocta':950,'volt':800,'nyx':800,'capra':1000,'ramor':900,'krix':1250,'vespira':1150,'ssar':1350,'zsira':1250,'gogmog':1900,'idada':1900,'falx':1200,'marea':1150,'rigel':850,'vega':850}[who]; N_REST={'falx':860,'marea':860,'rigel':900,'vega':900,'krix':800,'vespira':700,'ssar':650,'zsira':750,'volt':1350,'nyx':1350,'gogmog':420,'idada':520,'capra':620,'ramor':700,'vlad':640,'nocta':640}[who]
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
MOON=who in('falx','marea'); STAR=who in('rigel','vega'); NAME={'cape':'under','shirt':'collar','eye':'pearl'} if MOON else {'cape':'glit','shirt':'night','eye':'pearl','red':'none'} if STAR else {}
SK=[]; PT=[]; EX=[]
for r in REC:
    nm=r['n'].split('_')[-1] if r['n'].startswith(who+'_') else r['n']; nm=NAME.get(nm,nm)
    if nm=='none' or (nm=='glow' and (MOON or STAR)) or (STAR and nm in('pearl','gem')) or (MOON and nm=='collar'): continue
    if STAR and nm in('gold','glit'): nm='metal'; r['col']=np.ones((len(r['V']),3))*np.array(rgb('dce2f1')) # clean shapes lie on top (extra.py)
    if r['k']=='m':
        if r['n'][:2] in('w1','w2'): EX.append((r['n'],'wing',r['V'],r['F'],r['col'],0)); continue
        V=straight(r['V']); F=tri(r['F']); base='ring' if nm=='ring' else 'tooth' if nm=='fang' else 'metal' if nm=='brow' and who in('volt','nyx') else 'suit' if nm=='brow' else nm; col=r['col'].copy() if r['col'] is not None else np.ones((len(V),3))*np.array(rgb('e8dcc0'))
        if nm=='brow' and who in('krix','vespira'): continue # the feelers: made anew below
        if base=='ring': EX.append(('ring','metal',V,F,np.ones((len(V),3))*np.array(rgb('c48e34')),40)); continue
        if base=='fur': continue
        if base=='glow': col=np.ones((len(V),3))*np.array(rgb({'volt':'9ae4ff','nyx':'cc90ff'}.get(who,'ffb060')))
        tn=TINT.get((who,base)) or TINT.get(base)
        if tn: l=col.mean(1); l=np.clip(l/(np.median(l)+1e-6),.45,1.6); col=np.array(rgb(tn))*(.45+.55*l)[:,None]
        if r['cav'] is not None: col=col*(.40+.60*ss(.55,.98,r['cav']))[:,None]
        LIP.update(getattr(human,'LIPS',{}))
        if nm=='skin' and r['uv'] is not None and LIP:
            lp,ln=list(LIP.values())[0]; a=body.mask_at('lips',np.asarray(r['uv'])); b=body.mask_at('eyelids',np.asarray(r['uv'])); m=np.zeros(len(V)); m2=np.zeros(len(V)); k=np.zeros(len(V)); np.add.at(m,r['F'].ravel(),a.ravel()); np.add.at(m2,r['F'].ravel(),b.ravel()); np.add.at(k,r['F'].ravel(),1); m=ss(.25,.75,m/np.maximum(k,1))[:,None]; m2=ss(.2,.8,m2/np.maximum(k,1))[:,None]*max(ln,.35); col=col*(1-m2)+np.array([.012,.007,.010])*m2; col=col*(1-m)+lp*m; r['lab']=(m[:,0]>.5).astype(int)
        if who=='nocta' and base in('gold','gem'): F=F[V[F].mean(1)[:,1]<8.5] # the tiara: made anew below
        if base=='skin': SK.append((V,F,col,r.get('lab'))); continue
        if MOON and base=='gem': F=F[V[F].mean(1)[:,1]<7.2]
        if who=='marea' and base=='gold': q_=V[F].mean(1); F=F[~((q_[:,1]>6.05)&(q_[:,2]<.40))] # the edges of the collar: made anew (extra.py)
        if base in SMALL: F=F[V[F].mean(1)[:,1]>YMIN]; EX.append((r['n'],'glow' if base=='glow' else 'gloss' if base in('gem','tooth') else 'matte')+clean(V,F,col)+((24 if nm=='fang' else SMALL[base]),)) if len(F) else None; continue
        if base in('horn','gold'):
            if base=='gold' and who not in('ssar','krix','vespira'):
                cy=V[F].mean(1); hd=(cy[:,1]>(6.75 if who not in('zsira','ssar') else 7.2))
                if who in('vlad',): hd&=False
                if who in('nocta',): hd&=np.abs(cy[:,0])<1.15
            else: hd=np.ones(len(F),bool)&(base=='horn')
            if hd.sum()>60:
                if not MOON: a_=clean(V,F[hd],col); EX.append((r['n'],KIND[base])+a_+({'horn':N_HORN,'gold':N_GOLD}[base],))
                F=F[~hd]
            if len(F)<60: continue
            V,F,col=clean(V,F,col)
        PT.append((base,V,F,col))
    else:
        if nm in SKIPS or nm not in VOX: continue
        if nm=='crest': # flames: a row of bent spikes
            P=straight(r['P']); z=P[:,0,2]; q_=np.quantile(z,np.linspace(0,1,9)); VV=[]; CC=[]; FF=[]; g=np.array([[.45,.015,.01],[.90,.10,.01],[.98,.34,.03],[1.,.72,.18]])
            for j in range(8):
                S=P[(z>=q_[j])&(z<=q_[j+1])]; m=S[:,np.linspace(0,S.shape[1]-1,5).astype(int)].mean(0); m=m[0]+(m-m[0])*1.22; o=len(VV)
                for i in range(5):
                    t=i/4; d=m[min(i+1,4)]-m[max(i-1,0)]; d/=np.linalg.norm(d)+1e-9; u=np.array([1.,0,0]); v=np.cross(d,u); v/=np.linalg.norm(v)+1e-9; rr=(.15,.17,.12,.065,.006)[i]
                    for a in range(6): an=a/6*2*np.pi; VV.append(m[i]+u*np.cos(an)*rr*.8+v*np.sin(an)*rr*1.35); CC.append([np.interp(t,np.linspace(0,1,4),g[:,c_]) for c_ in range(3)])
                for i in range(4):
                    for a in range(6): p=o+i*6+a; q=o+i*6+(a+1)%6; FF+=[[p,q,q+6],[p,q+6,p+6]]
            VV=np.array(VV); FF=np.array(FF); FF=FF if vol(VV-VV.mean(0),FF)>0 else FF[:,::-1]; OUTP.append(('crest','matte',VV,FF,np.array(CC))); continue
        hh=VOX[nm]*(1.5 if nm=='brow' and who=='gogmog' else 1); P=r['P']; c=r['col']
        if nm=='hair' and who=='vlad':
            for q in REC:
                if q['n']=='silver': c=np.concatenate([np.ones((len(P),3))*np.array(rgb('1a1416')),np.ones((len(q['P']),3))*np.array(rgb('b8bac4'))]); P=np.concatenate([P,q['P']])
        if r['n'] not in BODY: P=straight(P)
        m=max(6,int(np.linalg.norm(np.diff(P[:200],axis=1),axis=2).sum(1).mean()/(hh*.6))); t=np.linspace(0,P.shape[1]-1,m); i=np.minimum(t.astype(int),P.shape[1]-2); f=(t-i)[None,:,None]; X=P[:,i]*(1-f)+P[:,i+1]*f; c=np.ones((len(P),3))*np.array(rgb('d6cce2' if who=='capra' else '1a1416')) if c is None else c; tt=np.linspace(0,1,m)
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
A=(V,F,col,lab if lab is not None else np.zeros(len(V),int)); V,F,col,lab=clean(*A); V,F,col,lab=weld(V,F,col,lab)
if who in('nocta','capra'): # under the parting the skin takes the colour of the hair
    hp=[p for p in PT if p[0]=='hair'][0]; d,i=cKDTree(hp[1]).query(V); k=np.maximum(ss(.24,.10,d)*ss(8.82,9.0,V[:,1]),ss(9.03,9.14,V[:,1]))[:,None]; col=col*(1-k)+hp[3][i]*.6*k
V0,c0=V,col
SKIN=[V,F,col,lab]
# ---- several parts as one closed surface: the distance to the nearest part
def points(V,F,col):
    Nn=nrm(V,F); X=[V]; C=[col]; NN=[Nn]; a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; sz=np.linalg.norm(np.cross(b-a,c-a),axis=1)
    for u in ((1/3,1/3),(.5,.5),(.5,0),(0,.5)): m=sz>(h*.9)**2; X.append((a+(b-a)*u[0]+(c-a)*u[1])[m]); n=np.cross(b-a,c-a)[m]; NN.append(n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)); C.append((col[F[:,0]]*(1-u[0]-u[1])+col[F[:,1]]*u[0]+col[F[:,2]]*u[1])[m])
    X,Nn,C=np.concatenate(X),np.concatenate(NN),np.concatenate(C); k=(X[:,1]>YMIN-.55)&((np.abs(X[:,0])<2.95)|(STAR and X[:,1]>5.2)); return X[k],Nn[k],C[k]
def union(parts,sig,clear):
    lo=np.array([min(p[1][:,i].min() for p in parts) for i in range(3)])-5*h; hi=np.array([max(p[1][:,i].max() for p in parts) for i in range(3)])+5*h; wd_=3.5 if STAR else 2.75; lo=np.maximum(lo,[-wd_,YMIN-.45,-2.4]); hi=np.minimum(hi,[wd_,12.,2.4]); N=((hi-lo)/h).astype(int)+1; best=np.full(N,.2,np.float32); PX=[]
    turn=None
    if MOON or STAR: a_=np.concatenate([p[1] for p in parts]); o_=np.cumsum([0]+[len(p[1]) for p in parts]); turn=vol(a_-a_.mean(0),np.concatenate([p[2]+o for p,o in zip(parts,o_)]))<0
    todo=list(parts)
    if STAR:
        for nm,V,F,col in parts: X,Nn,C=points(V,F[:,::-1] if turn else F,col); PX.append((X+Nn*.022,C) if len(X)>=20 else None)
        todo=[('all',a_,np.concatenate([p[2]+o for p,o in zip(parts,o_)]),np.concatenate([p[3] for p in parts]))]
    for nm,V,F,col in todo:
        if (vol(V-V.mean(0),F)<0 if turn is None else turn): F=F[:,::-1]
        X,Nn,C=points(V,F,col)
        if len(X)<20: PX.append(None); continue
        g=np.round((X-lo)/h).astype(int); g=g[((g>=0)&(g<N)).all(1)]; near=np.zeros(N,bool); near[g[:,0],g[:,1],g[:,2]]=True; near=binary_dilation(near,np.ones((3,3,3),bool),2); I=np.argwhere(near); Y=I*h+lo; d,i=cKDTree(X).query(Y,k=5,workers=2); s=((Y[:,None]-X[i])*Nn[i]).sum(2); w=((d[:,:1]+.004)/(d+.004))**5; sg=np.sign((s/(d+1e-5)*w).sum(1)); sg[sg==0]=1; pd=(s*w).sum(1)/w.sum(1); tg=np.sqrt(np.maximum(d[:,0]**2-s[:,0]**2,0)); u=np.clip((tg-.020)/.025,0,1); f=np.where(np.sign(pd)==sg,pd*(1-u)+sg*d[:,0]*u,sg*.002).astype(np.float32)
        fld=np.zeros(N,np.float32); fld[near]=f; far=~near; lb,nl=label(far); so=np.zeros(nl+1); edge=binary_dilation(near)&far; _e=np.argwhere(edge); q0=np.clip(_e[:,None]+OFF[None],0,N-1); nn_=near[q0[...,0],q0[...,1],q0[...,2]]; va=np.where(nn_,fld[q0[...,0],q0[...,1],q0[...,2]],0).sum(1); np.add.at(so,lb[edge],np.sign(va)); fld[far]=np.where(so[lb[far]]>=0,.2,-.2)
        if nm=='gold':
            core=distance_transform_edt(~(fld<-.030))*h; gx,gy,gz=np.meshgrid(*[np.arange(N[a_])*h+lo[a_] for a_ in range(3)],indexing='ij',sparse=True); thin=(core>.10)&(gz>.0)&(gy<{'vlad':5.35,'nocta':5.30,'capra':5.2,'idada':5.3,'zsira':5.2,'gogmog':4.9}.get(who,0.))&(np.abs(gx)<1.55); fld[thin]=np.maximum(fld[thin],.12)
        t=THICK.get(nm,0.) if nm!='all' else .022; best=np.minimum(best,fld-t)
        if nm!='all': PX.append((X+Nn*t,C))
    if STAR: gx,gy,_=np.meshgrid(*[np.arange(N[a_])*h+lo[a_] for a_ in range(3)],indexing='ij',sparse=True); best=np.maximum(best,np.clip(np.minimum(np.abs(gx)-2.62,5.55-gy),-.2,.12)).astype(np.float32) # the upper arm is made in the game
    # narrow gaps and hollows that cannot be reached from outside are filled
    best=gaussian_filter(np.clip(best,-.12,.12),sig); fl=int(round((YMIN-.02-lo[1])/h)); free=best>.055; free[:,:fl]=False; lb,_=label(free); reach=lb==lb[0,-1,0]; dist=distance_transform_edt(~reach)*h; best=np.minimum(best,(clear-dist).astype(np.float32)) if clear else best
    best[:,:1]=np.maximum(best[:,:1],.1); best[:1]=best[-1:]=.1; best[:,:,:1]=best[:,:,-1:]=.1; best[:,-1:]=.1; V,F,_,_=marching_cubes(best,0.); V=V*h+lo; F=F[:,::-1]
    if vol(V-V.mean(0),F)<0: F=F[:,::-1]
    AV=np.concatenate([p[0] for p in PX if p]); AL=np.concatenate([np.full(len(p[0]),q) for q,p in enumerate(PX) if p]); i=cKDTree(AV).query(V,workers=2)[1]; L=AL[i]
    # thin lines of another colour go, big shapes stay: the most common part around each point
    nb=cKDTree(V).query(V,k=22,workers=2)[1]
    for _ in range(2):
        cnt=np.zeros((len(V),len(parts)),np.float32)
        for j in range(22): np.add.at(cnt,(np.arange(len(V)),L[nb[:,j]]),1.)
        for q,p in enumerate(parts): cnt[:,q]*={'gold':1.12}.get(p[0],1.)
        L=cnt.argmax(1)
    FL=np.where((L[F[:,0]]==L[F[:,1]])|(L[F[:,0]]==L[F[:,2]]),L[F[:,0]],L[F[:,1]]); return V,F,L,FL,PX
def comps(V,F): return connected_components(coo_matrix((np.ones(len(F)*2),(np.concatenate([F[:,0],F[:,1]]),np.concatenate([F[:,1],F[:,2]]))),shape=(len(V),)*2),directed=False)[1]
area=lambda V,F:np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2
from scipy.sparse.csgraph import connected_components; from scipy.sparse import coo_matrix
FLOOR=(np.array([[-5,YMIN,-5],[5,YMIN,-5],[5,YMIN,5],[-5,YMIN,5.]]),np.array([[0,2,1],[0,3,2]]))
HAIR={'hair':300,'beard':90,'mane':330,'pelt':170,'shawl':280,'wreath':240,'crest':150,'braid':56,'goat':30,'ruff':220}; CLOTH=('cape','red')
if who=='idada': HAIR['hair']=360
A=[p for p in PT if p[0] in HAIR]; B=[p for p in PT if p[0] in CLOTH]; C_=[p for p in PT if p[0] not in HAIR and p[0] not in CLOTH]
if STAR: # one shell out of porcelain, gold and glitter
    m_=[p for p in C_ if p[0]=='metal']; o_=np.cumsum([0]+[len(p[1]) for p in m_]); C_=[('metal',np.concatenate([p[1] for p in m_]),np.concatenate([p[2]+o for p,o in zip(m_,o_)]),np.concatenate([p[3] for p in m_]))]+[p for p in C_ if p[0]!='metal']
FINE=[] # V, F, face labels, vertex weights, triangles, [(kind, name, points, colours) by label], how smooth
if B: V,F,L,FL,PX=union(B,.9,.062); FINE.append([lap(V,F,8),F,FL,L,{'zsira':430,'ssar':170}.get(who,480 if who in('vlad','nocta') else 120),B,PX,.6])
if C_: V,F,L,FL,PX=union(C_,.45 if not STAR else .95,.062 if not STAR else .105); FINE.append([smooth(V,F,6),F,FL,L,N_REST,C_,PX,.45])
for p in A: V,F,col=p[1:]; F=F if vol(V-V.mean(0),F)>0 else F[:,::-1]; FINE.append([lap(V,F,2),F,np.zeros(len(F),int),np.zeros(len(V),int),HAIR[p[0]],[p],[(V,col)],.6])
print('surfaces %.1fs'%(time.time()-T0),[len(f[1]) for f in FINE])
bv=bvh([(f[0],f[1]) for f in FINE]+[(SKIN[0],SKIN[1]),FLOOR]); LOW=[]
WL_={'metal':2.,'gold':2.,'suit':.8,'shirt':.6}
for V,F,FL,L,n,parts,PX,_ in FINE:
    k=V[F].mean(1)[:,1]>YMIN; F,FL=F[k],FL[k]; u=np.unique(F); r=-np.ones(len(V),int); r[u]=np.arange(len(u)); V,L=V[u],L[u]; F=r[F]
    v=seen(bv,V,nrm(V,F),10,3.0)>.10; v=cKDTree(V).query(V,k=8,workers=2)[1]; q=seen(bv,V,nrm(V,F),10,3.0)>.10; v=q[v].mean(1)>.4; k=v[F].sum(1)>=2; F,FL=F[k],FL[k]
    if len(F)<20: continue
    l=comps(V,F); ar=area(V,F); A_=np.bincount(l[F[:,0]],ar,minlength=l.max()+1); k=A_[l[F[:,0]]]>.05; F,FL=F[k],FL[k]; u=np.unique(F); r=-np.ones(len(V),int); r[u]=np.arange(len(u)); V,L=V[u],L[u]; F=r[F]
    W=np.array([WL_.get(p[0],1.) for p in parts])[L]*np.where(V[:,1]>7.0,1.5,1.)*np.where(V[:,2]>-.3,1.,.6)
    if who in('volt','nyx'): W=W*np.where((np.abs(V[:,0])>.62)&(V[:,1]>5.9)&(V[:,1]<7.9),4.,1.)
    V2,F2,L2=qem(V,F,FL,W,n); LOW.append((V2,F2,L2,parts,PX)); print('  ',parts[0][0],'seen',len(F),'->',len(F2),end=';')
print('low %.1fs'%(time.time()-T0))
V,F,col,lab=SKIN; v=seen(bv,V,nrm(V,F),10,2.0)>.10; k=v[F].sum(1)>=2; V,F,col,lab=clean(V,F[k],col,lab); V1=smooth(V,F,10 if who in('gogmog','idada') else 3) if who not in('volt','nyx') else V
fc=[straight(e['c'][None])[0] for e in EY]; W=np.ones(len(V)); mid=np.mean(fc,0)
if who in('gogmog','idada'): W+=4*np.max([np.exp(-(np.linalg.norm(V-c-np.array([0,-.3,.1]),axis=1)/.75)**4) for c in fc],0)
else: W+=6*np.exp(-(np.linalg.norm(V-np.array([0,mid[1]-.35,mid[2]+.1]),axis=1)/1.0)**4)
FL=(lab[F].sum(1)>=2).astype(int); V1,F1,L1=qem(V1,F,FL,W,N_SKIN)
bv=bvh([(f[0],f[1]) for f in LOW]+[(V1,F1)])
def put(name,kind,V,F,col,far=1.2): OUTP.append((name,kind,V,F,col*(.28+.72*ss(.15,.90,seen(bv,V,nrm(V,F),26,far)))[:,None]))
sh=(.28+.72*ss(.15,.90,seen(bv,V1,nrm(V1,F1),26,1.2)))[:,None]
for l in np.unique(L1): # lips apart, so that their edge is sharp
    f=F1[L1==l]; k=lab==l; VV,FF,ss_=clean(V1,f,sh); OUTP.append(('skin' if l==0 else 'lips','matte' if who not in('krix','vespira') else 'gloss',VV,FF,shade(V[k],col[k],VV)*ss_))
for V2,F2,L2,parts,PX in LOW:
    sh=(.28+.72*ss(.15,.90,seen(bv,V2,nrm(V2,F2),26,1.2)))[:,None]
    for l in np.unique(L2):
        nm=parts[l][0]; VV,FF,ss_=clean(V2,F2[L2==l],sh); kd=KIND.get(nm,'matte')
        if who in('krix','vespira') and kd=='metal' and nm!='gold': kd='gloss'
        OUTP.append((nm,kd,VV,FF,shade(PX[l][0],PX[l][1],VV)*ss_))
# ---- small things on top
def few(V,F,c,n,keep):
    "only the bigger pieces, and really few triangles"
    l=comps(V,F); A_=np.bincount(l[F[:,0]],area(V,F),minlength=l.max()+1); o=np.argsort(-A_)[:keep]; o=o[A_[o]>.04*A_.max()]; F=F[np.isin(l[F[:,0]],o)]; V,F,c=clean(V,F,c); V3,F3,_=qem(V,F,np.zeros(len(F),int),np.ones(len(V)),n); g=(area(V,F).sum()/n*2.0)**.5
    while len(F3)>1.3*n: i=np.unique(np.floor(V/g).astype(int),axis=0,return_inverse=True)[1].ravel(); nn=i.max()+1; w=np.bincount(i,minlength=nn)[:,None]; X=np.stack([np.bincount(i,V[:,a_],nn) for a_ in range(3)],1)/w; f=i[F]; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]; f=f[np.unique(np.sort(f,1),axis=0,return_index=True)[1]]; V3,F3=clean(X,f); g*=1.12
    return V3,F3,shade(V,c,V3)
for n,k,V,F,c,m in EX:
    if k in('wing','glow'): continue
    V,F,c=weld(V,F,c); nm=n.split('_')[-1]
    if len(F)<4: continue
    if vol(V-V.mean(0),F)<0: F=F[:,::-1]
    out=.034 if k=='glow' else .03 if nm=='gem' else .012 if 'brow' in n else .01 if nm=='gold' else 0.; V3,F3,c3=few(V+nrm(V,F)*out,F,c,m,{'gem':6,'pearl':3,'gold':8,'tooth':8,'lip':2,'mouth':2,'glow':6,'horn':9}.get(nm,4))
    if k=='glow': OUTP.append((n,k,V3,F3,c3))
    else: put(n,k,V3,F3,c3)
# ---- tiara: a band on the brow, nine thorns, a stone
if who=='nocta':
    sk=bvh([(SKIN[0],SKIN[1])]); VV=[]; FF=[]; CC=[]; g0,g1=np.array(rgb('7a4e18')),np.array(rgb('e8b65a')); xs=np.linspace(-.78,.78,13); zz=[]
    def onz(x,y): q=sk.ray_cast(Vector((x,y,5.)),Vector((0,0,-1.)),9.); return q[0][2] if q[0] is not None and q[0][2]>.2 else None
    yb=lambda x:8.80+.20*x*x
    for x in xs: z_=onz(x,yb(x)); zz.append(z_)
    for i in range(7,13):
        if zz[i] is None or zz[i]<zz[i-1]-.30: zz[i]=zz[i-1]-.20
    for i in range(5,-1,-1):
        if zz[i] is None or zz[i]<zz[i+1]-.30: zz[i]=zz[i+1]-.20
    for x,z_ in zip(xs,zz):
        for dy,dz,cc in((-.045,.0,g0),(0,.060,g1),(.045,.0,g0)): VV.append([x*(1+dz*.6),yb(x)+dy,z_+.02+dz]); CC.append(cc)
    for i in range(12):
        for j in range(2): a=i*3+j; FF+=[[a,a+3,a+4],[a,a+4,a+1]]
    for i in range(-4,5):
        x=i*.165; H_=(.66,.52,.42,.33,.25)[abs(i)]; z_=np.interp(x,xs,zz)+.045; r_=.050 if i else .062; o=len(VV); VV+=[[x-r_,yb(x),z_],[x,yb(x),z_+r_],[x+r_,yb(x),z_],[x,yb(x),z_-r_*.6],[x*1.06,yb(x)+H_,z_-.02]]; CC+=[g0,g1,g0,g0,g1*1.1]; FF+=[[o,o+1,o+4],[o+1,o+2,o+4],[o+2,o+3,o+4],[o+3,o,o+4]]
    z_=zz[6]+.07; o=len(VV); VV.append([0,8.83,z_+.05]); CC.append(g0)
    for a in range(8): VV.append([.135*np.cos(a*np.pi/4),8.83+.155*np.sin(a*np.pi/4),z_]); CC.append(g1)
    FF+=[[o,o+1+a,o+1+(a+1)%8] for a in range(8)]; VV=np.array(VV); put('tiara','metal',VV,np.array(FF),np.clip(np.array(CC),0,1))
    VV=[[0,8.83,z_+.13]]+[[.085*np.cos(a*np.pi/3),8.83+.105*np.sin(a*np.pi/3),z_+.045] for a in range(6)]; put('gem2','gloss',np.array(VV),np.array([[0,1+a,1+(a+1)%6] for a in range(6)]),np.array([[1.,.16,.16]]+[[.62,.01,.03]]*6))
# ---- feelers: two simple bent tubes
if who in('krix','vespira'):
    fv=who=='vespira'; S_=1.06 if fv else 1.22; hc=np.array([0,8.02,.30]) if fv else np.array([0,7.98,.28]); a1,m1,e1=(np.array(q) for q in(((.175,.44,.735),(.42,1.30,1.25),(1.16,1.72,.55)) if fv else ((.175,.44,.735),(.40,1.35,1.30),(1.00,1.92,.62)))); c0,c1=(rgb('7a5a34'),rgb('d8b878')) if fv else (rgb('4a100c'),rgb('b0301c'))
    for sd_ in(1,-1):
        VV=[]; CC=[]; FF=[]; n=11
        for i in range(n):
            t=i/(n-1); p=a1*(1-t)**2+m1*2*t*(1-t)+e1*t*t; dr=(m1-a1)*(1-t)+(e1-m1)*t; dr/=np.linalg.norm(dr); u=np.cross(dr,[0,0,1.]); u/=np.linalg.norm(u); v=np.cross(dr,u); r=.082*(1-t)+.026*t+(.02 if i%2 else 0)
            for j in range(5): a=j/5*2*np.pi; q=hc+S_*(p+(u*np.cos(a)+v*np.sin(a))*r); VV.append(q*np.array([sd_,1,1])); CC.append(np.array(c0)*(1-t)+np.array(c1)*t)
        for i in range(n-1):
            for j in range(5): a=i*5+j; b=i*5+(j+1)%5; FF+=[[a,b,b+5],[a,b+5,a+5]]
        VV=np.array(VV); FF=np.array(FF); FF=FF if vol(VV-VV.mean(0),FF)>0 else FF[:,::-1]; OUTP.append(('feeler','gloss',VV,FF,np.array(CC)))
# ---- lights of the cyborgs: simple bright shapes that lie on the armour
if who in('volt','nyx'):
    lamp=np.array(rgb('86d8ff' if who=='volt' else 'c07cff')); hot=np.array(rgb('e8faff' if who=='volt' else 'f6e8ff')); sd_=1 if who=='volt' else -1; GV=[]; GF=[]; GC=[]
    def onto(x,y,up=.045):
        q=bv.ray_cast(Vector((x,y,5.)),Vector((0,0,-1.)),9.); return np.array([x,y,(q[0][2] if q[0] is not None else 1.2)+up])
    def bar(x0,y0,x1,y1,w,n=4):
        d=np.array([x1-x0,y1-y0]); d/=np.linalg.norm(d); p=np.array([-d[1],d[0]]); o=len(GV)
        for i in range(n+1):
            t=i/n; m=np.array([x0+(x1-x0)*t,y0+(y1-y0)*t]); z=onto(*m)[2]
            for e,cc in((-1,lamp),(0,hot),(1,lamp)): q=m+p*w*e; GV.append(np.array([q[0],q[1],max(z,onto(q[0],q[1])[2])])); GC.append(cc)
        for i in range(n):
            for j in range(2): a=o+i*3+j; f=[[a,a+3,a+4],[a,a+4,a+1]]; GF.extend(f)
    def disc(x,y,z,r,cols,ax=(0,0,1.),n=12):
        ax=np.array(ax,float); ax/=np.linalg.norm(ax); u=np.cross([0,1.,0],ax); u/=np.linalg.norm(u); v=np.cross(ax,u); o=len(GV); GV.append(np.array([x,y,z])); GC.append(np.array(cols[0]))
        for q,cc in enumerate(cols[1:]):
            for i in range(n): a=i/n*2*np.pi; GV.append(np.array([x,y,z])+(u*np.cos(a)+v*np.sin(a))*r*(q+1)/(len(cols)-1)); GC.append(np.array(cc))
        for i in range(n): GF.append([o,o+1+i,o+1+(i+1)%n])
        for q in range(len(cols)-2):
            for i in range(n): a=o+1+q*n+i; b=o+1+q*n+(i+1)%n; GF.extend([[a,a+n,b+n],[a,b+n,b]])
    dk=lamp*.10; e=EY[0]['c']; disc(-e[0],e[1],onto(-e[0],e[1],.05)[2],.165,[hot,hot,lamp*.5,dk,lamp,dk],ax=(.16*sd_,0,1.),n=14); p=onto(0,8.80,.05); disc(0,8.80,p[2],.075,[hot,lamp],ax=(0,.35,1.),n=8)
    if who=='volt':
        for x in(-1,1): bar(x*.42,6.04,0,5.10,.055); bar(x*1.0,5.93,x*1.36,5.86,.045,2)
    else:
        for x in(-1,1): bar(x*.43,6.07,x*.24,5.80,.032,2); bar(x*.80,5.93,x*1.08,5.86,.045,2)
        bar(0,5.36,0,4.90,.030,3); o=len(GV); n=9; a0=np.linspace(np.radians(75),np.radians(338),n)
        for i in range(n):
            a=a0[i]; P_=np.array([.185*np.cos(a),5.66+.185*np.sin(a)]); c0=np.array([.085,5.71]); d=P_-c0; q=c0+d/np.linalg.norm(d)*min(.150,np.linalg.norm(d)); z=onto(0,5.66,.06)[2]; GV+= [np.array([*P_,z]),np.array([*q,z])]; GC+=[lamp,hot]
        for i in range(n-1): a=o+i*2; GF+=[[a,a+2,a+3],[a,a+3,a+1]]
    GV,GF,GC=np.array(GV),np.array(GF),np.array(GC); fn=np.cross(GV[GF[:,1]]-GV[GF[:,0]],GV[GF[:,2]]-GV[GF[:,0]])[:,2]; GF=np.where(fn[:,None]>0,GF,GF[:,::-1]); OUTP.append(('lights','glow',GV,GF,np.clip(GC,0,1)))
# ---- wings: an even net, with dark ribs
for n,k,V,F,c,m in EX:
    if k!='wing': continue
    G=V.reshape(420,200,3); K=c.reshape(420,200,3); iu=np.linspace(2,419,20).astype(int); iv=np.linspace(0,199,8).astype(int); X=G[np.ix_(iu,iv)].reshape(-1,3); C=np.stack([gaussian_filter(K[...,j],4)[np.ix_(iu,iv)] for j in range(3)],-1).reshape(-1,3); q=np.arange(160).reshape(20,8); f=np.stack([q[:-1,:-1],q[1:,:-1],q[1:,1:],q[:-1,1:]],-1).reshape(-1,4); OUTP.append((n,'wing',X,tri(f),np.clip(C*1.5,0,1)))
    VV=[]; FF=[]
    for j,wd in ((0,.034),(199,.034),(20,.024),(52,.024),(83,.028),(110,.036),(150,.024)):
        L_=G[np.linspace(2,419,13).astype(int),j]; nn=np.cross(G[200,150]-G[200,40],G[300,100]-G[100,100]); nn/=np.linalg.norm(nn); nn=nn if nn[2]>0 else -nn
        for side in(1,-1): # a flat strip, seen from both sides
            o=len(VV)
            for i in range(13): t=L_[min(i+1,12)]-L_[max(i-1,0)]; sd_=np.cross(t,nn); sd_/=np.linalg.norm(sd_)+1e-9; w=wd*(1-.65*i/12); VV+=[L_[i]+sd_*w+nn*.012*side,L_[i]-sd_*w+nn*.012*side]
            for i in range(12): p=o+i*2; f=[[p,p+1,p+3],[p,p+3,p+2]]; c_=np.cross(VV[p+1]-VV[p],VV[p+3]-VV[p]); f=f if (c_@nn)*side>0 else [q_[::-1] for q_ in f]; FF+=f
    VV=np.array(VV); FF=np.array(FF); OUTP.append((n+'_glow','gloss',VV,FF,np.ones((len(VV),3))*np.array(rgb('3a1440'))))
# ---- the thin and golden things of the moon and star people
if MOON or STAR: exec(compile(open('extra.py').read(),'extra.py','exec'))
# ---- eyes
for e in EY:
    c=straight(e['c'][None])[0]; R=e['R']; ir=e['ir']; rings=[0,ir*.38,ir*.45,ir*.86,ir*1.05,ir*1.5,1.45]; na=10; V=[]; C=[]; F=[]
    for q,th in enumerate(rings):
        cl=[(.004,.002,.002),(.004,.002,.002),np.clip(e['inner']*2.4+.05,0,1),np.clip(e['iris']*2.2+.02,0,1),e['sc']*.30,e['sc']*.45,e['sc']*.25][q]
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

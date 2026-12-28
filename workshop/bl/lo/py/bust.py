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
# ---- what a part looks like in the game: kind of surface, colour if the part has none of its own, share of the triangles
KIND={'skin':'matte','skin2':'matte','cape':'matte','red':'matte','shirt':'matte','dark':'matte','fur':'matte','hair':'gloss','horn':'gloss','brow':'gloss','suit':'metal','metal':'metal','gold':'metal','gem':'gloss','tooth':'gloss','mouth':'matte','lip':'gloss','glow':'glow'}
FIX={('vlad','cape'):'1b1522',('nocta','cape'):'1b1522',('vlad','red'):'b0101e',('nocta','red'):'b0101e',('vlad','suit'):'1c222e',('nocta','suit'):'1c222e',('vlad','dark'):'201a20',('nocta','dark'):'201a20',('ramor','dark'):'3a2822',('capra','dark'):'3a2822'}
N_TRI={'skin':1900,'skin2':300,'hair':900,'fur':0,'gold':900,'metal':620,'suit':620,'horn':420,'cape':320,'red':260,'shirt':300,'dark':300,'brow':160,'gem':110,'tooth':160,'mouth':80,'lip':90,'glow':160}
VOX={'hair':(.075,900),'silver':None,'beard':(.050,420),'brow':(.030,110),'mane':(.085,1000),'pelt':(.080,560),'shawl':(.085,800),'wreath':(.075,800),'braid':(.050,300),'crest':(.065,420),'goat':(.045,120),'ruff':(.080,620)}
SKIPS={'coat','coat2','velvet','velvet2','earfur','lash','goat2'}
YMIN=4.30
OUTP=[] # name, kind, V, F, col
def tri(F): F=np.asarray(F); return F if F.shape[1]==3 else np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]])
def clean(V,F,*A):
    u=np.unique(F); r=-np.ones(len(V),int); r[u]=np.arange(len(u)); return (V[u],r[F])+tuple(a[u] for a in A)
def dec(V,F,col,n):
    "fewer triangles; colours are taken from the nearest points of the fine shape"
    F=tri(F)
    if len(F)>n:
        me=bpy.data.meshes.new('d'); me.from_pydata(V.tolist(),[],F.tolist()); me.update(); o=bpy.data.objects.new('d',me); bpy.context.collection.objects.link(o); m=o.modifiers.new('w','WELD'); m.merge_threshold=.004; m=o.modifiers.new('x','DECIMATE'); m.ratio=n/len(F); m.use_collapse_triangulate=True; dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); q=e.to_mesh(); V2=np.zeros(len(q.vertices)*3); q.vertices.foreach_get('co',V2); q.calc_loop_triangles(); F2=np.zeros(len(q.loop_triangles)*3,int); q.loop_triangles.foreach_get('vertices',F2); e.to_mesh_clear(); bpy.data.objects.remove(o); V2=V2.reshape(-1,3); F2=F2.reshape(-1,3); k=(F2[:,0]!=F2[:,1])&(F2[:,1]!=F2[:,2])&(F2[:,0]!=F2[:,2]); F2=F2[k]
    else: V2,F2=V,F
    d,i=cKDTree(V).query(V2,k=min(5,len(V))); w=1/(d+.012); c=(col[i]*w[...,None]).sum(1)/w.sum(1)[:,None]; return clean(V2,F2,c)
def crop(V,F,name):
    c=V[F].mean(1); k=c[:,1]>YMIN
    if name in('skin','skin2','suit','shirt','cape0'): k&=~((np.abs(c[:,0])>1.72)&(c[:,1]<5.62))
    return F[k]
for r in REC:
    nm=r['n'].split('_')[-1] if r['n'].startswith(who+'_') else r['n']
    if r['k']=='m':
        V=r['V'] if r['n'][:2] in('w1','w2') else straight(r['V']); F=tri(r['F']); 
        if r['n'][:2] in('w1','w2'): V=V.copy(); OUTP.append((r['n'],'wing',V,F,np.clip(r['col']*1.25,0,1),420)); continue
        base='gold' if nm in('ring',) else 'tooth' if nm=='fang' else nm; col=r['col'].copy() if r['col'] is not None else np.ones((len(V),3))*np.array(rgb('e8dcc0'))
        if base=='fur': continue
        fx=FIX.get((who,base)); 
        if fx: col=np.ones_like(col)*np.array(rgb(fx)); 
        if r['cav'] is not None: col=col*(.45+.55*ss(.55,.98,r['cav']))[:,None]
        if nm=='skin' and r['uv'] is not None and LIP: # lips and lids of the human faces
            lp,ln=list(LIP.values())[0]; a=body.mask_at('lips',np.asarray(r['uv'])); b=body.mask_at('eyelids',np.asarray(r['uv'])); m=np.zeros(len(V)); m2=np.zeros(len(V)); k=np.zeros(len(V)); np.add.at(m,r['F'].ravel(),a.ravel()); np.add.at(m2,r['F'].ravel(),b.ravel()); np.add.at(k,r['F'].ravel(),1); m=ss(.25,.75,m/np.maximum(k,1))[:,None]; m2=ss(.2,.8,m2/np.maximum(k,1))[:,None]*max(ln,.35); col=col*(1-m2)+np.array([.012,.007,.010])*m2; col=col*(1-m)+lp*m
        F=crop(V,F,base)
        if not len(F): continue
        V,F,col=clean(V,F,col); n=N_TRI.get(base,200); 
        if nm=='ring': n=60
        if nm=='fang': n=24
        kd=KIND.get(base,'matte')
        if who in('krix','vespira') and base in('skin','suit','brow'): kd='gloss'
        if who in('ssar','zsira') and base=='skin': n=2300
        if who in('gogmog','idada') and base=='skin': n=3000; kd='gloss' if False else 'matte'
        if who in('krix','vespira') and base=='skin': n=2300
        if who=='ssar' and base=='cape': n=260
        if who=='zsira' and base=='cape': n=700
        if who in('volt','nyx') and base in('metal','suit','dark','brow'): n=900 if base=='metal' else 420
        OUTP.append((r['n'],kd,V,F,np.clip(col,0,1),n))
    else:
        if nm in SKIPS: continue
        if nm=='silver': continue
        vx=VOX.get(nm)
        if not vx: print('hair?',nm); continue
        h,n=vx; P=r['P']; 
        if nm=='brow' and who=='gogmog': h,n=.050,220
        if nm=='hair' and who=='vlad': # with the silver strands
            for q in REC:
                if q['n']=='silver': P=np.concatenate([P,q['P']]); r['col']=np.concatenate([np.ones((len(r['P']),3))*np.array(rgb('1a1416')),np.ones((len(q['P']),3))*np.array(rgb('b8bac4'))])
        if r['n'] not in BODY: P=straight(P)
        m=max(6,int(np.linalg.norm(np.diff(P[:200],axis=1),axis=2).sum(1).mean()/(h*.6))); t=np.linspace(0,P.shape[1]-1,m); i=np.minimum(t.astype(int),P.shape[1]-2); f=(t-i)[None,:,None]; X=P[:,i]*(1-f)+P[:,i+1]*f
        c=r['col']; c=np.ones((len(P),3))*np.array(rgb('1a1416')) if c is None else c; tt=np.linspace(0,1,m)
        if nm=='crest': g=np.array([[.30,.01,.01],[.85,.07,.01],[.95,.25,.02],[.98,.62,.12]]); cc=np.stack([np.interp(tt,np.linspace(0,1,4),g[:,j]) for j in range(3)],1)[None]*c[:,None]
        else: cc=c[:,None]*(.42+.58*ss(0,.7,tt))[None,:,None]
        X=X.reshape(-1,3); cc=np.broadcast_to(cc,(len(P),m,3)).reshape(-1,3); k=X[:,1]>YMIN-.2; X,cc=X[k],cc[k]; lo=X.min(0)-4*h; N=((X.max(0)+4*h-lo)/h).astype(int)+1; D,_=np.histogramdd((X-lo)/h,bins=N,range=[(0,a) for a in N]); D=gaussian_filter(np.minimum(D,np.quantile(D[D>0],.85)),.85); 
        from scipy.ndimage import map_coordinates; from skimage.measure import marching_cubes
        s=map_coordinates(D,((X-lo)/h-.5).T,order=1); lv=np.quantile(s,.14); V,F,_,_=marching_cubes(D,lv); V=(V+.5)*h+lo; F=F[:,::-1]
        from scipy.sparse.csgraph import connected_components; from scipy.sparse import coo_matrix
        nc,l=connected_components(coo_matrix((np.ones(len(F)*2),(np.concatenate([F[:,0],F[:,1]]),np.concatenate([F[:,1],F[:,2]]))),shape=(len(V),)*2),directed=False); sz=np.bincount(l); F=F[sz[l[F[:,0]]]>max(30,.02*len(V))]; F=crop(V,F,'fur'); V,F=clean(V,F)
        if len(F)<8: continue
        j=np.random.RandomState(1).permutation(len(X))[:60000]; d,i=cKDTree(X[j]).query(V,k=3); col=cc[j][i].mean(1); col=np.clip(col.mean(1,keepdims=True)*0+col*1.0,0,1); OUTP.append((r['n'],'gloss' if nm in('hair','braid','beard','brow') else 'matte',V,F,col,n))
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
OUTP=[(n,k,V,F if k=='wing' or vol(V-V.mean(0),F)>0 else F[:,::-1],c,m) for n,k,V,F,c,m in OUTP]
# what nobody can see goes: the inside of clothes, skin under armour
bv=bvh([(p[2],p[3]) for p in OUTP if p[1]!='wing']); Q=[]
for n,k,V,F,c,m in OUTP:
    if k=='wing': Q.append((n,k)+dec(V,F,c,m)); continue
    v=seen(bv,V,nrm(V,F),12,2.2)>.16; f=v[F].sum(1)>=2; 
    if f.sum()<6: continue
    V,F,c=clean(V,F[f],c); V2,F2,c2=dec(V,F,c,m)
    if len(F2)>1.35*m: # thin sheets: put points together on a grid
        h=.05
        while True:
            g=np.unique(np.floor(V/h).astype(int),axis=0,return_inverse=True)[1].ravel(); nn=g.max()+1; w=np.bincount(g,minlength=nn)[:,None]; V3=np.stack([np.bincount(g,V[:,i],nn) for i in range(3)],1)/w; c3=np.stack([np.bincount(g,c[:,i],nn) for i in range(3)],1)/w; F3=g[F]; F3=F3[(F3[:,0]!=F3[:,1])&(F3[:,1]!=F3[:,2])&(F3[:,0]!=F3[:,2])]; F3=F3[np.unique(np.sort(F3,1),axis=0,return_index=True)[1]]
            if len(F3)<=1.25*m: break
            h*=1.1
        V2,F2,c2=clean(V3,F3,c3)
    Q.append((n,k,V2,F2,c2))
OUTP=Q
# ---- eyes
for e in EY:
    c=straight(e['c'][None])[0]; R=e['R']; ir=e['ir']; rings=[0,ir*.38,ir*.45,ir*.86,ir*1.0,ir*1.08,ir*1.5,1.45]; na=12; V=[]; C=[]; F=[]
    for q,th in enumerate(rings):
        cl=[(.004,.002,.002),(.004,.002,.002),e['inner'],e['iris'],e['iris']*.25,e['sc']*.45,e['sc']*.5,e['sc']*.25][q]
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
# ---- soft shadows into the colours
bv=bvh([(p[2],p[3]) for p in OUTP if p[1]!='wing']); FIN=[]
for n,k,V,F,c in OUTP:
    if k!='wing' and n!='eye' and k!='glow': c=c*(.28+.72*ss(.15,.90,seen(bv,V,nrm(V,F),26,1.2)))[:,None]
    FIN.append((n,k,V,F,c))
tot=sum(len(p[3]) for p in FIN); print(who,'triangles',tot,' '.join('%s:%d'%(p[0].replace(who+'_',''),len(p[3])) for p in FIN),'%.1fs'%(time.time()-T0))
os.makedirs('../out',exist_ok=True); np.savez_compressed('../out/'+who+'.npz',n=len(FIN),**{f'{a}{i}':x for i,p in enumerate(FIN) for a,x in (('k',p[1]),('m',p[0]),('V',p[2].astype(np.float32)),('F',p[3].astype(np.int32)),('C',np.clip(p[4],0,1).astype(np.float32)))})

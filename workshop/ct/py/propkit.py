# street things as light shapes with real edges: every face takes one of the tiling pictures of the city, the shade is in the corners
# out: ct/prop/<name>.npz  nP nN nU nA nC nS nI  fP ...  (S: layer number in LAYN, bits 1 no relief, 2 takes the colour of the place, 4 shiny)
import sys,os,math,numpy as np; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ct/'; sys.path.insert(0,S+'py')
from kit import *
import bpy
from mathutils.bvhtree import BVHTree; from mathutils import Vector
OUT=S+'prop/'; os.makedirs(OUT,exist_ok=True)
LAYN=['rust','white','stone','stoneD','wood','concrete','dirt','slate','canvas','bark','grass','wall0','wall3','cobble','roof','stained','neon0','posters','wall5','wall1','wall2','shutter']
def hx(h): h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return [v/12.92 if v<.04045 else ((v+.055)/1.055)**2.4 for v in c]
# material: layer, colour, metres of one picture, bits
M={'iron':('rust','#5a5961',2,0),'irond':('rust','#34333a',2,0),'steel':('rust','#a9adb4',2,0),'tint':('rust','#ffffff',2,2),'tintw':('white','#ffffff',3,2),'white':('white','#ffffff',3,0),'dark':('white','#0c0a0e',3,1),'rubber':('white','#17171a',3,1),'gold':('rust','#d9a648',2,4),'brass':('rust','#b98f4a',2,4),'bronze':('rust','#6f9a86',2,0),'bronzed':('rust','#50665a',2,0),
   'stone':('stone','#ffffff',3,2),'stoneD':('stoneD','#ffffff',3,2),'stat':('concrete','#ffffff',2.2,2),'stonep':('stone','#ffffff',3,0),'stoneDp':('stoneD','#ffffff',3,0),'wood':('wood','#ffffff',2,0),'woodd':('wood','#7d6656',2,0),'woodv':('wood','#ffffff',2,8),'woodvd':('wood','#7d6656',2,8),'char':('wood','#2a211d',2,0),'conc':('concrete','#ffffff',3,0),'dirt':('dirt','#ffffff',4,0),'grass':('grass','#ffffff',4,0),'slate':('slate','#ffffff',3,0),'slatev':('slate','#b9a9c9',3,0),
   'canvas':('canvas','#ffffff',2,0),'canvast':('canvas','#ffffff',2,2),'brick':('wall0','#ffffff',(3,3.2),2),'brickd':('wall3','#ffffff',(3,3.2),2),'water':('white','#2a0608',3,4),'glow':('white','#ffffff',3,3),'glowt':('white','#ffffff',3,3),'bag':('white','#ffffff',3,6),'glasst':('white','#ffffff',3,7),'glassd':('white','#1a2028',3,5),'card':('white','#b48a5a',3,0),'roofg':('roof','#ffffff',3,0),'copper':('rust','#7fb09a',2,0),'red':('rust','#c23a34',2,0),'cream':('white','#d9cfb4',3,0),'gothic':('wall5','#ffffff',(3,3.2),0),'palace':('wall1','#ffffff',(3,3.2),0)}
rng=np.random.default_rng(5); q_=rng.normal(size=(48,3)); q_/=np.linalg.norm(q_,axis=1,keepdims=True); DIRS=q_
def bvh(k,ground=None,extra=()):
    V=[];F=[]
    for p in k.P: b=len(V); V.extend(p['V'].tolist()); F.extend([[i+b for i in f] for f in p['F']])
    if ground is not None: b=len(V); V+=[[-60,ground,-60],[60,ground,-60],[60,ground,60],[-60,ground,60]]; F.append([b,b+1,b+2,b+3])
    return BVHTree.FromPolygons(V,F)
def emit(k,ground=0.,R=1.1,crease=42.,ao=1.,off=(0,0)):
    T=bvh(k,ground); P=[];N=[];U=[];A=[];C=[];SS=[];I=[]; cc=math.cos(math.radians(crease))
    for p in k.P:
        V=p['V']; F=p['F']; lay,col,tile,bits=M[p['mat']]; c=np.array(hx(p['col'] or col)); tu,tv=(tile if isinstance(tile,tuple) else (tile,tile)); key=np.round(V*2000).astype(int); ids={}; vid=[ids.setdefault(tuple(q),len(ids)) for q in key]; nf=[]; 
        for f in F: q=normal(V,f); nf.append((unit(q),np.linalg.norm(q)))
        adj={}
        for i,f in enumerate(F):
            for v in f: adj.setdefault(vid[v],[]).append(i)
        for i,f in enumerate(F):
            n,ar=nf[i]
            if ar<1e-9: continue
            b=len(P); Q=V[f]
            if abs(n[1])>=.7: u,v=Q[:,0],-Q[:,2]*np.sign(n[1])
            elif abs(n[2])>=abs(n[0]): u,v=Q[:,0]*np.sign(n[2]),Q[:,1]
            else: u,v=-Q[:,2]*np.sign(n[0]),Q[:,1]
            u=u/tu+off[0]+.31*p['id']; v=v/tv+off[1]+(.17*p['id'] if lay not in('wall0','wall3','wall5','wall1','wall2') else 0)
            if bits&8: u,v=v,u
            u=u-math.floor(u.min()); v=v-math.floor(v.min()); big=max(u.max(),v.max())
            if big>7.9: u=u*7.9/big; v=v*7.9/big
            if p.get('uv') is not None: u=np.array([p['uv'][i_][0] for i_ in f]); v=np.array([p['uv'][i_][1] for i_ in f])
            for j,vi in enumerate(f):
                m=sum((nf[a][0]*nf[a][1] for a in adj[vid[vi]] if nf[a][0]@n>cc),np.zeros(3)) if p['smooth'] or True else n; m=unit(m) if np.linalg.norm(m)>1e-9 else n; o=V[vi]+(Q.mean(0)-V[vi])*.06+n*.012; hit=w=0.
                for d in DIRS:
                    if d@n<0: d=-d
                    q=d@n; w+=q; r=T.ray_cast(Vector(o),Vector(d),R)
                    if r[0] is not None: hit+=q*(1-r[3]/R)**.6
                a=1-ao*(1-max(.10,1-hit/w)**.9) if not bits&3==3 else 1.
                P.append(V[vi]); N.append(m); U.append((u[j],v[j])); A.append(a); C.append((*c,p.get('glow',1. if p['mat']=='glow' else 0.))); SS.append((LAYN.index(lay),bits&7))
            L=len(f)
            if L==3: I+=[b,b+1,b+2]
            elif L==4: I+=[b,b+1,b+2,b,b+2,b+3]
            else: ax=int(np.argmax(np.abs(n))); ot=[z for z in range(3) if z!=ax]; E=ear(Q[:,ot]); s=np.sign(sum(normal(Q,e)@n for e in E)); I+=[b+z for e in E for z in (e if s>0 else e[::-1])]
    P,N,U,A,C,SS=map(np.array,(P,N,U,A,C,SS)); W=np.c_[np.round(P*2000),np.round(N*100),np.round(U*8191),np.round(A*255),np.round(C*255),SS].astype(np.int64); X,first,inv=np.unique(W,axis=0,return_index=True,return_inverse=True); I=np.asarray(inv).ravel()[np.array(I)].reshape(-1,3); I=I[(I[:,0]!=I[:,1])&(I[:,1]!=I[:,2])&(I[:,0]!=I[:,2])]; return dict(P=P[first],N=N[first],U=U[first],A=A[first],C=C[first],S=SS[first],I=I.ravel())
class KK(K): # one description, two levels: near (hi of the numbers) and far
    def __init__(s,far): super().__init__(False); s.far=far
    def n(s,hi,lo): return lo
    def add(s,mat,V,F,glow=None,**k):
        super().add(mat,V,F,**k)
        if glow is not None: s.P[-1]['glow']=glow
    def pick(s,near,far): return far if s.far else near
    def move(s,n,d):
        for p in s.P[n:]: p['V']=p['V']+np.asarray(d,float)
    def scale(s,n,f,c=(0,0,0)):
        for p in s.P[n:]: p['V']=(p['V']-c)*np.asarray(f,float)+c
    def warp(s,n,f):
        for p in s.P[n:]: p['V']=np.array([f(*v) for v in p['V']])
    def bbox(s,x0,x1,y0,y1,z0,z1,mat,b=.01,skipb=True,**k): # a box with cut edges
        if s.far or b<=0: return s.cube(x0,x1,y0,y1,z0,z1,mat,skipb,**k)
        V=[];F=[]; X=(x0,x1);Y=(y0,y1);Z=(z0,z1); idx={}
        def v(i,j,l,ax): # corner i,j,l moved in along the two axes that are not 'ax'
            key=(i,j,l,ax)
            if key not in idx: q=[X[i],Y[j],Z[l]]; sg=[(1 if a==0 else -1)*b for a in(i,j,l)]; q=[q[a]+(0 if a==ax else sg[a]) for a in range(3)]; idx[key]=len(V); V.append(q)
            return idx[key]
        for ax in range(3):
            for sd in(0,1):
                if skipb and ax==1 and sd==0: continue
                o=[a for a in range(3) if a!=ax]; c=[]
                for a,bb in((0,0),(1,0),(1,1),(0,1)): t=[0,0,0]; t[ax]=sd; t[o[0]]=a; t[o[1]]=bb; c.append(v(*t,ax))
                F.append(c)
        for ax in range(3): # edges along ax
            o=[a for a in range(3) if a!=ax]
            for a in(0,1):
                for bb in(0,1):
                    if skipb and ((o[0]==1 and a==0) or (o[1]==1 and bb==0)): continue
                    t0=[0,0,0]; t0[o[0]]=a; t0[o[1]]=bb; t1=list(t0); t1[ax]=1; F.append([v(*t0,o[0]),v(*t1,o[0]),v(*t1,o[1]),v(*t0,o[1])])
        for i in(0,1):
            for j in((1,) if skipb else (0,1)):
                for l in(0,1): F.append([v(i,j,l,0),v(i,j,l,1),v(i,j,l,2)])
        V=np.array(V); c=np.array([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]); F=[f if normal(V,f)@(V[f].mean(0)-c)>0 else f[::-1] for f in F]; s.add(mat,V,F,**k)
    def cube(s,x0,x1,y0,y1,z0,z1,mat,skipb=True,**k):
        V=[(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1),(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)]; F=[[0,1,2,3],[1,5,6,2],[5,4,7,6],[4,0,3,7],[3,2,6,7]]+([] if skipb else [[4,5,1,0]]); s.add(mat,V,F,**k)
    def quad(s,a,b,c,d,mat,both=False,**k): s.add(mat,[a,b,c,d],[[0,1,2,3]]+([[3,2,1,0]] if both else []),**k)
def rock(k,seed,mat,n=12,sx=1.,sy=1.,sz=1.,flat=0.,**kw):
    from scipy.spatial import ConvexHull
    r=np.random.default_rng(seed); P=r.normal(size=(n,3)); P/=np.linalg.norm(P,axis=1,keepdims=True); P=np.sign(P)*np.abs(P)**(1-flat); P*=r.uniform(.8,1.,(n,1)); P*=np.array([sx,sy,sz])*.62; H=ConvexHull(P); F=[]
    for s in H.simplices: F.append(list(s) if normal(P,s)@P[s].mean(0)>0 else list(s)[::-1])
    k.add(mat,P,F,**kw)
PARTS_={}
def part(R=1.1,ground=0.,ao=1.,far=True,near=True,crease=42.,mid=None):
    def d(f): PARTS_[f.__name__]=(f,dict(R=R,ground=ground,ao=ao,crease=crease),far,near,mid); return f
    return d
def build(names):
    for n in names:
        f,o,far,near,mid=PARTS_[n]; D={}; t=[]
        for lod,on in((0,near),(1,far)):
            if not on: t.append(0); continue
            k=KK(lod==1); f(k); E=emit(k,**o); t.append(len(E['I'])//3); D.update({'nf'[lod]+a:b for a,b in E.items()})
        P=np.concatenate([D[a] for a in('nP','fP') if a in D]); D['size']=np.array([P[:,0].max()-P[:,0].min(),max(.1,P[:,1].max())]); D['mid']=0. if mid is None else mid; D['ext']=np.abs(P).max(); np.savez(OUT+n+'.npz',**D); print(n,t[0],'|',t[1],flush=True)

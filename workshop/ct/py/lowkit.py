# the light copies of the kit for the game: near (real depth) and far (almost flat)
# out: ct/low/<name>.npz with near/far: P (m), N (int8 frame), UV (0..1 inside the picture of the part, v up), A (shade), F (1 = side face), I
import sys,math,numpy as np; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ct/'; sys.path.insert(0,S+'py')
from kit import *; from kit2 import *
import bpy
from mathutils.bvhtree import BVHTree; from mathutils import Vector
OUT=S+'low/'
rng=np.random.default_rng(5); q=rng.normal(size=(64,3)); q/=np.linalg.norm(q,axis=1,keepdims=True); DIRS=q
def polys(k):
    for p in k.P:
        zf=p['V'][:,2].max(); lo=p['V'].min(0); hi=p['V'].max(0); hole=p['mat'].endswith('r') or (p.get('hole'))
        for f in p['F']: yield p,p['V'][f],zf,lo,hi
def ao_bvh(k,cp):
    V=[];F=[]
    for p in k.P:
        for dx,dy in cp:
            b=len(V); V.extend((p['V']+[dx,dy,0]).tolist()); F.extend([[i+b for i in f] for f in p['F']])
    return BVHTree.FromPolygons(V,F)
def near(k,W,H,cp,ry=0.,wallback=True):
    T=ao_bvh(k,cp); out=dict(P=[],N=[],UV=[],A=[],F=[],I=[]); m=.012
    for p,P,zf,lo,hi in polys(k):
        n=unit(normal(P,range(len(P)))); c=P.mean(0); front=n[2]>.35 or p['mat']=='glass'; b=len(out['P'])
        for v in P:
            if front: uv=v[:2]; a=1.
            else:
                nn=unit([n[0],n[1],0]); uv=v[:2]-nn[:2]*(zf-v[2])*1.
                if not p.get('hole'): uv=np.clip(uv,np.minimum(lo[:2]+m,(lo+hi)[:2]/2),np.maximum(hi[:2]-m,(lo+hi)[:2]/2))
                o=v+(c-v)*.08+n*.012; hit=0.; w=0.
                for d in DIRS:
                    if d@n<0: d=-d
                    q=d@n; w+=q
                    if d[2]<0 and wallback and (o[2]+d[2]*2.5<0) and False: hit+=q; continue
                    r=T.ray_cast(Vector(o),Vector(d),1.6)
                    if r[0] is not None: hit+=q*(1-r[3]/1.6)**.6
                a=max(.10,1-hit/w)**.9
            uv=np.array([uv[0]/W,(uv[1]-ry)/H]); uv=np.clip(uv,.001,.999); out['P'].append(v); out['N'].append((0,0,1) if front else n); out['UV'].append(uv); out['A'].append(a); out['F'].append(0 if front else 1)
        if len(P)==3: out['I']+=[b,b+1,b+2]
        else:
            L=[list(range(len(P)))] if len(P)==4 else None
            if L: out['I']+=[b,b+1,b+2,b,b+2,b+3]
            else:
                ax=int(np.argmax(np.abs(n))); ot=[i for i in range(3) if i!=ax]; q2=P[:,ot]; E=ear(q2); s=np.sign(sum(normal(P,e)@n for e in E)); out['I']+=[b+i for e in E for i in (e if s>0 else e[::-1])]
    return weld(out)
def weld(o):
    A=np.c_[np.round(np.array(o['P'])*4000),np.round(np.array(o['N'])*127),np.round(np.array(o['UV'])*65535),np.round(np.array(o['A'])*255),np.array(o['F'])].astype(np.int64); U,inv=np.unique(A,axis=0,return_inverse=True); I=np.asarray(inv).ravel()[np.array(o['I'])].reshape(-1,3); I=I[(I[:,0]!=I[:,1])&(I[:,1]!=I[:,2])&(I[:,0]!=I[:,2])]; return dict(P=U[:,:3]/4000.,N=U[:,3:6]/127.,UV=U[:,6:8]/65535.,A=U[:,8]/255.,F=U[:,9],I=I.ravel())
def far(prof,W,H,ry=0.,x0=0.,x1=None,sides=False):
    "prof: (y,z) from below; every step is one quad over the whole width"
    x1=W if x1 is None else x1; o=dict(P=[],N=[],UV=[],A=[],F=[],I=[])
    def quad(P,n,uv,a,f): b=len(o['P']); o['P']+=P; o['N']+=[n]*4; o['UV']+=uv; o['A']+=a; o['F']+=[f]*4; o['I']+=[b,b+1,b+2,b,b+2,b+3]
    for (y0,z0),(y1,z1) in zip(prof,prof[1:]):
        n=unit([0,-(z1-z0),(y1-y0)]); up=n[1]>.8 and n[2]<.4; f=0 if n[2]>.35 else 1; v0,v1=(y0,y1) if not up else (y0-.03,y0-.10); quad([(x0,y0,z0),(x1,y0,z0),(x1,y1,z1),(x0,y1,z1)],(0,0,1) if not f else tuple(n),[(x0/W,(v0-ry)/H),(x1/W,(v0-ry)/H),(x1/W,(v1-ry)/H),(x0/W,(v1-ry)/H)],[1.]*4 if not f else [.8]*4,f)
    if sides:
        z=max(p[1] for p in prof); ya,yb=prof[0][0],prof[-1][0]
        for x,s in ((x0,-1),(x1,1)): P=[(x,ya,0),(x,ya,z),(x,yb,z),(x,yb,0)]; P=P if s<0 else P[::-1]; u=(x+(.03 if s<0 else -.03))/W; quad(P,(s,0,0),[(u,(p[1]-ry)/H) for p in P],[.75]*4,1)
    o['UV']=np.clip(np.array(o['UV']),.001,.999).tolist(); return weld(o)
SIDE=[(-3,0),(0,0),(3,0)]; ALL=[(i*3,j*3.2) for i in(-1,0,1) for j in(-1,0,1)]
def mark(k):
    for p in k.P:
        if p['mat'].endswith('r') and p['mat'] in('b0r','b3r'): p['hole']=1
    return k
def parts():
    for i in range(6):
        for w in (True,False): k=K(False); STY[i](k,w); yield ('win' if w else 'wall')+str(i),mark(k),3.,3.2,ALL,0.,far([(0,0),(3.2,0)],3.,3.2)
    k=K(False); tower(k); yield 'tower',k,3.,3.2,ALL,0.,far([(0,0),(3.2,0)],3.,3.2)
    for n in SHOP: k=K(False); shop(k,n); yield n,k,3.,3.66,SIDE,0.,far([(0,.04),(3.38,.04),(3.60,.34),(3.66,0)],3.,3.66)
    k=K(False); shutter(k,'shutter'); yield 'shutter',k,3.,3.66,SIDE,0.,far([(0,.0),(3.02,.0),(3.62,.16),(3.66,0)],3.,3.66)
    FP=[[(0,.02),(.78,.30),(.78,-.25),(.36,-.25)],[(0,.02),(.78,.40),(.78,-.25),(.36,-.25)],[(0,.02),(.70,.50),(.78,-.25),(.36,-.25)],[(0,.02),(.78,.22),(.78,-.25),(.36,-.25)],[(0,.04),(.42,.52),(.78,-.25),(.36,-.25)],[(0,.02),(.78,.12),(.78,-.25),(.36,-.25)]]
    for i in range(6): k=K(False); EDGE_[i](k); yield 'edge%d'%i,k,3.,.78,SIDE,0.,far(FP[i],3.,.78)
    for n in 'GD': k=K(False); plinth(k); yield 'plinth'+n,k,3.,.62,SIDE,0.,far([(0,.09),(.62,.04)],3.,.62)
    for n,f,w,h,z in (('door0',door0,1.9,3.3,.17),('door1',door1,1.9,3.3,.17),('door2',door2,1.2,2.45,.05),('grate',grate,1.2,1.05,.05),('acbox',acbox,.86,.60,.40),('ebox',ebox,.5,.8,.16),('vent',vent,.62,.62,.05)): k=K(False); f(k); yield n,k,w,h,[(0,0)],0.,far([(0,z),(h,z)],w,h,sides=z>.1)
if __name__=='__main__':
    import os; os.makedirs(OUT,exist_ok=True); only=sys.argv[1:]
    for n,k,W,H,cp,ry,F in parts():
        if only and n not in only: continue
        N=near(k,W,H,cp,ry); np.savez(OUT+n+'.npz',**{'n'+a:b for a,b in N.items()},**{'f'+a:b for a,b in F.items()},size=np.array([W,H])); print(n,len(N['I'])//3,len(N['P']),'|',len(F['I'])//3,flush=True)

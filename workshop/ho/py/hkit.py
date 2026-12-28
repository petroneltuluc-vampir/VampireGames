# the kit for the rooms: every part keeps its own picture places, so that grain and pattern follow a turned piece of furniture
import sys,os,math,numpy as np; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; sys.path[:0]=[S+'ct/py',S+'ho/py']
from kit import *; from propkit import KK
import shapely; from shapely.geometry import box as sbox,Polygon,MultiPolygon; from shapely.ops import unary_union
LAY=['papA','papB','papC','papD','plast','ceil','socle','oil','tilew','parq','plank','cement','tilef','runner','rug','wood','fabric','button','metal','stone','brickh','doors','night','pics1','pics2','bits','bits2']
SIZE=dict(papA=(1.3,1.3),papB=(1.4,1.4),papC=(1.2,1.2),papD=(1.3,1.3),plast=(2.4,2.4),ceil=(3,3),socle=(1.2,1.15),oil=(1.6,1.5),tilew=(1.2,1.2),parq=(1,1),plank=(2,1.6),cement=(1.2,1.2),tilef=(1.2,1.2),runner=(1.7,1.7),rug=(3,2),wood=(1.2,1.2),fabric=(.7,.7),button=(.9,.9),metal=(1.2,1.2),stone=(1.6,1.6),brickh=(1.25,1.25),doors=(2.1,2.2),night=(4,6))
def lin(h): h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return np.array([v/12.92 if v<.04045 else ((v+.055)/1.055)**2.4 for v in c])
FLAT,GLOW,WET,TURN=1,2,4,128 # bits: plain colour, gives light, varnished; TURN only here: grain upright
W_=lin('#ffffff')
MAT={ # name: picture, tint, bits
 'wood':('wood',(1,1,1),0),'woodv':('wood',(1,1,1),TURN),'woodd':('wood',(.52,.50,.50),0),'wooddv':('wood',(.52,.50,.50),TURN),'woodl':('wood',(1.7,1.75,1.75),0),'woodlv':('wood',(1.7,1.75,1.75),TURN),'cream':('wood',(2.9,3.6,4.2),0),'creamv':('wood',(2.9,3.6,4.2),TURN),'woodg':('wood',(.75,1.35,1.55),TURN),
 'fab':('fabric',(1,1,1),0),'btn':('button',(1,1,1),0),'iron':('metal',(.13,.13,.15),0),'steel':('metal',(.85,.87,.90),0),'brass':('metal',(1.15,.72,.26),WET),'enam':('metal',(1.35,1.32,1.22),WET),'porc':('metal',(1.4,1.38,1.30),WET),'copper':('metal',(1.05,.50,.30),0),
 'stone':('stone',(1,1,1),0),'stoned':('stone',(.55,.55,.60),0),'brick':('brickh',(1,1,1),0),'plast':('plast',(1,1,1),0),'ceil':('ceil',(1,1,1),0),'dark':('fabric',(.012,.010,.014),FLAT),'glow':('fabric',(1,1,1),FLAT|GLOW),'wax':('fabric',(.80,.70,.50),FLAT),'plain':('fabric',(1,1,1),FLAT),
 'paper':('fabric',(.55,.48,.36),FLAT),'glassg':('fabric',(.05,.10,.06),FLAT|WET),'glassb':('fabric',(.10,.05,.02),FLAT|WET),'red':('fabric',(.30,.01,.02),FLAT|WET)}
for n in('papA','papB','papC','papD','socle','oil','tilew','parq','plank','cement','tilef','runner','rug','doors','night'): MAT[n]=(n,(1,1,1),0)
class HK(KK):
    def __init__(s): super().__init__(False); s.room='c'; s.blend=[]; s.lights=[]; s.solid=[]; s.flames=[]; s.items={}; s.rng=np.random.default_rng(7); s.dens=1.
    def add(s,mat,V,F,col=None,glow=0.,uv=None,smooth=False,front=False,crease=42.,bits=None,**k):
        lay,t,b=MAT[mat]; t=np.array(t,float); t=(np.array(lin(col) if isinstance(col,str) else col,float)*(1.65 if lay in('fabric','button','metal') and not b&FLAT else 1.) if col is not None else t); V=np.asarray(V,float); s.seed+=1; b=b if bits is None else bits
        if uv is None:
            w,h=SIZE[lay]; o1,o2=((s.seed*.37)%1,(s.seed*.61)%1) if lay in('wood','fabric','metal','stone','plast','ceil') else (0,0); UV=[]
            for f in F:
                n=normal(V,f); Q=V[f]; a=np.abs(n)
                if a[1]>=a[0] and a[1]>=a[2]: u,v=Q[:,0],-Q[:,2]*np.sign(n[1])
                elif a[2]>=a[0]: u,v=Q[:,0]*np.sign(n[2]),Q[:,1]
                else: u,v=-Q[:,2]*np.sign(n[0]),Q[:,1]
                if b&TURN: u,v=v,u
                elif lay=='wood' and a[1]<max(a[0],a[2]) and False: pass
                UV.append(np.stack([u/w+o1,v/h+o2],1))
        elif callable(uv): UV=[np.array([uv(V[i]) for i in f],float) for f in F]
        else: U=np.asarray(uv,float); UV=[U[list(f)] for f in F]
        s.P.append(dict(mat=mat,lay=LAY.index(lay),t=t,b=b&127,V=V,F=[list(f) for f in F],UV=UV,glow=glow,crease=crease,id=s.seed,room=s.room,dens=s.dens,col=col,smooth=smooth,uv=None,front=front))
    def light(s,x,y,z,col,w,r=.05,kind='p',**k): s.lights.append(dict(p=(x,y,z),c=[float(q) for q in(lin(col) if isinstance(col,str) else col)],w=w,r=r,k=kind,room=s.room,n0=len(s.P),**k))
    def flame(s,x,y,z,h=.09): s.flames.append([x,y,z,h,s.room])
    # ---- one piece of furniture: built round (0,0) looking to +z, then turned and set down
    def put(s,f,x,z,ry=0.,*a,y=0.,rx=0.,rz=0.,hit=True,**k):
        n=len(s.P); l0=len(s.lights); f0=len(s.flames); B=f(s,*a,**k) or []; c,q=math.cos(ry),math.sin(ry)
        if rx or rz: s.spin(n,np.zeros(3),rz=rz,rx=rx)
        s.spin(n,np.zeros(3),ry=ry); s.move(n,(x,y,z)); R=lambda px,pz:(pz*q+px*c+x,pz*c-px*q+z)
        for L in s.lights[l0:]: px,py,pz=L['p']; L['p']=(R(px,pz)[0],py+y,R(px,pz)[1])
        for L in s.flames[f0:]: L[0],L[2]=R(L[0],L[2]); L[1]+=y
        if hit:
            for b in B:
                x0,x1,z0,z1,h=b[:5]
                if abs(q)<.02 or abs(c)<.02: a_=R(x0,z0); b_=R(x1,z1); s.solid.append(('b',min(a_[0],b_[0]),min(a_[1],b_[1]),max(a_[0],b_[0]),max(a_[1],b_[1]),h+y,s.room))
                else: # turned pieces: a row of round posts
                    w,d=x1-x0,z1-z0; r=min(w,d)/2; m=max(1,int(math.ceil(max(w,d)/(1.3*r)))-1) if max(w,d)>2.05*r else 1; 
                    for i in range(m): t=0 if m==1 else (i/(m-1)-.5)*(max(w,d)-2*r); cx=(x0+x1)/2+(t if w>=d else 0); cz=(z0+z1)/2+(0 if w>=d else t); X,Z=R(cx,cz); s.solid.append(('r',X,Z,r*1.02,h+y,s.room))
        return n
    # ---- shapes
    def pic(s,x0,x1,y0,y1,z,lay,px,back=False,**k): # a part of a picture sheet (points of 1024) on a flat front
        a,b,c,d=px; MAT.setdefault(lay,(lay,(1,1,1),0)); V=[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]; s.add(lay,V,[[0,1,2,3]],uv=[(a/1024,1-d/1024),(c/1024,1-d/1024),(c/1024,1-b/1024),(a/1024,1-b/1024)],**k)
    def grid(s,f,nu,nv,mat,both=False,**k): # a curved surface: f(u,v) -> place, u and v from 0 to 1
        V=np.array([f(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)],float); F=[[j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i] for j in range(nv) for i in range(nu)]; k.setdefault('crease',75.); s.add(mat,V,F,**k)
        if both: W=V.copy(); N=np.zeros_like(V); [N.__setitem__(i,N[i]+normal(V,fc)) for fc in F for i in fc]; N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9; s.add(mat,V-N*.006,[fc[::-1] for fc in F],**k)
    def pillow(s,cx,cy,cz,sx,sy,sz,mat,e=.45,nu=10,nv=5,**k): # soft box
        g=lambda t:np.sign(t)*abs(t)**e; V=[];F=[]
        for j in range(nv+1):
            a=math.pi*(j/nv-.5)
            for i in range(nu): b=2*math.pi*i/nu; V.append((cx+sx/2*g(math.cos(b))*abs(math.cos(a))**e,cy+sy/2*math.sin(a),cz+sz/2*g(math.sin(b))*abs(math.cos(a))**e))
        for j in range(nv):
            for i in range(nu): F.append([j*nu+i,(j+1)*nu+i,(j+1)*nu+(i+1)%nu,j*nu+(i+1)%nu])
        k.setdefault('crease',80.); s.add(mat,V,[f for f in F if len({tuple(np.round(V[i],5)) for i in f})>2],**k)
    def cyl(s,x,z,y0,y1,r0,r1,mat,n=8,cap=True,**k): s.lathe([(r0,y0),(r1,y1)]+([(0.0001,y1)] if cap else []),x,z,mat,n=n,**k)
    def bar(s,a,b,r,mat,n=4,**k): s.tube([a,b],r,mat,n=n,**k)
# ---------------------------------------------------------------- rooms
T=.24 # inner walls
class Room:
    def __init__(r,n,x0,x1,z0,z1,h=3.4,floor='parq',wall='papA',socle='socle',ceil='ceil',corn=1,tint=None,sh=1.15): r.n=n; r.x0,r.x1,r.z0,r.z1=x0,x1,z0,z1; r.h=h; r.floor=floor; r.wall=wall; r.socle=socle; r.ceil=ceil; r.corn=corn; r.open=[]; r.tint=tint; r.sh=sh
    def side(r,s): # -> origin function (u,v,depth into the room) -> place, range of u, normal
        if s=='W': return (lambda u,v,d=0.:(r.x0+d,v,-u)),-r.z1,-r.z0
        if s=='E': return (lambda u,v,d=0.:(r.x1-d,v,u)),r.z0,r.z1
        if s=='S': return (lambda u,v,d=0.:(u,v,r.z0+d)),r.x0,r.x1
        return (lambda u,v,d=0.:(-u,v,r.z1-d)),-r.x1,-r.x0
    def cx(r): return (r.x0+r.x1)/2
    def cz(r): return (r.z0+r.z1)/2
def uof(s,a): return {'W':-a,'E':a,'S':a,'N':-a}[s] # world coordinate along the wall -> u
def tri(P):
    out=[]
    for g in (P.geoms if hasattr(P,'geoms') else [P]):
        if g.geom_type!='Polygon' or g.area<1e-5: continue
        for t in shapely.constrained_delaunay_triangles(g).geoms: c=list(t.exterior.coords)[:3]; c=c if area2(np.array(c))>0 else c[::-1]; out.append(c)
    return out
def quads(P): # prefers rectangles: cuts a wall with straight openings into upright strips
    P=shapely.set_precision(P,1e-5) if not P.is_empty else P; xs=sorted({round(x,5) for g in (P.geoms if hasattr(P,'geoms') else [P]) for ring in ([g.exterior]+list(g.interiors) if g.geom_type=='Polygon' else []) for x,_ in ring.coords}); L=[]; total=0
    if len(xs)>40: return tri(P)
    for a,b in zip(xs,xs[1:]):
        if b-a<1e-4: continue
        q=P.intersection(sbox(a,-99,b,99))
        for g in (q.geoms if hasattr(q,'geoms') else [q]):
            if g.geom_type!='Polygon' or g.area<1e-6: continue
            x0,y0,x1,y1=g.bounds
            if abs((x1-x0)*(y1-y0)-g.area)>1e-5: return tri(P)
            L.append((x0,y0,x1,y1)); total+=g.area
    # join neighbours of the same height
    L.sort(key=lambda q:(q[1],q[3],q[0])); J=[]
    for q in L:
        if J and abs(J[-1][2]-q[0])<1e-4 and abs(J[-1][1]-q[1])<1e-4 and abs(J[-1][3]-q[3])<1e-4: J[-1]=(J[-1][0],q[1],q[2],q[3])
        else: J.append(q)
    return [[(a,b),(c,b),(c,d),(a,d)] for a,b,c,d in J]
def ragged(u0,u1,y1,seed,y0=0.,amp=.16,n=7): # outline of a hole that was knocked through a wall
    r=np.random.default_rng(seed); P=[(u0,y0),(u1,y0)]
    for i in range(1,n+1): t=i/(n+1); P.append((u1+r.uniform(-amp,amp*.4)*(1 if t<.8 else .4),y0+(y1-y0)*t*.93))
    m=max(3,int((u1-u0)/.42))
    for i in range(m+1): t=i/m; P.append((u1-(u1-u0)*t,y1+r.uniform(-amp*.9,amp*.7)-.5*amp*(abs(t-.5)*2)**4*2))
    for i in range(n,0,-1): t=i/(n+1); P.append((u0-r.uniform(-amp,amp*.4)*(1 if t<.8 else .4),y0+(y1-y0)*t*.93))
    return Polygon(P).buffer(0)
class Storey(HK):
    def __init__(s,no): super().__init__(); s.no=no; s.R={}; s.O=[]; s.wins=[]; s.walls=[]
    def add_room(s,*a,**k): r=Room(*a,**k); s.R[r.n]=r; return r
    # opening between two rooms (or to the outside, b=None). at: world coordinate of its middle along the wall
    def door(s,a,b,at,w=1.3,h=2.45,y0=0.,kind='door',seed=0,side=None,**k):
        A=s.R[a]; B=s.R.get(b)
        if B:
            if abs(A.x1-B.x0)<.6 and side in(None,'E'): sa,sb,p0,p1='E','W',A.x1,B.x0
            elif abs(A.x0-B.x1)<.6 and side in(None,'W'): sa,sb,p0,p1='W','E',A.x0,B.x1
            elif abs(A.z1-B.z0)<.6 and side in(None,'N'): sa,sb,p0,p1='N','S',A.z1,B.z0
            else: sa,sb,p0,p1='S','N',A.z0,B.z1
        else: sa=side; sb=None; p0={'E':A.x1,'W':A.x0,'N':A.z1,'S':A.z0}[side]; p1=p0+(.42 if side in'EN' else -.42)
        P=ragged(at-w/2,at+w/2,h,seed+1,y0) if kind=='hole' else sbox(at-w/2,y0,at+w/2,h) if kind!='arch' else Polygon([(at-w/2,y0),(at+w/2,y0)]+[(at+w/2*math.cos(t),h-w*.28+w*.28*math.sin(t)) for t in np.linspace(0,math.pi,13)])
        o=dict(a=a,b=b,sa=sa,sb=sb,p0=p0,p1=p1,at=at,w=w,h=h,y0=y0,kind=kind,P=P,ax='x' if sa in 'EW' else 'z',**k); s.O.append(o); A.open.append((sa,o)); 
        if B: B.open.append((sb,o))
        return o
    def build(s):
        for r in s.R.values(): s.shell(r)
        for o in s.O: s.trim_(o)
    def shell(s,r):
        s.room=r.n; f=r.floor; q=(r.x0,r.x1,r.z0,r.z1)
        if f: w,h=SIZE[f]; s.add(f,[(r.x0,0,r.z1),(r.x1,0,r.z1),(r.x1,0,r.z0),(r.x0,0,r.z0)],[[0,1,2,3]],col=r.tint,uv=lambda p:(p[0]/w,-p[2]/h))
        if r.ceil: s.add(r.ceil,[(r.x0,r.h,r.z0),(r.x1,r.h,r.z0),(r.x1,r.h,r.z1),(r.x0,r.h,r.z1)],[[0,1,2,3]])
        for sd in 'WESN':
            at,u0,u1=r.side(sd); op=[o for a,o in r.open if a==sd]; W=sbox(u0,0,u1,r.h); H=[]; B=[]
            for o in op:
                P=shapely.affinity.scale(o['P'],xfact=-1,origin=(0,0)) if sd in 'WN' else o['P']; H.append(P)
                if o['kind']=='hole': rr=np.random.default_rng(int(abs(o['at'])*100)+ord(sd)); e=P.buffer(.10); c=[(x+rr.uniform(-.07,.10),y+rr.uniform(-.05,.10)) for x,y in list(e.exterior.coords)[:-1]]; B.append(Polygon(c).buffer(0).union(P.buffer(.03)).intersection(W))
            hole=unary_union(H) if H else Polygon(); br=unary_union(B).difference(hole) if B else Polygon(); solid=W.difference(hole).difference(br)
            def lay(P,mat,**k):
                if P.is_empty: return
                w,h=SIZE[MAT[mat][0]]
                for c in quads(P): s.add(mat,[at(u,v) for u,v in c],[list(range(len(c)))],uv=[(u/w,v/h) for u,v in c],**k)
            if not br.is_empty: 
                for c in tri(br): w,h=SIZE['brickh']; s.add('brick',[at(u,v,.0) for u,v in c],[[0,1,2]],uv=[(u/w,v/h) for u,v in c])
            low=r.sh if r.socle=='socle' else 1.5 if r.socle in('oil','tilew') else 0.
            if low: lay(solid.intersection(sbox(u0,0,u1,low)),r.socle)
            lay(solid.intersection(sbox(u0,low,u1,r.h)),r.wall)
            if r.socle=='tilew': s.ledge(at,solid,u0,u1,low,.05,'tilew')
            if r.socle=='socle': s.ledge(at,solid,u0,u1,low,.045,'wood')
            if r.socle!='socle' and r.socle!='tilew': s.skirt(at,solid,u0,u1,'woodd' if r.socle=='oil' else 'wood')
            if r.corn: # cornice with mitred corners
                pr=[(0,.0),(.012,.03),(.03,.035),(.075,.055),(.12,.10),(.135,.155),(.16,.165),(.19,.17)] if r.corn==1 else [(0,0),(.03,.05),(.16,.05)]; hh=pr[-1][0]; V=[];F=[]
                for u,sg in((u0,1),(u1,-1)): V+=[at(u+sg*d,r.h-hh+y,d) for y,d in pr]
                m=len(pr); F=[[i,i+m,i+m+1,i+1] for i in range(m-1)]; s.add('ceil',V,F,crease=30.)
        # cut rooms into collision walls
        for sd in 'WESN':
            at,u0,u1=r.side(sd); cuts=sorted([(uof(sd,o['at'])-o['w']/2,uof(sd,o['at'])+o['w']/2) for a,o in r.open if a==sd and o['y0']<.3]); u=u0-T/2
            for a,b in cuts+[(u1+T/2,u1+T/2)]:
                if a-u>.02: s.wallbox(sd,r,u,a)
                u=max(u,b)
    def wallbox(s,sd,r,u,v):
        a,b=sorted((uof(sd,u) if sd in 'ES' else -u,uof(sd,v) if sd in 'ES' else -v)); t=T/2
        q={'W':(r.x0-t,a,r.x0,b),'E':(r.x1,a,r.x1+t,b),'S':(a,r.z0-t,b,r.z0),'N':(a,r.z1,b,r.z1+t)}[sd]; s.walls.append(tuple(round(float(x),3) for x in q))
    def ledge(s,at,solid,u0,u1,y,d,mat): # rail along the top of a panelling
        for a,b in s.runs(solid,u0,u1,y): V=[at(a,y,0),at(b,y,0),at(b,y,d),at(a,y,d),at(a,y-.05,d*.6),at(b,y-.05,d*.6),at(a,y-.05,0),at(b,y-.05,0),at(a,y+.018,0),at(b,y+.018,0),at(a,y+.018,d*.9),at(b,y+.018,d*.9)]; s.add(mat,V,[[10,11,9,8],[3,2,11,10],[4,5,2,3]])
    def skirt(s,at,solid,u0,u1,mat):
        for a,b in s.runs(solid,u0,u1,.07): V=[at(a,0,.022),at(b,0,.022),at(b,.12,.022),at(a,.12,.022),at(b,.145,0),at(a,.145,0)]; s.add(mat,V,[[0,1,2,3],[3,2,4,5]])
    def runs(s,solid,u0,u1,y):
        q=solid.intersection(shapely.LineString([(u0,y),(u1,y)])); L=[]
        for g in (q.geoms if hasattr(q,'geoms') else [q]):
            if g.geom_type=='LineString' and g.length>.03: x=[c[0] for c in g.coords]; L.append((min(x),max(x)))
        return sorted(L)
    def trim_(s,o): # what belongs to an opening: lining, frame, threshold, window
        A=s.R[o['a']]; s.room=A.n; k=o['kind']; p0,p1=o['p0'],o['p1']; pt=(lambda u,v,p:(p,v,u)) if o['ax']=='x' else (lambda u,v,p:(u,v,p)); c=list(o['P'].exterior.coords)[:-1]; c=c if area2(np.array(c))>0 else c[::-1]; n=len(c); flip=(p1>p0)==(o['ax']=='x'); mat={'hole':'brick','win':'plast','arch':'stone'}.get(k,o.get('lin','creamv')); lo,hi=min(p0,p1),max(p0,p1); mid=(lo+hi)/2
        def strip(a,b,q0,q1,m): # faces that look into the opening; each half belongs to its own room
            V=[pt(*a,q0),pt(*b,q0),pt(*b,q1),pt(*a,q1)]; f=[0,1,2,3]; N=normal(np.array(V),f); ctr=np.array(pt(o['at'],(o['y0']+o['h'])/2,mid)); f=f if N@(ctr-np.mean(V,0))>0 else f[::-1]; L=math.hypot(b[0]-a[0],b[1]-a[1]); w,h=SIZE[MAT[m][0]]; uv=[(0,0),(0,L/h),((q1-q0)/w,L/h),((q1-q0)/w,0)]; s.add(m,V,[f],uv=uv)
        halves=[(o['a'],p0,(p0+p1)/2),(o['b'],(p0+p1)/2,p1)] if o['b'] else [(o['a'],p0,p1)]
        for rn,q0,q1 in halves:
            s.room=rn
            for i in range(n):
                a,b=c[i],c[(i+1)%n]
                if a[1]<.01 and b[1]<.01: # threshold
                    fl=(s.R[rn].floor or s.R[rn].floor2) if k in('hole','arch') else 'wood'; V=[pt(a[0],.012 if k=='door' else 0,q0),pt(b[0],.012 if k=='door' else 0,q0),pt(b[0],.012 if k=='door' else 0,q1),pt(a[0],.012 if k=='door' else 0,q1)]; f=[0,1,2,3]; f=f if normal(np.array(V),f)[1]>0 else f[::-1]; s.add(fl,V,[f])
                    if k=='door': # closed towards the floor on the room side and in the middle
                        for q_ in(q0,q1):
                            E=[pt(a[0],-.02,q_),pt(b[0],-.02,q_),pt(b[0],.012,q_),pt(a[0],.012,q_)]; g=[0,1,2,3]; w_=normal(np.array(E),g); ax_=0 if o['ax']=='x' else 2; g=g if w_[ax_]*(q_-(q0+q1)/2)>0 else g[::-1]; s.add(fl,E,[g])
                elif k=='win' and abs(a[1]-o['y0'])<1e-3 and abs(b[1]-o['y0'])<1e-3: strip(a,b,q0,q1,'cream')
                else: strip(a,b,q0,q1,mat)
        if k in('door','arch') and o.get('frame',1): # boards round the door, on both sides
            for rn,p,sg in((o['a'],p0,-1 if p1>p0 else 1),)+(((o['b'],p1,1 if p1>p0 else -1),) if o['b'] else ()):
                s.room=rn; u0,u1=o['at']-o['w']/2,o['at']+o['w']/2; w,t=.115,.030; m=o.get('lin','creamv'); q0,q1=sorted((p,p+sg*t)); q2,q3=sorted((p,p+sg*.045))
                def bx(a,b,y0,y1,d0,d1,mm):
                    if o['ax']=='x': s.bbox(d0,d1,y0,y1,a,b,mm,b=.006)
                    else: s.bbox(a,b,y0,y1,d0,d1,mm,b=.006)
                if k=='door': bx(u0-w,u0,0,o['h']+w,q0,q1,m); bx(u1,u1+w,0,o['h']+w,q0,q1,m); bx(u0-w,u1+w,o['h'],o['h']+w,q0,q1,m.rstrip('v')); bx(u0-w-.03,u1+w+.03,o['h']+w,o['h']+w+.05,q2,q3,m.rstrip('v'))
        if k=='win': s.window(o,pt,p0,p1)
    def window(s,o,pt,p0,p1):
        s.room=o['a']; u0,u1,y0,y1=o['at']-o['w']/2,o['at']+o['w']/2,o['y0'],o['h']; f=p0+(p1-p0)*.62; t=.055*(1 if p1>p0 else -1); m='cream'
        def bx(a,b,c,d,e=0.,g=1.):
            q0,q1=sorted((f+t*e,f+t*g)); 
            if o['ax']=='x': s.bbox(q0,q1,c,d,a,b,m,b=.007,skipb=False)
            else: s.bbox(a,b,c,d,q0,q1,m,b=.007,skipb=False)
        w=.075; bx(u0,u0+w,y0,y1); bx(u1-w,u1,y0,y1); bx(u0,u1,y0,y0+w); bx(u0,u1,y1-w,y1); c=(u0+u1)/2; tr=y0+(y1-y0)*.70 if y1-y0>1.1 else None
        if u1-u0>.8: bx(c-.045,c+.045,y0,y1,-.25,1.)
        if tr: bx(u0,u1,tr-.04,tr+.04,-.25,1.); bx(u0,u1,y0+(tr-y0)*.5-.016,y0+(tr-y0)*.5+.016,.2,.8)
        sg=-1 if p1>p0 else 1; q0,q1=sorted((p0-.02*sg*-1,p0+sg*.16)); a,b=u0-.10,u1+.10 # sill
        if o['ax']=='x': s.bbox(q0,q1,y0-.045,y0,a,b,'cream',b=.012,skipb=False)
        else: s.bbox(a,b,y0-.045,y0,q0,q1,'cream',b=.012,skipb=False)
        s.wins.append(dict(ax=o['ax'],u0=u0,u1=u1,y0=y0,y1=y1,p=p1,out=1 if p1>p0 else -1,room=o['a'],moon=o.get('moon',1.)))

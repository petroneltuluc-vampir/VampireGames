# The kit for the houses. x to the right (0..3), y up, z out of the wall (0 = face of the wall). Metres.
# One description makes the big model (hi=True: many segments, small parts) and the light one for the game.
import numpy as np, math
PI=math.pi
class K:
    def __init__(s,hi): s.hi=hi; s.P=[]; s.lo=True; s.seed=0
    def add(s,mat,V,F,col=None,smooth=False,uv=None,front=False):
        if not s.hi and not s.lo: return
        s.seed+=1; s.P.append(dict(mat=mat,V=np.asarray(V,float),F=[list(f) for f in F],col=col,smooth=smooth,uv=uv,front=front,id=s.seed))
    # hi-only parts:  with k.fine(): ...
    def fine(s):
        class C:
            def __enter__(c): c.o=s.lo; s.lo=False
            def __exit__(c,*a): s.lo=c.o
        return C()
    def n(s,hi,lo): return hi if s.hi else lo
    # ---- shapes
    def prism(s,poly,z0,z1,mat,sides=True,skip=(),**k):
        "a flat outline (counter-clockwise) with thickness; skip: numbers of edges without a side"
        P=np.asarray(poly,float); n=len(P); V=np.concatenate([np.c_[P,np.full(n,z1)],np.c_[P,np.full(n,z0)]]); F=ear(P) if n>4 else [list(range(n))]
        if sides: F=F+[[i+n,(i+1)%n+n,(i+1)%n,i] for i in range(n) if i not in skip]
        s.add(mat,V,F,**k)
    def box(s,x0,x1,y0,y1,z0,z1,mat,skip=(),**k): s.prism([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],z0,z1,mat,skip=skip,**k)
    def sweep(s,prof,x0,x1,mat,caps=(1,1),lo=None,**k):
        "a moulding along x. prof: (y,z) from below to the top"
        P=np.asarray(prof if s.hi or lo is None else lo,float); n=len(P); V=np.concatenate([np.c_[np.full(n,x0),P],np.c_[np.full(n,x1),P]]); F=[[i,i+n,i+n+1,i+1] for i in range(n-1)]
        for c,q in ((0,0),(1,n)):
            if caps[c]:
                E=ear(np.c_[P[:,1],P[:,0]]) if n>4 else [list(range(n))]; E=[[a+q for a in f] for f in E]; A=sum(area2(V[f][:,[2,1]]) for f in E); want=1 if c else -1 # looking from outside
                # normal along +x for the right cap
                nx=normal(V,E[0])[0]; E=[f[::-1] for f in E] if nx*want<0 else E; F+=E
        s.add(mat,V,F,**k)
    def path(s,prof,pts,mat,closed=False,caps=False,**k):
        "a moulding along a line in the plane of the wall. prof: (d,z), d = distance to the left of the way"
        Q=np.asarray(pts,float); n=len(Q); P=np.asarray(prof,float); m=len(P); T=[]
        for i in range(n):
            a=Q[(i-1)%n] if closed or i>0 else None; b=Q[(i+1)%n] if closed or i<n-1 else None; t0=unit(Q[i]-a) if a is not None else None; t1=unit(b-Q[i]) if b is not None else None; t0=t1 if t0 is None else t0; t1=t0 if t1 is None else t1; n0=np.array([-t0[1],t0[0]]); n1=np.array([-t1[1],t1[0]]); w=n0+n1; w=w/max(1e-6,np.dot(w,w))*2; T.append(w)
        V=np.array([[*(Q[i]+T[i]*d),z] for i in range(n) for d,z in P]); F=[]; R=n if closed else n-1
        for i in range(R):
            j=(i+1)%n
            for q in range(m-1): F.append([i*m+q,j*m+q,j*m+q+1,i*m+q+1])
        # turn outwards
        c=0
        for f in F[:m-1]: c+=normal(V,f)[2]
        if c<0: F=[f[::-1] for f in F]
        if caps and not closed: F.append(list(range(m))); F.append([(n-1)*m+q for q in range(m)][::-1])
        s.add(mat,V,F,**k)
    def lathe(s,prof,cx,cz,mat,n=None,half=False,**k):
        "turned part round an upright axis. prof: (r,y) from below"
        n=n or s.n(28,6); P=np.asarray(prof,float); m=len(P); a0,a1=(-PI/2,PI/2) if half else (0,2*PI); R=n+1 if half else n; V=np.array([[cx+r*math.sin(a),y,cz+r*math.cos(a)] for a in np.linspace(a0,a1,n+1)[:R] for r,y in P]); F=[[i*m+q,((i+1)%R)*m+q,((i+1)%R)*m+q+1,i*m+q+1] for i in range(n) for q in range(m-1)]; s.add(mat,V,F,smooth=True,**k)
    def tube(s,pts,r,mat,n=None,caps=True,**k):
        n=n or s.n(12,4); Q=np.asarray(pts,float); r=np.broadcast_to(np.asarray(r,float),(len(Q),)); V=[]; F=[]; up=None
        for i in range(len(Q)):
            t=unit(Q[min(i+1,len(Q)-1)]-Q[max(i-1,0)]); 
            if up is None: up=np.array([0,1,0]) if abs(t[1])<.9 else np.array([1,0,0])
            u=unit(np.cross(up,t)); w=np.cross(t,u); up=w
            for q in range(n): a=2*PI*q/n+PI/n; V.append(Q[i]+(u*math.cos(a)+w*math.sin(a))*r[i])
        for i in range(len(Q)-1):
            for q in range(n): F.append([i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q])
        if caps: F.append(list(range(n))[::-1]); F.append([(len(Q)-1)*n+q for q in range(n)])
        s.add(mat,V,F,smooth=n>4,**k)
    def ball(s,c,r,mat,n=None,**k):
        n=n or s.n(16,5); r=np.broadcast_to(np.asarray(r,float),(3,)); m=max(3,n//2+1); V=[[c[0]+r[0]*math.sin(2*PI*i/n)*math.sin(PI*j/(m-1)),c[1]-r[1]*math.cos(PI*j/(m-1)),c[2]+r[2]*math.cos(2*PI*i/n)*math.sin(PI*j/(m-1))] for i in range(n) for j in range(m)]; F=[[i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+j+1,i*m+j+1] for i in range(n) for j in range(m-1)]; s.add(mat,V,F,smooth=True,**k)
    def spin(s,parts,c,rz=0.,ry=0.,rx=0.):
        "turns the parts added since number 'parts' round the point c"
        for p in s.P[parts:]:
            V=p['V']-c
            for a,(i,j) in ((rz,(0,1)),(rx,(1,2)),(ry,(2,0))):
                if a: q=V.copy(); q[:,i]=V[:,i]*math.cos(a)-V[:,j]*math.sin(a); q[:,j]=V[:,i]*math.sin(a)+V[:,j]*math.cos(a); V=q
            p['V']=V+c
    # ---- the wall itself, with one opening: straight sides from y0 to y1, on top the points of 'top' (left to right)
    def wall(s,mat,h,hole=None,x0=0.,x1=3.,y0=0.,z=0.,**k):
        if hole is None: s.add(mat,[[x0,y0,z],[x1,y0,z],[x1,h,z],[x0,h,z]],[[0,1,2,3]],front=True,**k); return
        a,b,c,top=hole; T=np.asarray(top,float); V=[]; F=[]
        def q(*p): i=len(V); V.extend([[u,v,z] for u,v in p]); F.append([i+j for j in range(len(p))])
        if a>x0: q((x0,y0),(a,y0),(a,h),(x0,h))
        if b<x1: q((b,y0),(x1,y0),(x1,h),(b,h))
        if c>y0: q((a,y0),(b,y0),(b,c),(a,c))
        for i in range(len(T)-1): q(tuple(T[i]),tuple(T[i+1]),(T[i+1][0],h),(T[i][0],h))
        s.add(mat,V,F,front=True,**k)
    def reveal(s,mat,hole,d,z=0.,sill=True,**k):
        a,b,c,top=hole; T=[tuple(p) for p in top]; L=[(a,c)]+T+[(b,c)]; L=[p for i,p in enumerate(L) if i==0 or abs(p[0]-L[i-1][0])+abs(p[1]-L[i-1][1])>1e-6]; V=[]; F=[]
        if sill: L=L+[L[0]]
        for i in range(len(L)-1): (x0,y0),(x1,y1)=L[i],L[i+1]; j=len(V); V.extend([[x0,y0,z],[x1,y1,z],[x1,y1,z-d],[x0,y0,z-d]]); F.append([j+3,j+2,j+1,j]) # looks into the opening
        s.add(mat,V,F,**k)
def unit(v): v=np.asarray(v,float); return v/max(1e-9,np.linalg.norm(v))
def normal(V,f): V=np.asarray(V); a=np.zeros(3); [a.__iadd__(np.cross(V[f[i]]-V[f[0]],V[f[(i+1)%len(f)]]-V[f[0]])) for i in range(1,len(f)-1)]; return a
def area2(P): x,y=P[:,0],P[:,1]; return .5*float(np.dot(x,np.roll(y,-1))-np.dot(y,np.roll(x,-1)))
def ear(P):
    "triangles of a simple outline"
    P=np.asarray(P,float); I=list(range(len(P))); ccw=area2(P)>0; I=I if ccw else I[::-1]; F=[]
    def cr(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    g=0
    while len(I)>3 and g<9999:
        g+=1; best=None
        for i in range(len(I)):
            a,b,c=I[i-1],I[i],I[(i+1)%len(I)]; w=cr(P[a],P[b],P[c])
            if w<=1e-12: 
                if abs(w)<=1e-12: best=(9,i); 
                continue
            if any(cr(P[a],P[b],P[q])>-1e-12 and cr(P[b],P[c],P[q])>-1e-12 and cr(P[c],P[a],P[q])>-1e-12 for q in I if q not in(a,b,c)): continue
            L=max(np.hypot(*(P[a]-P[c])),1e-9); s=L*L/w
            if best is None or best[0]==9 or s<best[0]: best=(s,i)
        if best is None: break
        i=best[1]; a,b,c=I[i-1],I[i],I[(i+1)%len(I)]
        if best[0]!=9: F.append([a,b,c])
        I.pop(i)
    F.append(I[:3]); return F if ccw else [f[::-1] for f in F]
def arc(cx,cy,r,a0,a1,n): return [(cx+r*math.cos(a),cy+r*math.sin(a)) for a in np.linspace(a0,a1,n+1)]
def seg_arch(x0,x1,y,rise,n): "a flat arch from left to right"; w=(x1-x0)/2; r=(w*w+rise*rise)/(2*rise); cy=y+rise-r; a=math.asin(w/r); return [(( x0+x1)/2+r*math.sin(t),cy+r*math.cos(t)) for t in np.linspace(-a,a,n+1)]
def pointed(x0,x1,y,k,n): "a pointed arch; k: radius / width"; w=x1-x0; r=k*w; a=math.acos(1-w/2/r); L=[(x0+r-r*math.cos(t),y+r*math.sin(t)) for t in np.linspace(0,a,n+1)]; return L+[(x0+x1-x,yy) for x,yy in L[::-1][1:]]
def tri_(y0,y1,z): return [(y0,0),(y0,z),(y1,z),(y1,0)]
# mouldings (y,z): a cornice from y0 to y1 that comes out by z
def cym(y0,y1,z,n=6):
    h=y1-y0; L=[(y0,0),(y0,.22*z),(y0+.12*h,.24*z)]; L+=[(y0+h*(.12+.50*t),z*(.24+.62*(t-.16*math.sin(2*PI*t)))) for t in np.linspace(0,1,n+1)]; return L+[(y0+.66*h,.94*z),(y0+.66*h,z),(y1,z),(y1,0)]
def cymL(y0,y1,z): h=y1-y0; return [(y0,0),(y0+.10*h,.24*z),(y0+.62*h,.92*z),(y1,z),(y1,0)]
def sillp(y0,y1,z): return [(y0,0),(y0,z*.72),(y0+(y1-y0)*.35,z*.8),(y0+(y1-y0)*.45,z),(y1-.008,z),(y1,z-.012),(y1+.012,0)]
def sillL(y0,y1,z): return [(y0,0),(y0,z),(y1,z),(y1+.012,0)]
def rects(k,x0,x1,y0,y1,w,z0,z1,mat,**q): # a frame of four boards
    k.box(x0,x1,y0,y0+w,z0,z1,mat,skip=(1,3),**q); k.box(x0,x1,y1-w,y1,z0,z1,mat,skip=(1,3),**q); k.box(x0,x0+w,y0+w,y1-w,z0,z1,mat,skip=(0,2),**q); k.box(x1-w,x1,y0+w,y1-w,z0,z1,mat,skip=(0,2),**q)
WM=['b0','s1','p2','b3','p4','s5'] # the wall of every style
ST=['stone','stoneG','stucco','concrete','oak','stoneD']
def glass(k,x0,x1,y0,y1,z,top=None):
    if top is None: k.add('glass',[[x0,y0,z],[x1,y0,z],[x1,y1,z],[x0,y1,z]],[[0,1,2,3]],front=True)
    else: T=[(x0,y0),(x1,y0)]+[tuple(p) for p in top[::-1]]; T=[p for i,p in enumerate(T) if i==0 or np.hypot(p[0]-T[i-1][0],p[1]-T[i-1][1])>1e-6]; P=np.array(T); k.add('glass',np.c_[P,np.full(len(P),z)],ear(P),front=True)
# ================= the six styles: window bays and closed bays (3.0 x 3.2) =================
def frame0(k,win): # string course that runs through the whole house
    k.sweep([(0,0),(0,.045),(.03,.062),(.10,.062),(.125,.048),(.15,.03),(.165,0)],0,3,'stone',caps=(0,0),lo=[(0,0),(.01,.06),(.12,.06),(.165,0)])
    with k.fine():
        for i in range(24): k.box(.0156+i*.125,.0156+i*.125+.062,-.075,-.004,0,.030,'b0')
def style0(k,win=True):
    frame0(k,win)
    if not win: # a blind arch of brick
        k.wall('wall:b0',3.2); return
    x0,x1,y0=.93,2.07,.82; T=seg_arch(x0,x1,2.50,.17,k.n(18,4)); H=(x0,x1,y0,T); k.wall('wall:b0',3.2,H); k.reveal('b0r',H,.21)
    with k.fine(): # wedge bricks
        A=seg_arch(x0-.0,x1+.0,2.50,.17,17); 
        for i in range(17):
            if 7<=i<=9: continue
            a,b=np.array(A[i]),np.array(A[i+1]); c=np.array([1.5,2.50+.17-(.57*.57+.17*.17)/(2*.17)]); ua,ub=unit(a-c),unit(b-c); g=.0045; t=unit(b-a); k.prism([a+t*g,b-t*g,b-t*g+ub*.235,a+t*g+ua*.235],-.02,.014,'brickr',col=i)
    c=np.array([1.5,2.50+.17-(.57*.57+.17*.17)/(2*.17)]); k.prism([(1.42,2.63),(1.58,2.63),(1.615,2.985),(1.385,2.985)],0,.075,'stone'); 
    with k.fine(): k.prism([(1.445,2.70),(1.555,2.70),(1.578,2.93),(1.422,2.93)],.07,.092,'stone')
    for x in (x0-.10,x1-.10): # spring stones
        k.prism([(x,2.40),(x+.20,2.40),(x+.20,2.545),(x,2.545)],0,.030,'stone') if k.hi else None
    k.sweep(sillp(.70,.82,.13),x0-.13,x1+.13,'stone',lo=sillL(.70,.82,.13))
    for x in (x0-.06,x1-.06): k.box(x,x+.12,.585,.70,0,.085,'stone')
    # sash window: upper sash in front, lower one behind
    c0='#b4ab95'; z=-.21; k.prism([(x0,y0),(x1,y0)]+[tuple(p) for p in seg_arch(x0,x1,2.50,.17,k.n(12,3))[::-1]],z-.10,z-.095,'woodp',sides=False,col=c0) if k.hi else None
    fr=.055; k.path([(0,z-.06),(0,z+.045),(fr,z+.045),(fr,z-.06)],[(x1,y0),(x1,2.50)]+[tuple(p) for p in seg_arch(x0,x1,2.50,.17,k.n(12,4))[::-1][1:-1]]+[(x0,2.50),(x0,y0)],'woodp',col=c0) if 1 else 0
    m=1.66; a,b=x0+fr,x1-fr; k.box(a,b,m-.026,m+.026,z-.02,z+.030,'woodp',skip=(1,3),col=c0); k.box(a,b,y0,y0+.085,z-.06,z,'woodp',skip=(1,3),col=c0); k.box(1.485,1.515,m+.026,2.63,z-.02,z+.022,'woodp',skip=(0,2),col=c0); k.box(1.485,1.515,y0+.085,m-.026,z-.06,z-.012,'woodp',skip=(0,2),col=c0)
    with k.fine():
        for x in (a,b-.028): k.box(x,x+.028,y0+.05,m,z-.06,z-.008,'woodp',col=c0); k.box(x,x+.028,m,2.52,z-.03,z+.025,'woodp',col=c0)
    glass(k,a-.005,b+.005,y0+.02,2.52,z-.03,seg_arch(a-.005,b+.005,2.47,.15,k.n(10,4)))
def frame1(k,win):
    k.sweep([(0,0),(0,.05),(.02,.075),(.075,.085),(.085,.10),(.13,.10),(.15,.07),(.17,.04),(.18,0)],0,3,'stoneG',caps=(0,0),lo=[(0,0),(.01,.07),(.09,.10),(.13,.10),(.18,0)])
    for x0,x1 in ((0,.17),(2.83,3.0)): # half pilasters
        k.box(x0,x1,.18,3.2,0,.05,'stoneG',skip=(0,2,3 if x0==0 else 1)); 
        with k.fine(): k.box(x0+(.0 if x0==0 else .045),x1-(.045 if x0==0 else 0),.42,2.80,.045,.062,'stoneG'); k.box(x0,x1,.18,.32,.04,.075,'stoneG'); k.box(x0,x1,2.94,3.08,.04,.085,'stoneG'); k.box(x0,x1,3.10,3.2,.04,.10,'stoneG')
def style1(k,win=True):
    frame1(k,win)
    if not win: k.wall('wall:s1',3.2); return
    x0,x1,y0,y1=.96,2.04,.80,2.42; H=(x0,x1,y0,[(x0,y1),(x1,y1)]); k.wall('wall:s1',3.2,H); k.reveal('stoneG',H,.22)
    pr=[(0,0),(0,.028),(-.015,.036),(-.055,.036),(-.065,.052),(-.115,.056),(-.13,.075),(-.155,.075),(-.155,0)]; prL=[(0,0),(0,.034),(-.12,.06),(-.155,.07),(-.155,0)]; k.path(pr if k.hi else prL,[(x0,y0),(x0,y1),(x1,y1),(x1,y0)][::-1] and [(x1,y0),(x1,y1),(x0,y1),(x0,y0)],'stoneG')
    for x in (.70,2.14): # consoles
        P=[(2.60,0),(2.60,.15),(2.52,.155),(2.46,.12),(2.40,.10),(2.34,.09),(2.27,.045),(2.22,.03),(2.20,0)][::-1]; k.sweep(P,x,x+.16,'stoneG',lo=[(2.20,0),(2.30,.07),(2.50,.15),(2.60,.15),(2.60,0)])
        with k.fine(): k.lathe([(0,2.16),(.022,2.175),(.026,2.195),(.0,2.21)],x+.08,.01,'stoneG')
    k.sweep(cym(2.60,2.74,.23),.60,2.40,'stoneG',lo=cymL(2.60,2.74,.23)); k.prism([(.70,2.74),(2.30,2.74),(1.5,3.055)],0,.075,'stoneG',skip=(0,)) # tympanum
    pr=[(0,.0),(0,.12),(.018,.15),(.045,.185),(.05,.215),(.085,.23),(.10,.23),(.10,0)]; k.path(pr if k.hi else [(0,0),(0,.13),(.06,.22),(.10,.22),(.10,0)],[(2.44,2.725),(1.5,3.055),(.56,2.725)],'stoneG',caps=True)
    with k.fine():
        for i in range(11): k.box(.66+i*.1636,.66+i*.1636+.07,2.575,2.605,0,.10,'stoneG')
        k.ball((1.5,2.855,.075),(.075,.075,.045),'stoneG'); [k.tube([(1.5+s*.05,2.80,.08),(1.5+s*.20,2.83,.095),(1.5+s*.33,2.785,.085),(1.5+s*.46,2.79,.078)],[.022,.030,.022,.006],'stoneG') for s in(-1,1)]
    k.sweep(sillp(.68,.80,.17),.74,2.26,'stoneG',lo=sillL(.68,.80,.17)); k.box(.80,2.20,.18,.27,0,.09,'stoneG',skip=(0,))
    with k.fine():
        for i in range(7): x=.90+i*.20; k.lathe([(.035,.27),(.035,.295),(.022,.31),(.044,.37),(.048,.41),(.036,.47),(.018,.53),(.017,.57),(.030,.60),(.022,.615),(.036,.63),(.036,.68)],x,.045,'stoneG')
        k.box(.80,2.20,.27,.68,-.05,.004,'stoneG')
    z=-.22; c0='#5a4a3c'; f=.06; rects(k,x0,x1,y0,y1,f,z-.05,z+.03,'woodp',col=c0); a,b=x0+f,x1-f; k.box(a,b,1.88,1.94,z-.03,z+.035,'woodp',skip=(1,3),col=c0); k.box(1.47,1.53,y0+f,1.88,z-.03,z+.040,'woodp',skip=(0,2),col=c0); k.box(1.485,1.515,1.94,y1-f,z-.03,z+.015,'woodp',skip=(0,2),col=c0)
    for q in (.0,): 
        for x,w in ((a,1.47),(1.53,b)): k.box(x,w,1.30,1.325,z-.03,z+.012,'woodp',skip=(1,3),col=c0)
    with k.fine():
        for x,w in ((a,1.47),(1.53,b)): rects(k,x,w,y0+f,1.88,.035,z-.03,z+.02,'woodp',col=c0)
    glass(k,x0+.02,x1-.02,y0+.02,y1-.02,z-.02)
def frame2(k,win): k.sweep([(0,0),(0,.025),(.02,.035),(.10,.035),(.13,.02),(.14,0)],0,3,'stucco',caps=(0,0),lo=[(0,0),(.01,.034),(.10,.034),(.14,0)])
def style2(k,win=True):
    frame2(k,win)
    if not win: k.wall('wall:p2',3.2); return
    x0,x1,y0,y1=.99,2.01,.80,2.40; H=(x0,x1,y0,[(x0,y1),(x1,y1)]); k.wall('wall:p2',3.2,H); k.reveal('stucco',H,.17)
    pr=[(0,0),(0,.026),(-.02,.036),(-.09,.036),(-.10,.052),(-.125,.052),(-.13,0)]; k.path(pr if k.hi else [(0,0),(0,.034),(-.13,.05),(-.13,0)],[(x1,y0),(x1,y1),(x0,y1),(x0,y0)],'stucco')
    k.box(.90,2.10,2.53,2.66,0,.030,'stucco',skip=(0,2)); k.sweep(cym(2.66,2.80,.20),.78,2.22,'stucco',lo=cymL(2.66,2.80,.20))
    with k.fine(): [k.box(.93+i*.095,.93+i*.095+.045,2.625,2.665,0,.075,'stucco') for i in range(12)]
    k.sweep(sillp(.69,.80,.13),.84,2.16,'stone',lo=sillL(.69,.80,.13))
    def shutter(xa,xb,rz,ry,hx):
        p=len(k.P); c0='#3f5c4e'; ya,yb=y0+.01,y1+.0; t=.042
        if k.hi:
            rects(k,xa,xb,ya,yb,.058,.055,.055+t,'woodp',col=c0); k.box(xa+.05,xb-.05,1.56,1.63,.055,.055+t,'woodp',col=c0)
            for i in range(25):
                y=ya+.075+i*.0585
                if abs(y-1.595)<.06: continue
                if hx and i in (6,7,17): continue
                q=len(k.P); k.box(xa+.052,xb-.052,y-.024,y+.024,.072,.080,'woodp',col=c0); k.spin(q,np.array([0,y,.076]),rx=-.62)
            for y in (ya+.22,yb-.22): k.box((xa if xa>1.5 else xb)-.05,(xa if xa>1.5 else xb)+.05,y-.018,y+.018,.030,.110,'iron')
        else: k.box(xa,xb,ya,yb,.055,.055+t,'woodp',col=c0)
        k.spin(p,np.array([xb if xa<1.5 else xa,1.6,.05]),rz=rz,ry=ry)
    shutter(.335,.845,0,.10,0); shutter(2.155,2.665,-.055,-.16,1)
    z=-.17; c0='#a39a86'; f=.055; rects(k,x0,x1,y0,y1,f,z-.05,z+.03,'woodp',col=c0); k.box(1.465,1.535,y0+f,y1-f,z-.03,z+.040,'woodp',skip=(0,2),col=c0)
    for y in (1.30,1.83):
        for a,b in ((x0+f,1.465),(1.535,x1-f)): k.box(a,b,y-.013,y+.013,z-.03,z+.012,'woodp',skip=(1,3),col=c0)
    glass(k,x0+.02,x1-.02,y0+.02,y1-.02,z-.02)
def frame3(k,win):
    for a,b in ((0,.20),(2.80,3.0)): k.box(a,b,0,3.2,0,.085,'wall:b3',skip=(0,2,3 if a==0 else 1))
    if k.hi: [k.box(.20,2.80,3.2-.075*(3-i),3.2-.075*(2-i),0,.028*(i+1),'wall:b3') for i in range(3)]
    else: k.sweep([(2.975,0),(3.2,.075)],.20,2.80,'wall:b3',caps=(0,0))
    with k.fine():
        for x in (0,3.0): # iron plates that hold the walls together
            for q in range(4):
                p=len(k.P); k.prism([(x-.022,.52),(x+.022,.52),(x+.030,.70),(x+.0,.735),(x-.030,.70)],.085,.112,'iron'); k.spin(p,np.array([x,.52,.1]),rz=q*PI/2+PI/4)
            k.lathe([(.06,.0)],x,0,'iron') if 0 else k.ball((x,.52,.115),(.035,.035,.022),'iron')
def style3(k,win=True):
    frame3(k,win)
    if not win: k.wall('wall:b3',3.2); return
    x0,x1,y0,y1=.46,2.54,.84,2.56; H=(x0,x1,y0,[(x0,y1),(x1,y1)]); k.wall('wall:b3',3.2,H); k.reveal('b3r',H,.20); k.box(.32,2.68,y1,2.83,-.02,.035,'concrete'); k.sweep(sillp(.72,.84,.10),.38,2.62,'concrete',lo=sillL(.72,.84,.10))
    with k.fine(): [k.ball((.40+i*.55,2.695,.035),(.022,.022,.016),'iron') for i in range(5)]
    z=-.20; c='#4a3c36'; f=.04; rects(k,x0,x1,y0,y1,f,z-.04,z+.03,'steelp',col=c); n,m=5,4; w=(x1-x0)/n; h=(y1-y0)/m
    for i in range(1,n): k.box(x0+i*w-.014,x0+i*w+.014,y0+f,y1-f,z-.03,z+.022,'steelp',skip=(0,2),col=c)
    for j in range(1,m): k.box(x0+f,x1-f,y0+j*h-.014,y0+j*h+.014,z-.03,z+.018,'steelp',skip=(1,3),col=c)
    with k.fine(): rects(k,x0+w-.03,x1-w+.03,y0+h-.03,y1-h+.03,.045,z-.02,z+.045,'steelp',col=c)
    glass(k,x0+.02,x1-.02,y0+.02,y1-.02,z-.02)
def frame4(k,win):
    o=dict(); z=.055; k.box(0,3,.17,.36,0,.085,'oak',skip=(1,3)); 
    for i in range(6): k.box(.17+i*.5,.17+i*.5+.16,.0,.17,0,.17,'oak',skip=(2,)) if k.hi or 1 else 0
    k.box(0,3,3.02,3.2,0,z,'oak',skip=(1,3)); k.box(0,.10,.36,3.02,0,z,'oak',skip=(0,2,3)); k.box(2.90,3.0,.36,3.02,0,z,'oak',skip=(0,2,1))
    with k.fine():
        k.sweep([(.30,.085),(.315,.10),(.345,.10),(.36,.085)],0,3,'oak',caps=(0,0)); [k.ball((.17+i*.5+.08,.085,.17),(.05,.05,.03),'oak') for i in range(6)]
def brace(k,a,b,w,z,bow=0.,n=None):
    a,b=np.array(a),np.array(b); n=n or k.n(10,3 if bow else 1); t=unit(b-a); nn=np.array([-t[1],t[0]]); C=[a+(b-a)*s+nn*bow*math.sin(PI*s) for s in np.linspace(0,1,n+1)]
    for i in range(n): p,q=C[i],C[i+1]; k.prism([p-nn*w/2,q-nn*w/2,q+nn*w/2,p+nn*w/2],0,z,'oak',skip=(1,3))
def style4(k,win=True):
    frame4(k,win); z=.05
    if not win:
        k.wall('wall:p4',3.2); k.box(1.41,1.59,.36,3.02,0,z+.004,'oak',skip=(0,2)); k.box(.10,2.90,1.62,1.78,0,z,'oak',skip=(1,3)); brace(k,(.14,.40),(1.38,1.60),.15,z-.006); brace(k,(2.86,.40),(1.62,1.60),.15,z-.006); brace(k,(.14,3.0),(1.38,1.80),.15,z-.006,.10); brace(k,(2.86,3.0),(1.62,1.80),.15,z-.006,-.10); return
    x0,x1,y0,y1=.90,2.10,1.12,2.42; H=(x0,x1,y0,[(x0,y1),(x1,y1)]); k.wall('wall:p4',3.2,H); k.reveal('oak',H,.12)
    k.box(.72,.90,.36,3.02,0,z+.006,'oak',skip=(0,2)); k.box(2.10,2.28,.36,3.02,0,z+.006,'oak',skip=(0,2)); k.box(.62,2.38,.99,1.12,0,.115,'oak'); k.box(.90,2.10,y1,2.57,0,z+.012,'oak',skip=(1,3))
    brace(k,(.92,.38),(2.08,.97),.13,z-.004); brace(k,(2.08,.38),(.92,.97),.13,z-.008); brace(k,(.12,.40),(.73,1.35),.14,z-.006,.06); brace(k,(2.88,.40),(2.27,1.35),.14,z-.006,-.06); k.box(.10,.72,1.98,2.12,0,z-.002,'oak',skip=(1,3)); k.box(2.28,2.90,1.98,2.12,0,z-.002,'oak',skip=(1,3))
    k.box(1.44,1.56,y0,y1,-.12,z-.01,'oak',skip=(0,2)); zz=-.09
    for a,b in ((x0,1.44),(1.56,x1)):
        rects(k,a,b,y0,y1,.050,zz-.03,zz+.03,'oak'); glass(k,a+.02,b-.02,y0+.02,y1-.02,zz)
        with k.fine(): # diamond panes in lead
            w=b-a-.10; X0,Y0=a+.05,y0+.05; hh=y1-y0-.10; s=.115; r=1.35
            for q in range(-14,15):
                for d in (1,-1):
                    P=[]
                    for t in np.linspace(0,1,60):
                        x=t*w; y=(d*x+q*s)*r+(0 if d>0 else 0)
                        if 0<=y<=hh: P.append((X0+x,Y0+y))
                    if len(P)>1: p,e=np.array(P[0]),np.array(P[-1]); t=unit(e-p); nn=np.array([-t[1],t[0]])*.0055; k.prism([p-nn,e-nn,e+nn,p+nn],zz,zz+.012,'lead')
def frame5(k,win):
    k.sweep([(0,0),(0,.03),(.03,.045),(.05,.10),(.11,.10),(.14,.07),(.155,.05),(.17,0)],0,3,'stoneD',caps=(0,0),lo=[(0,0),(.02,.05),(.06,.10),(.11,.10),(.17,0)])
    with k.fine(): [k.ball((.125+i*.25,.028,.045),(.040,.035,.030),'stoneD') for i in range(12)]
def style5(k,win=True):
    frame5(k,win)
    if not win: k.wall('wall:s5',3.2); return
    x0,x1,y0,ys=.84,2.16,.78,1.72; kk=.94; T=pointed(x0,x1,ys,kk,k.n(16,4)); H=(x0,x1,y0,T); k.wall('wall:s5',3.2,H); k.reveal('stoneD',H,.09); k.add('stoneD',[[x0,y0,-.085],[x1,y0,-.085],[x1,y0,-.31],[x0,y0,-.31]],[[0,1,2,3]])
    a,b=x0+.09,x1-.09; T2=pointed(a,b,ys,kk*(x1-x0)/(b-a)-.09/(b-a),k.n(16,4)); L=[(x1,y0)]+[tuple(p) for p in T[::-1]]+[(x0,y0)]; k.path([(0,-.09),(.03,-.09),(.05,-.075),(.075,-.075),(.09,-.10),(.09,-.30)] if k.hi else [(0,-.09),(.09,-.09),(.09,-.30)],L,'stoneD')
    ho=[(0,0),(-.02,.05),(-.05,.095),(-.09,.10),(-.105,.07),(-.105,0)]; T3=pointed(x0-.03,x1+.03,ys-.10,kk+.02,k.n(18,4)); k.path(ho if k.hi else [(0,0),(-.03,.09),(-.10,.09),(-.105,0)],[(x1+.03,ys-.14)]+[tuple(p) for p in T3[::-1]]+[(x0-.03,ys-.14)],'stoneD',caps=True)
    for s,x in ((-1,x0-.085),(1,x1+.085)): k.ball((x,ys-.17,.05),(.085,.095,.075),'stoneD',n=k.n(16,4))
    for x in (x0+.045,x1-.045): # slender columns
        k.lathe([(.058,y0),(.058,y0+.05),(.044,y0+.07),(.050,y0+.09),(.032,y0+.11),(.032,ys-.13),(.040,ys-.12),(.034,ys-.10),(.062,ys-.02),(.066,ys-.02),(.066,ys+.02)] if k.hi else [(.058,y0),(.034,y0+.10),(.034,ys-.12),(.066,ys+.01)],x,-.045,'stoneD',n=k.n(20,3),half=not k.hi)
    k.sweep([(.60,0),(.60,.085),(.64,.13),(.68,.13),(.80,-.05)],x0-.12,x1+.12,'stoneD')
    z=-.24; bar=[(-.032,-.06),(-.032,.0),(-.014,.045),(.014,.045),(.032,.0),(.032,-.06)]; barL=[(-.03,-.05),(-.022,.035),(.022,.035),(.03,-.05)]; B=[(d,z+q) for d,q in (bar if k.hi else barL)]; m=1.5
    k.path(B,[(m,ys+.10),(m,y0)],'stoneD')
    for p,q in ((a,m),(m,b)):
        A=pointed(p+.012,q-.012,ys-.02,.95,k.n(12,2)); k.path(B,[tuple(e) for e in A[::-1]],'stoneD')
        with k.fine(): # trefoil heads
            c=(p+q)/2; [k.path([(d*.75,zz) for d,zz in B],[tuple(e) for e in arc(c+dx,ys+dy,.13,t0,t1,10)],'stoneD') for dx,dy,t0,t1 in ((-.12,.02,PI*.55,PI*1.35),(.12,.02,-PI*.35,PI*.45),(0,.17,PI*.05,PI*.95))]
    cy=ys+.66; R=.235; k.path(B,arc(m,cy,R,0,2*PI,k.n(28,8))[:-1],'stoneD',closed=True)
    with k.fine(): [k.path([(d*.6,zz) for d,zz in B],arc(m+.115*math.cos(t),cy+.115*math.sin(t),.105,t-PI*.62,t+PI*.62,10),'stoneD') for t in (0,PI/2,PI,1.5*PI)]
    glass(k,a-.03,b+.03,y0+.0,ys,z-.03,pointed(a-.03,b+.03,ys,kk*(x1-x0)/(b-a),k.n(16,5)))
STY=[style0,style1,style2,style3,style4,style5]
# the opening of the glass of every style: x0, x1, y0, y1 (for rooms, curtains and boards)
OPEN=[(.98,2.02,.84,2.62),(1.0,2.0,.84,2.38),(1.03,1.97,.84,2.36),(.50,2.50,.88,2.52),(.94,2.06,1.16,2.38),(.93,2.07,.80,2.86)]

# the church, the angel and the monument.  props2.py [name...]
from props import *; import propkit
M['glassn']=('stained','#ffffff',1,3); M['glassa']=('altar','#ffffff',1,3); M['lead']=('slate','#8f86a4',3,0); M['cloth']=('canvas','#7a1220',2,0); M['wax']=('white','#e8dcc0',3,0); M['flame']=('white','#ffb050',3,1); M['pave']=('cobble','#d8d0d8',4,0)
if 'altar' not in LAYN: LAYN.append('altar')
S3=math.sqrt(3)
def arch(cx,hw,ys,n=9): # a pointed arch from right to left
    R=[(cx-hw+2*hw*math.cos(t),ys+2*hw*math.sin(t)) for t in np.linspace(0,PI/3,n)]; return R+[(2*cx-x,y) for x,y in R[::-1][1:]]
class CH(KK):
    def poly3(k,P,to,mat,**kw): k.add(mat,[to(a,b) for a,b in P],[list(range(len(P)))],**kw)
    def wall(k,x0,x1,y0,y1,to,mat,holes=(),depth=.5,n=9,back=True,top=None): # wall with pointed openings: holes = (cx, half width, sill, spring); to(u,v,w): place, w = depth to the inside
        n=k.pick(n,3)
        for sd in((0,1) if back else (0,)):
            t=(lambda a,b,s=sd:to(a,b,depth*s)); fl=(lambda P:P if not sd else P[::-1]); xs=x0
            for cx,hw,sl,sp in sorted(holes):
                A=arch(cx,hw,sp,n); ap=A[len(A)//2]
                if cx-hw>xs+1e-6: k.poly3(fl([(xs,y0),(cx-hw,y0),(cx-hw,sp),(cx-hw,y1),(xs,y1)]),t,mat)
                if sl>y0+1e-6: k.poly3(fl([(cx-hw,y0),(cx+hw,y0),(cx+hw,sl),(cx-hw,sl)]),t,mat)
                h=len(A)//2; k.poly3(fl([(cx+hw,y1)]+[(cx,y1)]+A[:h+1][::-1]),t,mat); k.poly3(fl([(cx,y1),(cx-hw,y1)]+A[h:][::-1]),t,mat); xs=cx+hw
            if x1>xs+1e-6: k.poly3(fl([(xs,y0),(x1,y0),(x1,y1),(xs,y1)]),t,mat)
        for cx,hw,sl,sp in holes:
            A=[(cx+hw,sl)]+arch(cx,hw,sp,n)+[(cx-hw,sl)]
            for a,b in zip(A,A[1:]): k.add(mat,[to(*a,0),to(*b,0),to(*b,depth),to(*a,depth)],[[3,2,1,0]],smooth=True)
            if sl>y0+1e-6: k.add(mat,[to(cx-hw,sl,0),to(cx+hw,sl,0),to(cx+hw,sl,depth),to(cx-hw,sl,depth)],[[0,1,2,3]])
    def hood(k,cx,hw,sp,to,r,mat,sl=None,n=9): # a moulding round an opening
        if k.far: return
        A=arch(cx,hw,sp,n); A=([(cx+hw,sl)] if sl is not None else [])+A+([(cx-hw,sl)] if sl is not None else []); V=[];F=[]; q=[(0,-.0),(r*.5,-r*.8),(r*1.2,-r*.8),(r*1.5,0)]; c=np.array([cx,sp-hw*.3])
        for i,p in enumerate(A):
            a=np.array(A[max(i-1,0)]); b=np.array(A[min(i+1,len(A)-1)]); d=b-a; d/=np.linalg.norm(d)+1e-9; nn=np.array([d[1],-d[0]]); V+=[to(p[0]+nn[0]*u,p[1]+nn[1]*u,w) for u,w in q]
        m=len(q); F=[[i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1] for i in range(len(A)-1) for j in range(m-1)]
        V=np.array(V); f=F[0]; nrm=normal(V,f); o=np.array(to(cx,sp,-1.))-np.array(to(cx,sp,0.)); F=F if nrm@o>0 else [g[::-1] for g in F]; k.add(mat,V,F,smooth=False)
def pic(k,P,to,mat,r): # glass: corners as (u, v, picture u, picture v)
    V=[to(a,b,0) for a,b,_,_ in P]; k.add(mat,V,[list(range(len(P)))]); k.P[-1]['uv']=[(c,d) for _,_,c,d in P]
STW,STH=187/512,1.
def gwin(k,cx,hw,sl,sp,to,q,mat='glassn',margin=.0):
    A=[(cx-hw,sl),(cx+hw,sl)]+arch(cx,hw,sp,k.pick(9,3)); ap=sp+hw*S3; f=(lambda x:(x-cx+hw)/(2*hw)); 
    if mat=='glassn': P=[(x,y,(q*STW)+STW*(.035+.93*f(x)),.014+.970*(y-sl)/(ap-sl)) for x,y in A]
    else: P=[(x,y,.018+.964*f(x),.016+.965*(y-sl)/(ap-sl)) for x,y in A]
    pic(k,P,to,mat,None)
CW,CZ0,CZ1,HH,RG,TW,TZ,DW,DHH=9.,-20.,8.,12.,19.,3.6,11.6,1.7,4.6; BZ=(CZ1-CZ0)/6
def bays(k): return [(CZ0+BZ*i,CZ0+BZ*(i+1)) for i in range(6)]
NW=(1.05,3.2,6.5) # nave window: half width, sill, spring (top at 8.32)
AWN=(3.1,3.7,6.2) # altar window: top at 11.57
TWN=(1.25,9.2,12.0) # tower window: top at 14.17
def side(s): return (lambda u,v,w:(s*(CW-w),v,u*s*-1)) # u runs to the right seen from outside
def front(z): return (lambda u,v,w:(u,v,z-w))
def back(z): return (lambda u,v,w:(-u,v,z+w))
def church(k):
    k.__class__=CH; st='stonep'
    for s in(-1,1): # long walls
        for a,b in bays(k):
            c=(a+b)/2; to=side(s); u0,u1=sorted((-s*a,-s*b)); uc=-s*c; k.wall(u0,u1,.9,HH,to,st,[(uc,*NW)],.45,back=False); k.hood(uc,NW[0]+.10,NW[2],(lambda u,v,w,to=to:to(u,v,w)),.13,st,NW[1]-.1)
            if not k.far:
                k.bbox(s*CW-.20,s*CW+.22,NW[1]-.30,NW[1]-.08,c-NW[0]-.35,c+NW[0]+.35,st,.03,False)
                for j in range(5): z=a+BZ*(j+.5)/5; k.bbox(s*(CW+.12)-.14,s*(CW+.12)+.14,HH-.78,HH-.45,z-.13,z+.13,st,.03,False)
        k.prism([(CW-.4,0),(CW+.34,0),(CW+.34,.72),(CW,.95),(CW-.4,.95)] if s>0 else [(-CW-.34,0),(-CW+.4,0),(-CW+.4,.95),(-CW,.95),(-CW-.34,.72)],CZ0-.3,CZ1,st); k.cube(*sorted((s*(CW-.3),s*(CW+.42))),HH-.45,HH,CZ0-.1,CZ1+.1,st,False)
        for i in range(7): # buttresses with sloping caps and pinnacles
            z=CZ0+BZ*i; z+=.30*(i==0)-.30*(i==6); P=[(CW-.2,0),(CW+1.45,0),(CW+1.45,.7),(CW+1.25,.9),(CW+1.25,4.3),(CW+.92,5.0),(CW+.92,8.3),(CW+.30,9.6),(CW-.2,9.6)] if not k.far else [(CW-.2,0),(CW+1.3,0),(CW+1.2,4.4),(CW+.92,5.0),(CW+.92,8.3),(CW+.1,9.6)]; P=P if s>0 else [(-x,y) for x,y in P[::-1]]; k.prism(P,z-.40,z+.40,st)
            if not k.far: k.bbox(s*(CW+.55)-.24,s*(CW+.55)+.24,8.2,10.3,z-.24,z+.24,st,.03); k.lathe([(.36,10.3),(.28,10.45),(.05,11.9),(.12,11.98),(.12,12.05),(0,12.2)],s*(CW+.55),z,st,n=4)
    # roof: slates, ridge, one bay fell in on the right side
    for i,(a,b) in enumerate(bays(k)):
        for s in(-1,1):
            if i==4 and s>0:
                if not k.far: [k.tube([(9.4*(1-t),HH-.1+7.1*t,z) for t in(0,.5,1)],.09,'woodd',n=5) for z in(a+.9,a+2.3,a+3.7)]; k.add('lead',[(9.6,HH-.25,b),(9.6,HH-.25,b-1.1),(6.4,HH+2.2,b-.7),(3.0,HH+4.9,b-1.3),(0,RG,b-.5),(0,RG,b)],[[0,1,2,3,4,5],[5,4,3,2,1,0]])
                continue
            R0,R1,T0,T1=(s*9.65,HH-.28,a),(s*9.65,HH-.28,b),(0,RG+.22,a),(0,RG+.22,b); k.add('lead',[R1,R0,T0,T1] if s>0 else [R0,R1,T1,T0],[[0,1,2,3]]); 
            if not k.far: k.cube(*sorted((s*9.55,s*9.75)),HH-.40,HH-.22,a,b,'copper',False)
    if not k.far: [k.lathe([(.05,RG+.1),(.05,RG+.45),(.14,RG+.6),(.0,RG+.95)],0,z,'irond',n=4) for z in np.arange(CZ0+.4,CZ1,.93)]; k.cube(-.12,.12,RG+.1,RG+.32,CZ0,CZ1,'irond',False)
    # the end with the big window
    to=back(CZ0); k.wall(-CW,CW,0,HH,to,st,[(0,*AWN)],.5,back=False); k.poly3([(-CW,HH),(CW,HH),(0,RG)],(lambda a,b:to(a,b,0)),st); k.hood(0,AWN[0]+.12,AWN[2],to,.18,st,AWN[1]-.1,13); k.prism([(-9.7,HH-.3),(-9.2,HH-.35),(0,RG+.10),(9.2,HH-.35),(9.7,HH-.3),(0,RG+.62)],CZ0-.35,CZ0+.25,st)
    to=front(CZ1); 
    for a,b in((-CW,-TW),(TW,CW)): k.poly3([(a,0),(b,0),(b,HH),(a,HH)],(lambda u,v:to(u,v,0)),st)
    k.poly3([(-CW,HH),(CW,HH),(0,RG)],(lambda a,b:to(a,b,0)),st); k.prism([(-9.7,HH-.3),(-9.2,HH-.35),(0,RG+.10),(9.2,HH-.35),(9.7,HH-.3),(0,RG+.62)],CZ1-.25,CZ1+.30,st)
    if not k.far:
        for s in(-1,1): c=(-1 if s<0 else 1)*6.3; k.hood(c,.95,6.2,to,.14,st,3.2); k.poly3([(c-.95,3.2),(c+.95,3.2)]+arch(c,.95,6.2),(lambda u,v:to(u,v,-.015)),'stoneDp')
    # the tower
    z0,z1=TZ-TW,TZ+TW; T0=8.4
    for s in(-1,1): k.cube(*sorted((s*DW,s*TW)),0,DHH,z0,z1,st)
    k.cube(-TW,TW,DHH,T0,z0,z1-.55,st,False); to=front(z1); 
    k.wall(-TW,TW,DHH,T0,to,st,[(0,DW,DHH,DHH)],.55,back=False); A=[(-DW,DHH),(DW,DHH)]+arch(0,DW,DHH,k.pick(9,3)); k.poly3(A,(lambda u,v:to(u,v,.42)),'stoneDp')
    for i,(e,w) in enumerate(((.10,0),(.42,-.0))): k.hood(0,DW+e,DHH,to,.17,st,0.)
    if not k.far: # gable over the way in, a rose of stone with a bat
        k.path([(0,0),(-.34,0),(-.34,.30),(0,.30)],[(-2.9,6.4),(0,9.0),(2.9,6.4)],st) if False else None; k.lathe([(0,.0),(.78,.0),(.86,.10),(.72,.16),(.64,.06),(0,.06)],0,0,st,n=22); p=k.P[-1]; V=p['V'].copy(); p['V']=np.c_[V[:,0],5.55-V[:,2],V[:,1]+z1-.44]; W=[(0,-.16),(.06,-.30),(.10,-.17),(.20,-.12),(.38,-.34),(.62,-.40),(1.,-.20),(.80,.12),(.66,.04),(.54,.20),(.42,.08),(.28,.26),(.16,.12),(0,.36)]; B=[(x*.58,5.5-y*.62) for x,y in W]+[(-x*.58,5.5-y*.62) for x,y in W[::-1][1:-1]]; k.prism(B[::-1],z1-.40,z1-.27,'bronzed',skip=(0,))
        for s in(-1,1):
            for q,r in((2.02,.13),(2.42,.11)): k.lathe([(r*1.7,0),(r*1.7,.28),(r,.42),(r,DHH-.36),(r*1.7,DHH-.10),(r*1.8,DHH)],s*q,z1+.16,st,n=9)
    def stage(y0,y1,hw,wins): # four faces
        for i in range(4):
            a=i*PI/2; c,sn=round(math.cos(a)),round(math.sin(a)); to=(lambda u,v,w,c=c,sn=sn:(u*c+(hw-w)*sn,v,TZ-u*sn+(hw-w)*c)); k.wall(-hw,hw,y0,y1,to,st,wins(i),.45,back=False)
            for cx,h,sl,sp in wins(i):
                k.hood(cx,h+.08,sp,to,.13,st,sl)
                if sl>15: # louvres
                    k.poly3([(cx-h,sl),(cx+h,sl)]+arch(cx,h,sp,k.pick(7,3)),(lambda u,v:to(u,v,.44)),'dark'); [k.add('woodd',[to(cx-h,y,.40),to(cx+h,y,.40),to(cx+h,y-.30,.08),to(cx-h,y-.30,.08)],[[3,2,1,0],[0,1,2,3]]) for y in np.arange(sl+.45,sp+h*.8,.48)] if not k.far else None
                else: k.poly3([(cx-h,sl),(cx+h,sl)]+arch(cx,h,sp,k.pick(9,3)),(lambda u,v:to(u,v,.47)),'dark')
    stage(T0,15.4,TW,lambda i:[(0,*TWN)] if i==0 else []); stage(15.4,24.5,TW-.12,lambda i:[(-1.35,.78,16.6,20.4),(1.35,.78,16.6,20.4)])
    for y,e,h in((T0-.15,.16,.3),(15.3,.18,.34),(24.3,.30,.5)): k.cube(-TW-e,TW+e,y,y+h,z0-e,z1+e,st,False) if k.far else k.bbox(-TW-e,TW+e,y,y+h,z0-e,z1+e,st,.08,False)
    for sx in(-1,1): # stepped corner buttresses
        for sz in(-1,1):
            for y0,y1,e in((0,8.2,.72),(8.2,15.3,.48),(15.3,22.6,.26)):
                X,Z=sx*TW,TZ+sz*TW; k.cube(*sorted((X-sx*.75,X+sx*e)),y0,y1,*sorted((Z-sz*.75,Z+sz*e)),st); 
                if not k.far: b=y1; k.add(st,[(X-.0*sx,b+.8,Z),(X+sx*e,b,Z+sz*e),(X-sx*.75,b,Z+sz*e),(X-sx*.75,b+.8,Z),(X+sx*e,b,Z-sz*.75),(X,b+.8,Z-sz*.75)],[f if sx*sz>0 else f[::-1] for f in([1,0,3,2][::-1],[4,5,0,1][::-1])])
    k.quad((-TW,26.,z1),(TW,26.,z1),(TW,26.,z0),(-TW,26.,z0),'slate')
    for i in range(4): # battlements
        a=i*PI/2; n=len(k.P); w=TW+.30; k.cube(-w,w,24.7,26.35,w-.34,w,st,False); 
        if not k.far: [k.bbox(x-.42,x+.42,26.35,27.15,w-.34,w,st,.05) for x in(-3.0,-1.5,0,1.5,3.0)]
        k.spin(n,np.zeros(3),ry=a); k.move(n,(0,0,TZ)); X=w-.15; n=len(k.P); k.cube(X-.36,X+.36,24.6,27.6,X-.36,X+.36,st); k.lathe([(.60,27.6),(.46,27.8),(.10,30.2),(.20,30.35),(.0,30.7)],X,X,st,n=k.pick(8,4)); k.spin(n,np.zeros(3),ry=a); k.move(n,(0,0,TZ))
    k.lathe([(2.35,26.0),(2.30,26.6),(2.05,26.8),(1.55,31.),(.95,35.6),(.12,40.4),(.0,40.5)] if not k.far else [(2.3,26.),(1.5,31.),(.0,40.5)],0,TZ,'slatev',n=k.pick(8,8)); 
    if not k.far:
        for i in range(4): a=i*PI/2+PI/8*0; n=len(k.P); k.add('slatev',[(-.55,28.2,1.95),(.55,28.2,1.95),(.55,29.6,1.95),(0,30.6,1.95),(-.55,29.6,1.95),(-.55,29.6,1.2),(.55,29.6,1.2),(0,30.6,1.2),(-.55,28.2,1.2),(.55,28.2,1.2)],[[0,1,2,3,4],[1,9,6,2],[8,0,4,5],[2,6,7,3],[5,4,3,7]]); k.quad((-.34,28.4,1.97),(.34,28.4,1.97),(.34,29.5,1.97),(-.34,29.5,1.97),'dark'); k.spin(n,np.zeros(3),ry=a); k.move(n,(0,0,TZ))
        [k.tube([(math.sin(a)*r,y,TZ+math.cos(a)*r) for r,y in((2.08,26.8),(1.58,31.),(.98,35.6),(.14,40.4))],.05,'bronzed',n=4) for a in np.linspace(0,2*PI,9)[:-1]]
    n=len(k.P); k.cube(-.09,.09,40.3,42.7,-.09,.09,'gold',False); k.cube(-.60,.60,41.7,41.88,-.08,.08,'gold',False); k.move(n,(0,0,TZ)); (None if k.far else (k.ball((0,40.5,TZ),.26,'gold',n=10),[k.ball((x,y,TZ),.13,'gold',n=7) for x,y in((-.62,41.79),(.62,41.79),(0,42.75))]))
    for i in range(3): k.bbox(-3.2+i*.35,3.2-i*.35,0,.10+i*.012,z1+.0,z1+1.7-i*.45,st,.0) if i==0 else None
def churchglass(k):
    k.__class__=CH
    for s in(-1,1):
        for i,(a,b) in enumerate(bays(k)): c=(a+b)/2; to=side(s); gwin(k,-s*c,*NW,(lambda u,v,w,to=to:to(u,v,.24)),i%2)
    gwin(k,0,*AWN,(lambda u,v,w:back(CZ0)(u,v,.26)),0,'glassa'); gwin(k,0,*TWN,(lambda u,v,w:front(TZ+TW)(u,v,.24)),0)
def churchin(k):
    k.__class__=CH; st='stonep'
    inn=lambda s:(lambda u,v,w:(s*(CW-.45+0*w),v,u*s))
    for s in(-1,1): # inner side of the long walls
        for i,(a,b) in enumerate(bays(k)):
            c=(a+b)/2; to=inn(s); u0,u1=sorted((s*a,s*b)); k.wall(u0,u1,0,HH,(lambda u,v,w,to=to:to(u,v,w)),st,[(s*c,*NW)],0.,back=False); k.hood(s*c,NW[0]+.06,NW[2],(lambda u,v,w,s=s:(s*(CW-.45)+s*w,v,u*s)),.12,st,NW[1])
            G=[(s*c-NW[0],NW[1]),(s*c+NW[0],NW[1])]+arch(s*c,NW[0],NW[2],k.pick(9,3)); k.add('glassn',[(s*(CW-.25),v,u*s) for u,v in G],[list(range(len(G)))]); ap=NW[2]+NW[0]*S3; k.P[-1]['uv']=[((i%2)*STW+STW*(.035+.93*(1-(u-s*c+NW[0])/(2*NW[0]))),.014+.97*(v-NW[1])/(ap-NW[1])) for u,v in G]
            A=[(s*c+NW[0],NW[1])]+arch(s*c,NW[0],NW[2],k.pick(9,3))+[(s*c-NW[0],NW[1])]
            for p,q in zip(A,A[1:]): k.add(st,[(s*(CW-.45),p[1],p[0]*s),(s*(CW-.45),q[1],q[0]*s),(s*(CW-.24),q[1],q[0]*s),(s*(CW-.24),p[1],p[0]*s)],[[3,2,1,0]])
            k.add(st,[(s*(CW-.45),NW[1],s*(s*c)-s*NW[0]),(s*(CW-.45),NW[1],s*(s*c)+s*NW[0]),(s*(CW-.24),NW[1],s*(s*c)+s*NW[0]),(s*(CW-.24),NW[1],s*(s*c)-s*NW[0])],[[0,1,2,3]])
            if not(i==4 and s>0): R0,R1,T0,T1=(s*(CW+.1),HH-.02,a),(s*(CW+.1),HH-.02,b),(0,RG-.05,a),(0,RG-.05,b); k.add('woodvd',[R0,R1,T1,T0] if s>0 else [R1,R0,T0,T1],[[0,1,2,3]])
        k.cube(*sorted((s*(CW-.75),s*(CW-.40))),0,.85,CZ0+.4,CZ1-.3,st,False); k.cube(*sorted((s*(CW-.70),s*(CW-.40))),HH-.35,HH,CZ0+.4,CZ1-.3,st,False)
    # end walls
    to=(lambda u,v,w:(u,v,CZ0+.42)); k.wall(-CW,CW,0,HH,to,st,[(0,*AWN)],0.,back=False,n=13); k.poly3([(-CW,HH),(CW,HH),(0,RG)],(lambda a,b:to(a,b,0)),st); k.hood(0,AWN[0]+.08,AWN[2],(lambda u,v,w:(u,v,CZ0+.42-w)),.20,st,AWN[1],13); G=[(-AWN[0],AWN[1]),(AWN[0],AWN[1])]+arch(0,AWN[0],AWN[2],k.pick(13,4)); ap=AWN[2]+AWN[0]*S3; k.add('glassa',[(u,v,CZ0+.27) for u,v in G],[list(range(len(G)))]); k.P[-1]['uv']=[(.018+.964*(1-(u+AWN[0])/(2*AWN[0])),.016+.965*(v-AWN[1])/(ap-AWN[1])) for u,v in G]
    A=[(AWN[0],AWN[1])]+arch(0,AWN[0],AWN[2],k.pick(13,4))+[(-AWN[0],AWN[1])]; [k.add(st,[(p[0],p[1],CZ0+.42),(q[0],q[1],CZ0+.42),(q[0],q[1],CZ0+.26),(p[0],p[1],CZ0+.26)],[[3,2,1,0]]) for p,q in zip(A,A[1:])]; k.quad((-AWN[0],AWN[1],CZ0+.42),(AWN[0],AWN[1],CZ0+.42),(AWN[0],AWN[1],CZ0+.26),(-AWN[0],AWN[1],CZ0+.26),st)
    zf=CZ1-.02; to=(lambda u,v,w:(-u,v,zf)); [k.poly3(P,(lambda a,b:to(a,b,0)),st) for P in([(-CW,0),(-DW,0),(-DW,DHH),(-DW,HH),(-CW,HH)],[(DW,0),(CW,0),(CW,HH),(DW,HH),(DW,DHH)],[(-DW,DHH),(DW,DHH),(DW,HH),(-DW,HH)],[(-CW,HH),(CW,HH),(0,RG)])]; k.hood(0,DW+.12,DHH-.05,(lambda u,v,w:(-u,v,zf+w)),.17,st,0.)
    if not k.far: # an organ loft over the door: pipes
        k.bbox(-3.6,3.6,8.2,8.5,CZ1-1.35,CZ1-.05,'woodd',.03,False); [k.bbox(x-.06,x+.06,8.5,9.3,CZ1-1.33,CZ1-1.21,'woodd',.02) for x in np.linspace(-3.5,3.5,15)]; k.bbox(-3.6,3.6,9.3,9.4,CZ1-1.38,CZ1-1.16,'woodd',.02,False)
        for i in range(17): x=(i-8)*.36; h=2.2+2.6*(1-abs(i-8)/8)**.7*(1 if i%2 else .82); k.lathe([(.06,8.5),(.145,8.95),(.145,8.95+h),(.12,8.95+h)],x,CZ1-.45-.12*(i%2),'steel',n=8,col='#9a92a0')
    # floor, carpet, steps
    for a,b in bays(k): [k.quad((x,.165,b),(x+6,.165,b),(x+6,.165,a),(x,.165,a),'pave') for x in(-9,-3,3)]
    k.quad((-3,.165,CZ1+7.2),(3,.165,CZ1+7.2),(3,.165,CZ1),(-3,.165,CZ1),'pave'); z=np.linspace(CZ0+6,CZ1+7,k.pick(9,3)); w=[1.35+.05*math.sin(i*2.1) for i in range(len(z))]; [k.quad((-w[i+1],.19,z[i+1]),(w[i+1],.19,z[i+1]),(w[i],.19,z[i]),(-w[i],.19,z[i]),'cloth') for i in range(len(z)-1)]
    k.bbox(-4,4,.14,.48,CZ0+.4,CZ0+5.4,st,.04); k.bbox(-4.3,4.3,.14,.32,CZ0+.4,CZ0+5.75,st,.04)
    # pillars: a core with four thin shafts, pointed arches between them
    zs=[CZ0+BZ*i for i in range(1,5)]
    for s in(-1,1):
        for z in zs:
            x=s*4.7
            if k.far: k.lathe([(.62,0),(.46,.8),(.44,8.4),(.66,9.0)],x,z,st,n=6); continue
            k.lathe([(.78,.14),(.78,.42),(.66,.50),(.66,.62),(.54,.74),(.40,.86),(.40,8.2),(.46,8.28),(.44,8.40),(.72,8.95),(.76,9.10)],x,z,st,n=16); [k.lathe([(.20,.60),(.13,.80),(.12,8.25),(.17,8.32),(.15,8.42),(.24,8.80)],x+.42*math.sin(a),z+.42*math.cos(a),st,n=8) for a in np.linspace(0,2*PI,5)[:-1]]
        P=[CZ0+.45]+zs+[CZ1-.05]
        for a,b in zip(P,P[1:]): # arcade
            c=(a+b)/2; hw=(b-a)/2; f=min(1.,BZ/2/hw)
            for r0,wd,hh in((0.,.30,.42),(.30,.17,.26)) if not k.far else ((0.,.28,.40),):
                n=k.pick(9,3); A=[(q,9.0+(v-9.0)*f*.80+r0*0) for q,v in arch(c,hw,9.0,n)]; k.path([(-wd,0),(-wd,-hh),(wd,-hh),(wd,0)][::-1],[(q,v+(-.0 if not r0 else -hh-.12)) for q,v in A],st); p=k.P[-1]; V=p['V'].copy(); p['V']=np.c_[V[:,2]+s*4.7,V[:,1],V[:,0]]; p['F']=[f_[::-1] for f_ in p['F']]
    # open timber roof
    for i in range(1,6):
        z=CZ0+BZ*i; k.cube(-CW+.3,CW-.3,HH-.25,HH+.12,z-.17,z+.17,'woodd',False); [k.tube([(s*8.9,HH,z),(0,RG-.35,z)],.17,'woodd',n=4) for s in(-1,1)]
        if k.far: continue
        k.cube(-.15,.15,HH,RG-.3,z-.13,z+.13,'woodvd',False); k.cube(-4.3,4.3,HH+3.3,HH+3.6,z-.12,z+.12,'woodd',False)
        for s in(-1,1): k.tube([(s*(CW-.5),HH-2.6,z),(s*(CW-1.0),HH-1.3,z),(s*(CW-2.2),HH-.35,z)],.13,'woodd',n=6); k.tube([(s*2.6,HH+.1,z),(s*4.2,HH+3.3,z)],.10,'woodd',n=5)
        k.lathe([(.03,HH-3.4),(.03,HH-.2)],0,z,'irond',n=4) if i in(2,4) else None
        if i in(2,4): # a wheel of candles
            y=HH-3.5; k.path([(-.05,-.06),(-.05,.06),(.05,.06),(.05,-.06)],[(1.15*math.cos(t),1.15*math.sin(t)) for t in np.linspace(0,2*PI,19)[:-1]],'irond',closed=True); p=k.P[-1]; V=p['V'].copy(); p['V']=np.c_[V[:,0],V[:,2]+y,-V[:,1]+z]
            for j in range(6): a=2*PI*j/6; q=(1.15*math.sin(a),1.15*math.cos(a)); k.tube([(0,y+1.3,z),(q[0],y,z+q[1])],.018,'irond',n=3,caps=False); k.lathe([(.05,y),(.05,y+.26),(0,y+.28)],q[0],z+q[1],'wax',n=6); k.lathe([(.0,y+.28),(.030,y+.34),(.0,y+.46)],q[0],z+q[1],'flame',n=5,glow=1.)
    if not k.far: [k.cube(*sorted((s*(6.0-.09),s*(6.0+.09))),HH+2.2,HH+2.42,CZ0+.4,CZ1,'woodvd',False) for s in(-1,1)]
    # the altar: a stone tomb with a cloth, candles
    z0,z1=CZ0+1.6,CZ0+3.6; 
    if k.far: k.cube(-1.9,1.9,.48,1.62,z0,z1,st); return
    k.bbox(-1.95,1.95,.48,.68,z0-.05,z1+.05,st,.04); k.bbox(-1.7,1.7,.68,1.40,z0+.2,z1-.2,st,.03); k.bbox(-1.98,1.98,1.40,1.60,z0-.08,z1+.08,st,.05,False)
    for x in(-1.55,-.78,0,.78,1.55): k.lathe([(.10,.68),(.10,.76),(.065,.82),(.065,1.24),(.11,1.34),(.11,1.40)],x,z1-.14,st,n=9)
    for x in(-1.16,-.39,.39,1.16): k.poly3([(x-.24,.80),(x+.24,.80)]+arch(x,.24,1.02,6),(lambda u,v:(u,v,z1-.185)),'stoneDp')
    k.quad((-.85,1.606,z1+.09),(.85,1.606,z1+.09),(.85,1.606,z0-.09),(-.85,1.606,z0-.09),'cloth'); X=[-.85,-.6,-.3,0,.3,.6,.85]; Y=[.86,.80,.84,.78,.83,.79,.85]; [k.add('cloth',[(X[i],Y[i],z1+.10+.02*(i%2)),(X[i+1],Y[i+1],z1+.10+.02*((i+1)%2)),(X[i+1],1.606,z1+.09),(X[i],1.606,z1+.09)],[[0,1,2,3],[3,2,1,0]]) for i in range(6)]
    for x,q in((-1.55,.42),(-1.30,.30),(1.55,.40),(1.28,.26),(-1.02,.18)): k.lathe([(.09,1.60),(.05,1.62),(.045,1.60+q),(0,1.61+q)],x,(z0+z1)/2-.3+.25*math.sin(x*9),'wax',n=8); k.lathe([(.0,1.61+q),(.028,1.67+q),(.0,1.78+q)],x,(z0+z1)/2-.3+.25*math.sin(x*9),'flame',n=5,glow=1.)
    k.lathe([(.16,1.61),(.17,1.64),(.04,1.70),(.035,1.86),(.07,1.90),(.15,2.02),(.17,2.18),(.155,2.18),(.13,2.04),(0,1.94)],.0,(z0+z1)/2-.2,'gold',n=14)
    for s in(-1,1): # banners on the pillars
        for z in(zs[1],zs[2]): x=s*4.12; k.add('cloth',[(x,7.6,z-.42),(x,7.6,z+.42),(x-s*.03,4.6,z+.42),(x-s*.03,4.1,z),(x-s*.03,4.6,z-.42)],[[0,1,2,3,4],[4,3,2,1,0]]); k.tube([(x,7.62,z-.5),(x,7.62,z+.5)],.03,'gold',n=5)
def lathex(k,pts,n,mat,sx=1.,sz=1.): k.lathe(pts,0,0,mat,n=n); p=k.P[-1]; p['V']=p['V']*[sx,1,sz]
def angel(k): # stands with bowed head and folded wings on a pedestal
    if k.far: k.cube(-.32,.32,0,.62,-.32,.32,'stat'); k.lathe([(.27,.62),(.18,1.3),(.20,1.75),(.10,1.95),(.11,2.15),(0,2.25)],0,0,'stat',n=7); [k.add('stat',[(s*.05,1.95,-.12),(s*.34,2.2,-.2),(s*.36,1.4,-.24),(s*.12,.72,-.2)],[[0,1,2,3],[3,2,1,0]]) for s in(-1,1)]; return
    k.bbox(-.38,.38,0,.14,-.38,.38,'stat',.02); k.bbox(-.30,.30,.14,.56,-.30,.30,'stat',.02); k.bbox(-.35,.35,.56,.64,-.35,.35,'stat',.02,False); n=22; V=[];F=[]; prof=[(.27,.64,0),(.245,.80,0),(.205,1.10,0),(.17,1.36,.0),(.145,1.50,.0),(.165,1.66,.01),(.185,1.80,.0),(.165,1.90,-.01),(.075,1.96,-.0),(.055,2.02,.02)]
    for j,(r,y,oz) in enumerate(prof):
        for i in range(n): a=2*PI*i/n; f=max(0,1-(y-.64)/.80); w=1+.10*f*math.cos(a*9+j*.25)+.04*f*math.sin(a*5); V.append((math.sin(a)*r*w*1.08,y,math.cos(a)*r*w*.80+oz))
    k.add('stat',V,[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(len(prof)-1) for i in range(n)],smooth=True); k.ball((0,2.13,.045),(.088,.112,.098),'stat',n=14); k.ball((0,2.155,.005),(.102,.112,.105),'stat',n=14); k.tube([(-.09,2.10,.0),(-.115,1.98,-.02),(-.10,1.86,-.06)],[.045,.04,.025],'stat',n=7); k.tube([(.09,2.10,.0),(.115,1.98,-.02),(.10,1.86,-.06)],[.045,.04,.025],'stat',n=7)
    for s in(-1,1):
        k.tube([(s*.18,1.83,.0),(s*.235,1.66,.05),(s*.215,1.54,.12),(s*.12,1.60,.20),(s*.02,1.70,.215)],[.055,.052,.046,.036,.028],'stat',n=8); k.tube([(s*.25,1.62,.06),(s*.24,1.46,.05),(s*.20,1.36,.05)],[.06,.05,.02],'stat',n=7) # wide sleeve
        L=[(0.05,1.62),(.10,1.90),(.22,2.14),(.34,2.20),(.42,2.06),(.43,1.80),(.39,1.45),(.30,1.08),(.21,.80),(.16,.90),(.11,1.20)]; q=len(k.P); k.prism(L if s>0 else [(-x,y) for x,y in L[::-1]],-.245,-.19,'stat'); 
        for t in range(3):
            m=5+t
            for i in range(m): u=i/(m-1); x0=.13+.24*u*(1-.12*t); y0=(2.06-.34*t)-.16*u*0-.10*(1-u); l=(.42,.52,.62)[t]*(1-.25*(1-u)); a=(.10-.24*(1-u)); P=[(x0+math.sin(a)*l*w+math.cos(a)*v*.036,y0-math.cos(a)*l*w+math.sin(a)*v*.036) for w,v in((0,-.8),(.6,-1),(.9,-.6),(1.,0),(.9,.6),(.6,1),(0,.8))]; P=P if s>0 else [(-x,y) for x,y in P[::-1]]; k.prism(P,-.30-.0*t-.012*(2-t),-.244,'stat',skip=(1,)); k.prism(P,-.191,-.165+.008*t*-1,'stat',skip=(0,))
def monument(k): # a great bat on a column
    if k.far: k.cube(-2.5,2.5,0,2,-2.5,2.5,'stonep'); k.cube(-1.5,1.5,2,4.2,-1.5,1.5,'stonep'); k.lathe([(.72,4.2),(.52,11.2),(.9,11.6)],0,0,'stonep',n=7); k.cube(-.42,.42,11.6,13.3,-.35,.35,'bronze'); [k.add('bronze',[(s*.3,12.6,0),(s*2.6,13.9,-.3),(s*4.6,13.0,-.4),(s*4.2,11.5,-.4),(s*2.6,11.9,-.3),(s*.3,11.8,0)],[[0,1,2,3,4,5],[5,4,3,2,1,0]]) for s in(-1,1)]; return
    k.bbox(-2.5,2.5,0,.42,-2.5,2.5,'stonep',.05); k.bbox(-2.15,2.15,.42,.80,-2.15,2.15,'stonep',.05); k.bbox(-1.85,1.85,.80,1.92,-1.85,1.85,'stonep',.04); k.bbox(-2.0,2.0,1.92,2.10,-2.0,2.0,'stonep',.05,False); k.bbox(-1.30,1.30,2.10,3.72,-1.30,1.30,'stonep',.04); k.bbox(-1.48,1.48,3.72,3.92,-1.48,1.48,'stonep',.05,False); k.bbox(-1.0,1.0,3.92,4.25,-1.0,1.0,'stonep',.05)
    for i in range(4):
        n=len(k.P); k.bbox(-.95,.95,2.36,3.46,1.28,1.36,'bronzed',.03); k.bbox(-.82,.82,2.49,3.33,1.35,1.375,'bronze',.01); [k.box(-.6+.1*(j%2),.6-.1*(j%2),3.12-j*.16,3.17-j*.16,1.37,1.385,'bronzed') for j in range(4)]; k.lathe([(0,0),(.34,0),(.36,.05),(.24,.10),(0,.08)],0,0,'bronzed',n=14); p=k.P[-1]; V=p['V'].copy(); p['V']=np.c_[V[:,0],1.36-V[:,2],V[:,1]+1.85]; k.spin(n,np.zeros(3),ry=i*PI/2)
        k.lathe([(.24,.8),(.20,.95),(.13,1.05),(.24,1.35),(.27,1.55),(.16,1.75),(.10,1.80),(.20,1.92)],1.95*(1 if i in(0,1) else -1),1.95*(1 if i in(0,3) else -1),'stonep',n=10)
    k.lathe([(.98,4.25),(.98,4.42),(.86,4.50),(.86,4.62),(.74,4.72)],0,0,'stonep',n=20); m=24; V=[];F=[]; ys=[4.7,6.5,8.5,10.6]; rs=[.70,.66,.60,.54]
    for r,y in zip(rs,ys): V+=[((r*(1-.07*(i%2)))*math.sin(2*PI*i/m),y,(r*(1-.07*(i%2)))*math.cos(2*PI*i/m)) for i in range(m)]
    k.add('stonep',V,[[j*m+i,j*m+(i+1)%m,(j+1)*m+(i+1)%m,(j+1)*m+i] for j in range(3) for i in range(m)]); k.lathe([(.54,10.6),(.64,10.68),(.56,10.78),(.60,10.95),(.86,11.32),(1.0,11.40),(1.0,11.62),(0,11.66)],0,0,'stonep',n=20)
    k.lathe([(.80,11.62),(.74,11.80),(.30,11.95)],0,0,'bronzed',n=16); q=len(k.P); k.lathe([(.0,11.72),(.16,11.78),(.30,12.05),(.40,12.45),(.42,12.80),(.34,13.12),(.22,13.30),(.18,13.38)],0,0,'bronze',n=16); k.ball((0,13.58,.06),(.27,.25,.27),'bronze',n=16); k.ball((0,13.50,.28),(.14,.11,.14),'bronze',n=10); [k.add('bronze',[(s*.07,13.72,.10),(s*.28,13.66,.02),(s*.24,14.20,-.02),(s*.17,13.70,-.06)],[f if s>0 else f[::-1] for f in([0,1,2],[1,3,2],[3,0,2])]) for s in(-1,1)]; [k.ball((s*.10,13.62,.29),.035,'gold',n=6) for s in(-1,1)]; [k.add('bronze',[(s*.03,13.44,.40),(s*.08,13.45,.38),(s*.055,13.32,.40)],[[0,1,2],[2,1,0]]) for s in(-1,1)]
    for s in(-1,1): # wings: arm, long fingers, skin between them
        W=(s*1.45,13.25,.05); E=(s*2.35,14.05,-.10); T=[(s*4.75,13.35,-.55),(s*4.20,12.05,-.45),(s*3.05,11.50,-.25),(s*1.75,11.45,-.05)]; k.tube([(s*.30,12.95,0),W,E],[.15,.12,.11],'bronze',n=8); [k.tube([E,((E[0]+t[0])/2+s*.10,(E[1]+t[1])/2+.20,(E[2]+t[2])/2+.06),t],[.07,.05,.015],'bronze',n=6) for t in T]; k.tube([E,(E[0]+s*.05,E[1]+.32,E[2]+.10)],[.05,.01],'bronze',n=5)
        mid=lambda a,b,d=.30:tuple(np.array(a)*.5+np.array(b)*.5+np.array([0,d,0]))
        fan=[(s*4.75,13.35,-.55),mid(T[0],T[1],.18),T[1],mid(T[1],T[2],.22),T[2],mid(T[2],T[3],.22),T[3],(s*.95,11.95,.0),(s*.28,11.95,.0)]; hub=[E]*7+[W]*2; V=[E]+fan+[(s*.30,12.95,0),W]; F=[[0,i+1,i+2] for i in range(7)]+[[0,8,11],[11,8,9],[11,9,10]]
        for off in(.012,-.012): k.add('bronzed' if off<0 else 'bronze',[(x,y,z+off) for x,y,z in V],[f if (off>0)==(s<0) else f[::-1] for f in F],smooth=False)
        k.tube([(s*.16,11.95,.10),(s*.20,11.72,.22),(s*.14,11.64,.40)],[.09,.07,.03],'bronze',n=7)
for f,o in((church,dict(R=2.2)),(churchglass,dict(R=.5,ground=None,ao=0.)),(churchin,dict(R=2.6,ground=None,ao=.9)),(angel,dict(R=.5)),(monument,dict(R=1.2))): PARTS_[f.__name__]=(f,{**dict(R=1.1,ground=0.,ao=1.,crease=42.),**o},True,True,None)
if __name__=='__main__':
    import time; t=time.time(); build(sys.argv[1:] or ['church','churchglass','churchin','angel','monument']); print('PROPS %.1fs'%(time.time()-t))

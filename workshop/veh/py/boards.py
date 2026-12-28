# six different circuit boards: parts are placed at random, copper lines find their way from pin to pin.  boards.py side  -> out/board<side>.npz + pictures
import numpy as np, math, os, sys, heapq; from PIL import Image,ImageDraw,ImageFont,ImageFilter
B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/out/'; N=76; W=1.54; U=W/N; T=1536; K=T/W; side=int(sys.argv[1]); R=np.random.default_rng(4100+side*17+int(os.environ.get('SEED','0'))*991); ri=lambda a,b:int(R.integers(a,b+1))
AX=[((1,0,0),(0,1,0),(0,0,1)),((0,0,-1),(0,1,0),(1,0,0)),((-1,0,0),(0,1,0),(0,0,-1)),((0,0,1),(0,1,0),(-1,0,0)),((1,0,0),(0,0,-1),(0,1,0)),((1,0,0),(0,0,1),(0,-1,0))][side]; A=np.array(AX,float); DEP=.80; MID=np.array([0,.42,0])
def F_(z): return ImageFont.load_default(size=max(6,int(z*K)))
M={} # material -> lists of points, triangles, colours
def put(mat,P,F,col,ao=1.):
    P=np.asarray(P,float); m=M.setdefault(mat,[[],[],[],0]); m[0].append(P); m[1].append(np.asarray(F,int)+m[3]); m[2].append(np.repeat(np.array([[(c/255)**2.2 for c in col]]),len(P),0)); m[3]+=len(P)
def box(mat,x,y,z0,w,h,z1,col,b=.004,turn=0.):
    "a box with small bevels: middle x,y, sizes w,h, from height z0 to z1"
    H=np.array([w/2,h/2,(z1-z0)/2]); b=min(b,H.min()*.8); c=np.array([x,y,(z0+z1)/2]); P=[];F=[]
    def poly(Q):
        i=len(P); P.extend(Q); [F.append((i,i+k,i+k+1)) for k in range(1,len(Q)-1)]
    S=[-1,1]
    for a in range(3):
        u,v=(a+1)%3,(a+2)%3
        for s in S:
            Q=[]
            for p,q in((-1,-1),(1,-1),(1,1),(-1,1)): e=np.zeros(3); e[a]=s*H[a]; e[u]=p*(H[u]-b); e[v]=q*(H[v]-b); Q.append(e)
            poly(Q if s>0 else Q[::-1])
        for s in S:
            for t in S: # the edge along a
                Q=[]
                for k,(d1,d2) in((-1,(0,b)),(1,(0,b)),(1,(b,0)),(-1,(b,0))): e=np.zeros(3); e[a]=k*(H[a]-b); e[u]=s*(H[u]-d1); e[v]=t*(H[v]-d2); Q.append(e)
                poly(Q if s*t<0 else Q[::-1])
    for s in S:
        for t in S:
            for r in S: Q=[np.array([s*H[0],t*(H[1]-b),r*(H[2]-b)]),np.array([s*(H[0]-b),t*H[1],r*(H[2]-b)]),np.array([s*(H[0]-b),t*(H[1]-b),r*H[2]])]; poly(Q if s*t*r>0 else Q[::-1])
    P=np.array(P)
    if turn: q,s=math.cos(turn),math.sin(turn); P=np.stack([P[:,0]*q-P[:,1]*s,P[:,0]*s+P[:,1]*q,P[:,2]],-1)
    put(mat,P+c,F,col)
def rev(mat,x,y,prof,col,n=36,flat=(1.,1.)):
    "a turned shape: profile of (radius, height) from the outside bottom to the middle of the top; hard edge between two points when they are given twice"
    a=np.linspace(0,2*np.pi,n,endpoint=False)
    for (r0,z0),(r1,z1) in zip(prof[:-1],prof[1:]):
        P=np.concatenate([np.stack([x+r*np.cos(a)*flat[0],y+r*np.sin(a)*flat[1],0*a+z],-1) for r,z in((r0,z0),(r1,z1))]); i=np.arange(n); j=(i+1)%n; F=np.concatenate([np.stack([i,j,j+n],-1),np.stack([i,j+n,i+n],-1)]); put(mat,P,F,col)
def tube(mat,P,r,col,n=8,shut=False):
    P=np.asarray(P,float); T_=(np.roll(P,-1,0)-np.roll(P,1,0)) if shut else np.gradient(P,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True); Z=np.array([.13,.21,1.]); S=np.cross(T_,Z); S/=np.linalg.norm(S,axis=1,keepdims=True); Q=np.cross(S,T_); a=np.linspace(0,2*np.pi,n,endpoint=False); X=P[:,None]+r*(S[:,None]*np.cos(a)[None,:,None]+Q[:,None]*np.sin(a)[None,:,None]); m=len(P); i=np.arange(m*n).reshape(m,n); k=m if shut else m-1; i0=i[np.arange(k)]; i1=i[(np.arange(k)+1)%m]; F=np.concatenate([np.stack([i0,np.roll(i0,-1,1),np.roll(i1,-1,1)],-1).reshape(-1,3),np.stack([i0,np.roll(i1,-1,1),i1],-1).reshape(-1,3)]); put(mat,X.reshape(-1,3),F,col)
# pictures: colour, metal/height/light, print on the parts
SS=1; cim=Image.new('RGB',(T,T),(9,58,35)); cd=ImageDraw.Draw(cim); xim=Image.new('RGB',(T,T),(0,0,0)); xd=ImageDraw.Draw(xim); pim=Image.new('RGBA',(T,T),(0,0,0,0)); pd=ImageDraw.Draw(pim); sil=[]
px=lambda x,y:((x+W/2)*K,(W/2-y)*K)
def text(d,x,y,t,z,col,turn=0,bold=False):
    f=F_(z); l,o,r,b=f.getbbox(t); im=Image.new('L',(r-l+6,b-o+6),0); ImageDraw.Draw(im).text((3-l,3-o),t,font=f,fill=255,stroke_width=1 if bold else 0); im=im.rotate(turn,expand=True); X,Y=px(x,y); d._image.paste(col,(int(X-im.width/2),int(Y-im.height/2)),im)
def rect(d,x,y,w,h,**k): a=px(x-w/2,y+h/2); b=px(x+w/2,y-h/2); d.rectangle([a[0],a[1],b[0],b[1]],**k)
def disc(d,x,y,r,**k): X,Y=px(x,y); r*=K; d.ellipse([X-r,Y-r,X+r,Y+r],**k)
used=np.zeros((N,N),bool); HI=N; C=lambda i:(i-(N-1)/2)*U; PINS=[]; BIG=[]; made=[]
for i,j in((0,0),(0,N-1),(N-1,0),(N-1,N-1)): # the board is screwed to the frame
    pass
def place(p,q,gap,near=None):
    best=None
    for t in range(260):
        x,y=ri(2,N-p-2),ri(2,N-q-2); a=used[max(0,y-gap):y+q+gap,max(0,x-gap):x+p+gap]
        if a.any(): continue
        if near is None: best=(x,y); break
        d=math.hypot(x+p/2-near[0],y+q/2-near[1])
        if best is None or d<bd: best=(x,y); bd=d
    if best is None: return None
    x,y=best; used[y:y+q,x:x+p]=True; return x,y,(x+(p-1)/2-(N-1)/2)*U,(y+(q-1)/2-(N-1)/2)*U
def pinrow(x,y,p,q,sides,step=2,pad=(.010,.022),off=0):
    "pins round a part that covers the cells x..x+p, y..y+q"
    L=[]
    if 'n' in sides: L+=[(x+i,y+q,2) for i in range(off,p,step)]
    if 's' in sides: L+=[(x+i,y-1,6) for i in range(off,p,step)]
    if 'e' in sides: L+=[(x+p,y+j,0) for j in range(off,q,step)]
    if 'w' in sides: L+=[(x-1,y+j,4) for j in range(off,q,step)]
    for i,j,d in L:
        if 0<=i<N and 0<=j<N: used[j,i]=True; PINS.append((i,j,d,len(made)))
        w,h=(pad if d in(2,6) else pad[::-1]); X,Y=C(i),C(j); rect(cd,X,Y,w,h,fill=(236,196,112)); rect(xd,X,Y,w,h,fill=(255,150,0))
    return L
TIN=(196,198,202); GOLD=(236,190,104); BLK=(24,24,27)
def legs(L,z,r=.0085):
    for i,j,d in L:
        X,Y=C(i),C(j); dx,dy=((0,-1) if d==2 else (0,1) if d==6 else (-1,0) if d==0 else (1,0)); 
        w=(lambda a,b:(a,b) if dx==0 else (b,a)); box('tin',X+dx*.002,Y+dy*.002,0,*w(r,.015),.0045,TIN,.0012); box('tin',X+dx*.0115,Y+dy*.0115,.0015,*w(r,.0055),z*.55,TIN,.0012); box('tin',X+dx*.020,Y+dy*.020,z*.42,*w(r,.018),z*.55,TIN,.0012)
NAMES=['VAMP','NOX','CRYPT','FANG','BAT','LUNA','DUSK','OMEN','RAVEN','TOMB']
def code(): return NAMES[ri(0,9)]+'-'+str(ri(10,999))
def ref(x,y,p,q,t,turn=0): text(cd,C(x)+(p-1)*U/2,C(y+q)+.022,t,.021,(222,232,222))
def silk(x,y,p,q,g=.35): X0,Y0,X1,Y1=C(x)-U*(.5+g),C(y)-U*(.5+g),C(x+p-1)+U*(.5+g),C(y+q-1)+U*(.5+g); a=px(X0,Y1); b=px(X1,Y0); cd.rectangle([a[0],a[1],b[0],b[1]],outline=(214,226,216),width=3)
cnt={}
def nr(k): cnt[k]=cnt.get(k,0)+1; return k+str(cnt[k]+side*20)
def big(X,Y,w,h,z): BIG.append((X,Y,w/2,h/2,z))
def smallcap(x,y,turn,col=(178,142,98),s=1.):
    a,b=(.020*s,.0105*s) if not turn else (.0105*s,.020*s); box('chip',x,y,0,a*.56 if not turn else a,b if not turn else b*.56,.0105*s,col,.0012)
    for k in(-1,1): e=k*.0078*s; box('tin',x+(e if not turn else 0),y+(0 if not turn else e),0,(.0052*s if not turn else a),(b if not turn else .0052*s),.0108*s,TIN,.0012)
def cpu(p=26,q=24,**k):
    o=place(p,q,2); 
    if not o: return
    x,y,X,Y=o; w,h=p*U,q*U; silk(x,y,p,q); pinrow(x,y,p,q,'nsew',2); box('chip',X,Y,0,w-.01,h-.01,.012,(16,86,52),.003); s=.80; box('spread',X,Y,.012,w*s,h*s,.022,(150,152,158),.004); box('spread',X,Y,.022,w*(s-.10),h*(s-.10),.036,(188,190,196),.007); n=NAMES[ri(0,9)]
    text(pd,X,Y+h*.17,n+' '+str(ri(2,9)),.056,(52,54,60,255),bold=True); text(pd,X,Y+.012,'%d CORES  %d.%d GHz'%(2**ri(3,6),ri(5,9),ri(0,9)),.022,(70,72,78,255)); text(pd,X,Y-h*.14,'MADE AT NIGHT',.020,(70,72,78,255)); text(pd,X,Y-h*.23,'%04d-%05d'%(ri(1000,9999),ri(10000,99999)),.018,(80,82,88,255)); big(X,Y,w*s,h*s,.036)
    for t in np.linspace(-.42,.42,9):
        for e in(-1,1):
            if R.random()<.8: smallcap(X+t*w,Y+e*h*.452,0,s=.75)
            if R.random()<.8: smallcap(X+e*w*.452,Y+t*h,1,s=.75)
    made.append((X,Y,p,q)); return X,Y,x,y
def gpu(p=22,q=22):
    o=place(p,q,2)
    if not o: return
    x,y,X,Y=o; w,h=p*U,q*U; silk(x,y,p,q); pinrow(x,y,p,q,'nsew',2); box('chip',X,Y,0,w-.01,h-.01,.012,(18,92,56),.003); box('tin',X,Y,.012,w*.86,h*.86,.0145,(120,122,126),.001); box('chip',X,Y,.0125,w*.78,h*.78,.0152,(18,92,56),.001); box('die',X,Y,.012,w*.46,h*.42,.026,(96,104,128),.002,turn=0); text(pd,X-w*.27,Y-h*.32,code(),.018,(222,230,222,255)); big(X,Y,w*.46,h*.42,.026)
    for t in np.linspace(-.30,.30,7):
        for e in(-1,1): smallcap(X+t*w,Y+e*h*.30,0,s=.72); smallcap(X+e*w*.33,Y+t*h*.7,1,s=.72)
    made.append((X,Y,p,q)); return X,Y,x,y
def qfp(p,q=None,st=2):
    q=q or p; o=place(p,q,3)
    if not o: return
    x,y,X,Y=o; w,h=p*U,q*U; L=pinrow(x,y,p,q,'nsew',st); legs(L,.030); box('chip',X,Y,.004,w-.012,h-.012,.030,BLK,.005); t=code(); text(pd,X,Y+h*.12,t,min(.050,w*.17),(188,192,190,255)); text(pd,X,Y-h*.10,'%d%s%d'%(ri(100,999),'ABCDEF'[ri(0,5)],ri(10,99)),min(.034,w*.11),(150,154,152,255)); disc(pd,X-w*.36,Y+h*.36,.012,fill=(64,64,68,255)); ref(x-1,y,p,q+1,nr('U')); big(X,Y,w,h,.030); made.append((X,Y,p,q)); return X,Y,x,y
def soic(p,q,sides='ew',st=2,near=None):
    o=place(p,q,3,near)
    if not o: return
    x,y,X,Y=o; w,h=p*U,q*U; L=pinrow(x,y,p,q,sides,st); legs(L,.028); box('chip',X,Y,.004,w-.012,h-.004,.028,BLK,.005); tall=h>w; text(pd,X,Y,code(),min(.036,min(w,h)*.24),(180,184,182,255),90 if tall else 0); disc(pd,X-w*.30,Y+h*.38,.008,fill=(70,70,74,255)); ref(x,y,p,q+1,nr('U')); big(X,Y,w,h,.028); made.append((X,Y,p,q)); return X,Y,x,y
def sink(p,q,h_=.082,col=(40,42,48)):
    o=place(p,q,2)
    if not o: return
    x,y,X,Y=o; w,h=p*U,q*U; pinrow(x,y,p,q,'nsew',3); box('fin',X,Y,.006,w-.006,h-.006,.026,col,.003); n=max(5,int(w/.026)); 
    for i in range(n): xx=X-w/2+.010+(w-.020)*i/(n-1); box('fin',xx,Y,.024,.0088,h-.010,h_,col,.0016)
    for e in(-1,1): rev('spread',X+e*w*.40,Y-e*h*.40,[(.017,.08),(.017,h_+.006),(.013,h_+.009),(.0,h_+.009)],(170,172,178),20)
    big(X,Y,w,h,h_*.93); made.append((X,Y,p,q)); return X,Y,x,y
def ecap(near=None,h_=None):
    o=place(6,6,1,near)
    if not o: return
    x,y,X,Y=o; w=6*U; h_=h_ or R.uniform(.066,.086); r=.0535; pinrow(x,y,6,6,'ew',9,off=2); box('chip',X,Y,0,w-.006,w-.006,.012,(22,22,26),.010); rev('spread',X,Y,[(r*.97,.010),(r,.013),(r,.013),(r,.020),(r,.020),(r*.93,.0225),(r*.93,.0225),(r,.026),(r,.026),(r,h_-.005),(r,h_-.005),(r*.92,h_),(r*.92,h_),(r*.88,h_-.0025),(r*.88,h_-.0025),(0,h_-.0025)],(196,198,204)); X_,Y_=px(X,Y); rr=r*.88*K; pd.chord([X_-rr,Y_-rr,X_+rr,Y_+rr],110,250,fill=(26,26,32,255)); text(pd,X+.012,Y+.014,str([100,220,330,470,680][ri(0,4)]),.024,(40,40,48,255)); text(pd,X+.012,Y-.014,str([16,25,35,6][ri(0,3)])+'V',.019,(40,40,48,255)); ref(x,y,6,6,nr('C')); big(X,Y,w*.8,w*.8,h_*.9); made.append((X,Y,6,6)); return X,Y,x,y
def tant(near=None):
    v=R.random()<.5; p,q=(3,5) if v else (5,3); o=place(p,q,1,near)
    if not o: return
    x,y,X,Y=o; pinrow(x,y,p,q,'ns' if v else 'ew',9,off=1); a,b=(p*U-.006,q*U-.016) if v else (p*U-.016,q*U-.006); col=[(232,150,30),(206,120,26),(30,32,38)][ri(0,2)]; box('chip',X,Y,.002,a,b,.034,col,.004); k=.36
    if v: rect(pd,X,Y+b*k,a,b*.17,fill=(110,40,16,255))
    else: rect(pd,X-a*k,Y,a*.17,b,fill=(110,40,16,255))
    text(pd,X,Y-(.006 if v else 0),str(ri(100,477)),.018,(90,40,16,255) if col[0]>60 else (190,190,190,255)); made.append((X,Y,p,q)); return X,Y,x,y
def choke(near=None):
    o=place(7,7,1,near)
    if not o: return
    x,y,X,Y=o; w=7*U; pinrow(x,y,7,7,'ew',9,off=3,pad=(.05,.024)); box('chip',X,Y,.002,w-.006,w-.006,.052,(58,60,66),.010); disc(pd,X,Y,w*.36,outline=(84,86,92,255),width=4); text(pd,X,Y,['1R0','R47','2R2','4R7','100'][ri(0,4)],.036,(206,208,210,255)); ref(x,y,7,7,nr('L')); big(X,Y,w,w,.050); made.append((X,Y,7,7)); return X,Y,x,y
def toroid():
    o=place(11,11,1)
    if not o: return
    x,y,X,Y=o; pinrow(x,y,11,11,'s',4,off=3); r1,r2=.078,.040; a=np.linspace(0,2*np.pi,49)[:-1]; b=np.linspace(0,2*np.pi,17)[:-1]; m=(r1+r2)/2; hw=(r1-r2)/2; A_,B_=np.meshgrid(a,b,indexing='ij'); cs,sn=np.cos(B_),np.sin(B_); sq=lambda t:np.sign(t)*np.abs(t)**.5; P=np.stack([X+(m+hw*sq(cs))*np.cos(A_),Y+(m+hw*sq(cs))*np.sin(A_),.036+.026*sq(sn)],-1); i=np.arange(48*16).reshape(48,16); j=np.roll(i,-1,0); F=np.concatenate([np.stack([i,j,np.roll(j,-1,1)],-1).reshape(-1,3),np.stack([i,np.roll(j,-1,1),np.roll(i,-1,1)],-1).reshape(-1,3)]); put('chip',P.reshape(-1,3),F,(214,190,80)); n=26; t=np.linspace(0,1,n*18+1)[:-1]; ph=2*np.pi*n*t; al=.35+t*(2*np.pi-.7)-np.pi/2+.35*0; hw2=hw+.0065; P=np.stack([X+(m+hw2*sq(np.cos(ph)))*np.cos(al),Y+(m+hw2*sq(np.cos(ph)))*np.sin(al),.036+.0325*sq(np.sin(ph))],-1); tube('copper',P,.0056,(206,104,52)); ref(x,y,11,11,nr('L')); big(X,Y,.15,.15,.062); made.append((X,Y,11,11)); return X,Y,x,y
def xtal(near=None):
    o=place(9,4,1,near)
    if not o: return
    x,y,X,Y=o; pinrow(x,y,9,4,'ew',9,off=1); w,h=9*U-.020,4*U-.010; a=np.linspace(-np.pi/2,np.pi/2,13); r=h/2; L=np.concatenate([np.stack([w/2-r+r*np.cos(a),r*np.sin(a)],-1),np.stack([-w/2+r-r*np.cos(a),-r*np.sin(a)],-1)]); n=len(L)
    for (s0,z0),(s1,z1) in zip([(1.06,.0),(1.06,.006),(1.,.006),(1.,.038),(.94,.043)],[(1.06,.006),(1.,.006),(1.,.038),(.94,.043),(.0,.043)]): P=np.concatenate([np.c_[X+L[:,0]*(s0 if s0 else 0),Y+L[:,1]*s0,np.full(n,z0)],np.c_[X+L[:,0]*s1,Y+L[:,1]*s1,np.full(n,z1)]]); i=np.arange(n); j=(i+1)%n; put('spread',P,np.concatenate([np.stack([i,j,j+n],-1),np.stack([i,j+n,i+n],-1)]),(196,198,204))
    text(pd,X,Y,'%d.000'%ri(8,40),.022,(60,62,68,255)); ref(x,y,9,4,nr('Y')); big(X,Y,w,h,.042); made.append((X,Y,9,4)); return X,Y,x,y
def shield(p,q):
    o=place(p,q,2)
    if not o: return
    x,y,X,Y=o; w,h=p*U,q*U; pinrow(x,y,p,q,'nsew',4,off=1); box('spread',X,Y,.0,w-.004,h-.004,.040,(186,188,194),.005); 
    for i in range(1,int(w/.05)):
        for j in range(1,int(h/.05)): disc(pd,X-w/2+i*w/int(w/.05),Y-h/2+j*h/int(h/.05),.0085,fill=(8,8,10,255))
    rect(pd,X+w*.12,Y-h*.02,w*.44,h*.34,fill=(236,236,230,255)); text(pd,X+w*.12,Y+h*.05,code(),.024,(20,20,24,255)); 
    for i in range(18): rect(pd,X+w*.12-w*.18+i*w*.0212,Y-h*.09,[.0014,.0026][ri(0,1)],h*.10,fill=(20,20,24,255))
    big(X,Y,w,h,.040); made.append((X,Y,p,q)); return X,Y,x,y
def coin():
    o=place(14,14,1)
    if not o: return
    x,y,X,Y=o; pinrow(x,y,14,14,'ns',9,off=6,pad=(.05,.03)); r=.122; rev('chip',X,Y,[(r+.018,0),(r+.018,.020),(r+.018,.020),(r+.006,.022)],(30,30,34),48); rev('spread',X,Y,[(r,.01),(r,.030),(r,.030),(r-.006,.037),(r-.006,.037),(r-.016,.037),(r-.016,.037),(r-.019,.041),(r-.019,.041),(0,.041)],(204,206,210),56); text(pd,X,Y+.034,'+',.070,(96,98,104,255)); text(pd,X,Y-.022,'NIGHT CELL',.023,(96,98,104,255)); text(pd,X,Y-.052,'3V  CR 666',.021,(96,98,104,255)); box('tin',X,Y+r*.98,.02,.05,.06,.046,TIN,.004); box('tin',X,Y-r*.98,.02,.05,.06,.046,TIN,.004); big(X,Y,.21,.21,.040); made.append((X,Y,14,14)); return X,Y,x,y
def conn(p,q):
    o=place(p,q,1)
    if not o: return
    x,y,X,Y=o; tall=q>p; w,h=p*U,q*U; pinrow(x,y,p,q,'ew' if tall else 'ns',2); box('chip',X,Y,0,w-.010,h-.004,.050,(226,222,206) if R.random()<.5 else (28,28,32),.004); n=(q if tall else p)//2
    for i in range(n): t=(i-(n-1)/2)*2*U; box('gold',X+(0 if tall else t),Y+(t if tall else 0),.0455,*((w*.52,.014) if tall else (.014,h*.52)),.0535,GOLD,.002)
    ref(x,y,p,q,nr('J')); big(X,Y,w,h,.050); made.append((X,Y,p,q)); return X,Y,x,y
def led(near=None):
    o=place(3,3,1,near)
    if not o: return
    x,y,X,Y=o; pinrow(x,y,3,3,'ew',9,off=1); box('chip',X,Y,0,.044,.040,.014,(232,232,226),.003); rev('glow',X,Y,[(.0165,.012),(.0165,.016),(.015,.022),(.010,.026),(0,.028)],(255,58,58),20); made.append((X,Y,3,3)); return X,Y,x,y
def tiny(n,near=None):
    for _ in range(n):
        v=R.random()<.5; p,q=(1,3) if v else (3,1); o=place(p,q,1,near)
        if not o: continue
        x,y,X,Y=o; pinrow(x,y,p,q,'ns' if v else 'ew',9); k=R.random()
        if k<.55: smallcap(X,Y,1 if v else 0,[(186,150,104),(150,112,76),(206,186,150)][ri(0,2)],1.55)
        else: a,b=(.034,.0165); a,b=(b,a) if v else (a,b); box('tin',X,Y,0,a,b,.0085,TIN,.0012); box('chip',X,Y,0,(b if v else a*.66),(b*.66*2 if v else b),.0098,(20,20,24),.0012); text(pd,X,Y,str([103,472,220,101,330][ri(0,4)]),.0125,(220,222,220,255),90 if v else 0)
        used[max(0,y-1):y+q+1,max(0,x-1):x+p+1]|=False
# ---- what is on which side
PLAN=[ # front, right, back, left, top, bottom
 lambda:(cpu(),soic(8,14),soic(8,14),toroid(),[ecap() for _ in range(3)],choke(),choke(),qfp(13),led(),led(),conn(5,18),xtal(),[tant() for _ in range(3)],tiny(20)),
 lambda:(sink(24,18),qfp(17,17),coin(),soic(16,8,'ns'),conn(24,5),[ecap() for _ in range(2)],xtal(),led(),[choke() for _ in range(2)],[tant() for _ in range(4)],soic(6,9),tiny(22)),
 lambda:(shield(20,15),gpu(20,20),soic(9,16),soic(9,16),[ecap() for _ in range(4)],led(),led(),toroid(),[tant() for _ in range(3)],qfp(11),tiny(22)),
 lambda:(gpu(24,24),[soic(8,13) for _ in range(3)],shield(13,11),ecap(),ecap(),led(),choke(),conn(18,5),xtal(),[tant() for _ in range(4)],tiny(24)),
 lambda:(qfp(20),sink(15,15,.074,(150,152,160)),conn(26,5),soic(7,12),soic(12,7,'ns'),toroid(),[ecap() for _ in range(3)],coin(),led(),led(),[tant() for _ in range(3)],tiny(20)),
 lambda:(cpu(22,22),sink(12,18),soic(8,14),qfp(12),[ecap() for _ in range(3)],led(),[choke() for _ in range(2)],[tant() for _ in range(3)],tiny(20))][side]
PLAN()
# ---- copper lines
D8=[(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)]
def free(x,y): return 0<=x<N and 0<=y<N and not used[y,x]
def route(s,d0,goal,limit=1500):
    "cheapest way with few bends; never sharper than 45 degrees"
    gx,gy=goal; Q=[(0,0,s[0],s[1],d0)]; G={(s[0],s[1]):0}; came={}; n=0; c=0
    while Q:
        f,_,x,y,d=heapq.heappop(Q); n+=1
        if n>limit: return None
        if (x,y)==(gx,gy):
            P=[(x,y)]
            while (x,y) in came: x,y=came[(x,y)]; P.append((x,y))
            return P[::-1]
        g=G[(x,y)]
        for t in(0,1,7):
            k=(d+t)%8; u,v=D8[k]; X,Y=x+u,y+v
            if (X,Y)!=(gx,gy) and not free(X,Y): continue
            if u and v and not free(x+u,y) and not free(x,y+v): continue
            h=g+math.hypot(u,v)+(.9 if t else 0); 
            if h<G.get((X,Y),1e9)-1e-6: G[(X,Y)]=h; came[(X,Y)]=(x,y); c+=1; dx,dy=abs(gx-X),abs(gy-Y); heapq.heappush(Q,(h+max(dx,dy)+.41*min(dx,dy),c,X,Y,k))
    return None
ways=[]; P_=list(PINS); R.shuffle(P_); done=set(); nets=[]
for a,(x,y,d,o) in enumerate(P_):
    x,y,d,o=int(x),int(y),int(d),int(o); L=[(abs(x-q[0])+abs(y-q[1])+R.random()*14,b) for b,q in enumerate(P_) if int(q[3])!=o]; L.sort(); nets.append((L[0][0] if L else 99,a,[b for _,b in L[:4]]))
nets.sort()
for _,a,L in nets:
    if a in done: continue
    x,y,d,o=[int(v) for v in P_[a]]; ok=None
    if R.random()<.72:
        for b in L:
            if b in done: continue
            q=[int(v) for v in P_[b]]; used[q[1],q[0]]=False; ok=route((x,y),d,(q[0],q[1])); used[q[1],q[0]]=True
            if ok: done.add(b); break
    if not ok: # to a through hole somewhere near
        for t in range(6):
            u,v=x+D8[d][0]*ri(3,15)+ri(-7,7),y+D8[d][1]*ri(3,15)+ri(-7,7)
            if free(u,v) and 1<u<N-2 and 1<v<N-2:
                ok=route((x,y),d,(u,v),600)
                if ok: break
        end=True
    else: end=False
    if ok:
        done.add(a)
        for i,j in ok: used[j,i]=True
        ways.append((ok,end,len(ok)))
for _ in range(70): # lines between two holes
    x,y=ri(1,N-2),ri(1,N-2)
    if not free(x,y): continue
    u,v=x+ri(-16,16),y+ri(-16,16)
    if not(1<u<N-2 and 1<v<N-2 and free(u,v)) or abs(u-x)+abs(v-y)<5: continue
    used[y,x]=True; ok=route((x,y),ri(0,7),(u,v),900)
    if ok:
        for i,j in ok: used[j,i]=True
        ways.append((ok,2,len(ok)))
    else: used[y,x]=False
# copper areas in what is left, with a gap round everything
from scipy.ndimage import distance_transform_edt as edt,label
def draw(d,P,w,col):
    Q=[px(C(i),C(j)) for i,j in P]; d.line(Q,fill=col,width=int(w*K),joint='curve'); [d.ellipse([a-w*K/2,b-w*K/2,a+w*K/2,b+w*K/2],fill=col) for a,b in(Q[0],Q[-1])]
tr=Image.new('L',(T,T),0); td=ImageDraw.Draw(tr)
for P,e,n in ways: draw(td,P,.0095,255)
for m in made: rect(td,m[0],m[1],(m[2]+1)*U,(m[3]+1)*U,fill=255)
for i,j,d,o in PINS: disc(td,C(i),C(j),.016,fill=255)
far=edt(np.asarray(tr)==0)/K; pour=(far>.013); e=np.arange(T); pour[(e<.02*K)|(e>T-.02*K)]=False; pour[:,(e<.02*K)|(e>T-.02*K)]=False; l,n=label(pour); sz=np.bincount(l.ravel()); pour=pour&(sz[l]>1400); yy,xx=np.mgrid[:T,:T]; ha=((xx+yy)%22<7)|((xx-yy)%22<7); pn=l%3==1; pour=pour&(~pn|ha)
base=np.asarray(cim).copy(); X=np.asarray(xim).copy(); g=np.all(base==(9,58,35),-1)&pour; base[g]=(14,86,50); X[g,1]=np.maximum(X[g,1],70); cim=Image.fromarray(base); xim=Image.fromarray(X); cd=ImageDraw.Draw(cim); xd=ImageDraw.Draw(xim)
GR=[(34,142,80),(28,122,68),(44,160,92)]
for q,(P,e,n) in enumerate(ways):
    hot=n>9 and R.random()<.16; w=.0085 if R.random()<.88 else .0125; draw(xd,P,w,(0,110,255 if hot else 0)); draw(cd,P,w,(90,255,160) if hot else GR[ri(0,2)])
    for k,(i,j) in enumerate((P[0],P[-1])):
        if (k==1 and e) or (k==0 and e==2): disc(cd,C(i),C(j),.0112,fill=(240,200,116)); disc(xd,C(i),C(j),.0112,fill=(255,140,0)); disc(cd,C(i),C(j),.0050,fill=(5,8,7)); disc(xd,C(i),C(j),.0050,fill=(0,0,0))
for i,j,d,o in PINS: w,h=((.011,.021) if d in(2,6) else (.021,.011)); rect(cd,C(i),C(j),w,h,fill=(238,198,114)); rect(xd,C(i),C(j),w,h,fill=(255,150,0))
for t in range(60): # stitched holes in the copper areas
    x,y=R.uniform(-W/2+.04,W/2-.04),R.uniform(-W/2+.04,W/2-.04); a=px(x,y)
    if pour[int(a[1]),int(a[0])] and far[int(a[1]),int(a[0])]>.02: disc(cd,x,y,.0085,fill=(236,196,112)); disc(xd,x,y,.0085,fill=(255,130,0)); disc(cd,x,y,.0038,fill=(5,8,7)); disc(xd,x,y,.0038,fill=(0,0,0))
text(cd,W/2-.18,-W/2+.030,'VAMPIRE GAMES  REV %s'%'ABCDEF'[side],.024,(222,232,222)); text(cd,-W/2+.12,W/2-.028,'SIDE %d / 6'%(side+1),.026,(222,232,222))
cim.save(B+'board%d-c.png'%side); xim.save(B+'board%d-x.png'%side); pim.save(B+'board%d-p.png'%side); O={}
for m,(P,F,c,_) in M.items(): P=np.concatenate(P); O['P_'+m]=(P@np.eye(3)); O['F_'+m]=np.concatenate(F); O['C_'+m]=np.concatenate(c)
np.savez(B+'board%d.npz'%side,big=np.array(BIG),axes=A,**O); print('side',side,'parts',len(made),'pins',len(PINS),'lines',len(ways),'triangles',sum(len(O[k]) for k in O if k[0]=='F'))

# posters, neon signs, church windows, curtains, broken panes and the rooms as drawings -> ct/cx/<name>.npz (A 512 RGBA with ink distance, M 256 light or glass)
# and the see-through things -> ct/cutc/<name>.npy.     comic3.py [name ...]
import sys,os; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ct/py'); import comic; from comic import *; from PIL import Image,ImageDraw
CX=S+'cx/'; CT=S+'cutc/'; INK=hexl('#0d0912'); HALF=lambda h,w,*a,**k:np.full((h,w),.5,np.float32)
def code(f,end,rep=()): # the generator without its last lines, with single pieces swapped
    s=open(S+'py/'+f).read().split(end)[0]
    for a,b in rep: assert a in s,(f,a[:70]); s=s.replace(a,b)
    ns={'__name__':'gen','HX':hexl,'INKC':INK}; exec(compile(s,f,'exec'),ns); return ns
def store(n,rgb,edges,M=None,clamp=True):
    h,w=rgb.shape[:2]; d=np.full((h,w),99.,np.float32)
    for m,hw in edges:
        if m.any(): d=np.minimum(d,edt(~m).astype(np.float32)-hw)
    A,g=sheet(dict(rgb=rgb.astype(np.float32),d=d,glass=np.zeros((h,w)) if M is None else M),512,512); np.savez(CX+n+'.npz',A=(A*255+.5).astype(np.uint8),M=(np.clip(g,0,1)*255+.5).astype(np.uint8)); p=preview(A,2); Image.fromarray((np.clip(p,0,1)*255).astype(np.uint8)).save(S+f'cpic/{n}.png'); print(n,flush=True)
def fill(a,hole): _,(iy,ix)=edt(hole,return_indices=True); return a[iy,ix]
def frame(n,k): y,x=np.mgrid[0:n,0:n]; b=np.minimum(np.minimum(x,n-1-x),np.minimum(y,n-1-y)); return b<k
def posters():
    P={}; ns=code('decor.py','curtains(); cracks()',[("a=lin(np.asarray(im,np.float32)/255); t=pn(h,h,1.5,40+q);","P_[q]=lin(np.asarray(im,np.float32)/255).astype(np.float32); return\n        t=pn(h,h,1.5,40+q);"),("save('posters',down(O,512,512))","pass")]); ns['P_']=P; ns['posters'](); h=512; O=np.zeros((1024,1024,3),np.float32); E=np.zeros((1024,1024),bool); T=np.zeros_like(E); y,x=np.mgrid[0:h,0:h]
    for q in range(4):
        a=P[q].copy(); e=frame(h,3); s=[95,70,110,80][q]; c=(x+y>2*h-s) if q%2==0 else (y-x>h-s); line=np.abs((x+y)-(2*h-s))<2.5 if q%2==0 else np.abs((y-x)-(h-s))<2.5; m=max(P[q].mean(),.25); a[c]=hexl('#efe6cf'); E[(q//2)*h:(q//2)*h+h,(q%2)*h:(q%2)*h+h]=e|line; O[(q//2)*h:(q//2)*h+h,(q%2)*h:(q%2)*h+h]=a
    store('posters',O,[(E,.6)])
def neon(name):
    R=[]; ns=code('mats.py',"if __name__=='__main__'",[("T=cv2.GaussianBlur(T,(0,0),1.6);","R_.append((q,T.copy(),np.asarray(back,np.float32)/255,c,bg)); T=cv2.GaussianBlur(T,(0,0),1.6);"),("save(name,O,H,.6,M,g=.3)","pass")]); ns['R_']=R; ns['pn']=HALF
    SG={'neon0':[(['HOTEL'],'#ff5a6e','fjalla-one','#1c1016','v'),(['BAR'],'#4fe6d8','limelight','#0c1a20','cup'),(['BLOOD','BANK'],'#ff3b4c','fjalla-one','#1a0c10','drop'),(['CINEMA'],'#ffc23d','limelight','#20160c','v')],'neon1':[(['OPEN','24 H'],'#b98cff','fjalla-one','#14101e','o'),(['MOTEL'],'#ff5a6e','limelight','#1c1016','v'),(['DINER'],'#4fe6d8','limelight','#0c1a20','cup'),(['TATTOO'],'#b98cff','fjalla-one','#14101e','v')]}[name]
    ns['neon'](name,SG); n=1024; O=np.zeros((2*n,2*n,3),np.float32); M=np.zeros((2*n,2*n),np.float32); E=np.zeros((2*n,2*n),bool)
    for q,T,BK,c,bg in R:
        c=np.asarray(c,np.float32); t=T>.5; d=edt(~t); b=np.ones((n,n,3),np.float32)*hexl({'#1c1016':'#33202c','#0c1a20':'#1c3038','#1a0c10':'#331c26','#20160c':'#382a22','#14101e':'#2a2440'}[bg]); let=BK>.5; b[let]=hexl('#8d8794')*.55; m=np.zeros((n,n),np.float32); k=(d<24)&~let; b[k]=b[k]*.45+c*.26; m[k]=.30; k=(d<24)&let; b[k]=b[k]*.5+c*.42; m[k]=.35; b[t]=c*.45+.55; m[t]=1.; y,x=(q//2)*n,(q%2)*n; O[y:y+n,x:x+n]=b; M[y:y+n,x:x+n]=m; E[y:y+n,x:x+n]=rim(let)&(d>9)
    store(name,O,[(E,.6)],M)
def glass(w):
    def done(s,arch):
        L=np.asarray(s.l,np.float32)/255; C=lin(np.asarray(s.c,np.float32)/255); St=np.asarray(s.st,np.float32)/255; ism=(St>.5)|(arch<.5); free=((L<.5)&~ism).astype(np.uint8); n,lab=cv2.connectedComponents(free,connectivity=4); k=s.r.choice([.66,1.,1.,1.34],n); a=np.clip(C*k[lab][...,None]*1.25+.01,0,1).astype(np.float32); h,wd=L.shape; o=max(2,int(wd*.010)); a[ism]=hexl('#958f9a'); up=ism&~np.roll(ism,(o,o),(0,1)); dn=ism&~np.roll(ism,(-o,-o),(0,1)); a[up]=hexl('#b8b2bc'); a[dn]=hexl('#6a6472'); lead=(L>.5)&~ism; bd=rim(ism); bd=cv2.dilate(bd.astype(np.uint8),np.ones((5,5),np.uint8))>0; a[lead|bd]=-1; return a,np.zeros((h,wd),np.float32),free*1.
    def save(n,a,h=None,k=1.,m=None,g=None,N=None): e=a[...,0]<0; store(n,fill(a,e),[(e,0.)],m.astype(np.float32))
    ns=code('mats.py',"if __name__=='__main__'"); ns['Glass'].done=done; ns['save']=save; ns['pn']=HALF; ns[w]()
def curtains():
    def save(n,a,m): open_=m>.5; e=rim(open_); store(n,a,[(e,.8)],open_.astype(np.float32))
    ns=code('decor.py','curtains(); cracks()',[("n=256; A=np.zeros((512,512,3),np.float32); M=np.ones((512,512),np.float32); y,x","n=1024; A=np.zeros((2048,2048,3),np.float32); M=np.ones((2048,2048),np.float32); y,x"),("return (.30+.52*fo+.12*fo2)[...,None]*np.array([.80,.76,.68])*(.78+.4*t[...,None])","return np.where(fo>.62,1.,np.where(fo>.24,.74,.46))[...,None]*HX('#efe6d2')"),("c=(.50+.30*t)[...,None]*np.array([.86,.78,.58]); c*=(1-.35*ss(.0,.06,.06-np.abs(y-.02)))[...,None]; c*=(.82+.18*ss(0,.1,x)*ss(0,.1,1-x))[...,None]; st=pn(n,n,2.4,12)>.62;","c=np.ones((n,n,3))*HX('#d8c48e'); c[y<.05]=HX('#a89260'); c[np.abs(y-e[None])<.03]=HX('#a89260'); st=y<-1;"),("sh=.42+.45*ss(-.0185,.0185,d);","sh=np.where(d<.006,1.,.6);")]); ns['pn']=HALF; ns['save']=save; ns['curtains']()
def cracks():
    Q=[]; ns=code('decor.py','curtains(); cracks()',[("rim=np.clip(cv2.GaussianBlur(H,(0,0),6)*2,0,1)*(1-H);","Q_.append((H.copy(),Lk.copy())); rim=np.clip(cv2.GaussianBlur(H,(0,0),6)*2,0,1)*(1-H);"),("save('cracks',A,M)","pass")]); ns['Q_']=Q; ns['cracks'](); n=1024; O=np.zeros((2*n,2*n,3),np.float32); M=np.zeros((2*n,2*n),np.float32); E=np.zeros((2*n,2*n),bool); yy,xx=np.mgrid[0:n,0:n]/n
    for q,(H,Lk) in enumerate(Q):
        hole=H>.5; a=np.ones((n,n,3),np.float32)*GLASS; b=xx*.8*1.3+yy*1.0*1.6; a[((b%1.15)<.16)|(((b+.86)%1.15)<.05)]=SHINE; d=edt(~hole); a[(cv2.dilate(Lk,np.ones((3,3)))>.2)]=hexl('#aeb8d8'); a[(d<15)&~hole]=hexl('#c9d2ea'); a[hole]=0; y,x=(q//2)*n,(q%2)*n; O[y:y+n,x:x+n]=a; M[y:y+n,x:x+n]=hole; E[y:y+n,x:x+n]=rim(hole)|(np.abs(d-15)<1.)
    store('cracks',O,[(E,1.4)],M)
def room(n): # one flat colour per object, three tones, a pool of light around every lamp
    d=np.load(S+'rid/'+n+'.npz'); L=d['id']; a=d['alb'].astype(np.float32); N=d['nor'].astype(np.float32); P=d['pos'].astype(np.float32); h,w=L.shape; q=np.clip(srgb(np.clip(a,0,1)),0,1); hsv=cv2.cvtColor(q.astype(np.float32),cv2.COLOR_RGB2HSV); hsv[...,1]=np.minimum(hsv[...,1]*1.55,.80); hsv[...,2]=np.clip(.05+hsv[...,2]**.78,0,.95); c=lin(np.clip(cv2.cvtColor(hsv,cv2.COLOR_HSV2RGB),0,1)).astype(np.float32)
    nx,nu=N[...,0],N[...,2]; t=np.ones((h,w),np.float32); t[np.abs(nx)>.62]=.74; t[nu>.62]=1.16; t[nu<-.62]=.58; D=np.full((h,w),99.,np.float32)
    for x,y,z,p,r in d['lig']: D=np.minimum(D,np.sqrt((P[...,0]-x)**2+(P[...,1]+z)**2+(P[...,2]-y)**2)/max(.55,min(1.5,(p/70)**.5)))
    t*=np.where(D<.80,1.62,np.where(D<1.75,1.22,np.where(D<2.9,.94,.66))); o=c*t[...,None]; o[d['lamp']]=c[d['lamp']]*1.15; cnt=np.bincount(L.ravel()); big=cnt[L]>.0035*h*w; z=-P[...,1]
    mx=maximum_filter(z,3); mn=minimum_filter(z,3); R=rim(L); st=mx-mn; cs=srgb(c); cd=np.zeros((h,w),np.float32); fold=np.zeros((h,w),bool)
    for ax in(0,1): i=(slice(1,None),) if ax==0 else (slice(None),slice(1,None)); cd[i]=np.maximum(cd[i],np.abs(np.diff(cs,axis=ax)).max(-1)); m=(N[1:]*N[:-1]).sum(-1)<.5 if ax==0 else (N[:,1:]*N[:,:-1]).sum(-1)<.5; fold[i]|=m
    allbig=minimum_filter(big.astype(np.uint8),5)>0; e1=R&(st>.18)&(maximum_filter(big.astype(np.uint8),5)>0); e2=(R&(cd>.10)|fold)&allbig; return np.clip(o,0,1),e1,e2
def rooms(n):
    import layers; it=dict(layers.EXTRA)[n]; k=1 if len(it)==1 else 2; w=1536//k; O=np.zeros((1536,1536,3),np.float32); E1=np.zeros((1536,1536),bool); E2=E1.copy()
    for i,m in enumerate(it):
        o,e1,e2=room(m); W=o.shape[1]; yy=(np.arange(w)*o.shape[0]/w).astype(int); xx=(np.arange(w)*W/w).astype(int); g=np.ix_(yy,xx); f=(slice((i//k)*w,(i//k+1)*w),slice((i%k)*w,(i%k+1)*w)); O[f]=o[g] if W<=w else down(o,w,w)
        for E,e in((E1,e1),(E2,e2)): E[f]=cv2.resize(e.astype(np.float32),(w,w),interpolation=cv2.INTER_AREA)>.12
    store(n,O,[(E1,.9),(E2,-.4)],np.ones((1536,1536),np.float32))
# ---- leaves, wires, litter
def cutsave(n,c,a,sz=512,edge=5.,line=None):
    a=a>.5; inn=edt(a); have=a; _,(iy,ix)=edt(~a,return_indices=True); c=c[iy,ix].copy(); c[(inn<=edge)&a]=INK; N=c.shape[0]
    if line is not None: c[line&a]=INK
    q=down(c.astype(np.float32),sz,sz); m=down(a.astype(np.float32),sz,sz); np.save(CT+n+'.npy',np.dstack([(srgb(q)*255+.5).astype(np.uint8),(np.clip(m,0,1)*255+.5).astype(np.uint8)])); b=np.ones((sz,sz,3))*.55; A=np.load(CT+n+'.npy')/255.; k=np.clip((A[...,3:]-.42)*6+.5,0,1); Image.fromarray(((A[...,:3]*k+b*(1-k))*255).astype(np.uint8)).save(S+f'cpic/{n}.png'); print('cut',n,flush=True)
def sm(a,r): return cv2.GaussianBlur(a.astype(np.float32),(0,0),r)>.5
def pile(ns,pal,line=3,two=.72,top=None): # flat leaves with an outline
    from collections import defaultdict
    P_=[hexl(c) for c in pal]
    def leaf(s,P,col,mid=None,veins=(),dark=.45,z=0.,shine=0.,shadow=6):
        n=s.n; P=np.asarray(P,np.float32); x0,y0=np.floor(P.min(0)-8).astype(int); x1,y1=np.ceil(P.max(0)+8).astype(int); x0,y0=max(x0,0),max(y0,0); x1,y1=min(x1,n),min(y1,n)
        if x1-x0<3 or y1-y0<3: return
        o=np.array([x0,y0]); m=np.zeros((y1-y0,x1-x0),np.uint8); e=np.zeros_like(m); q=np.round((P-o)*16).astype(np.int32); cv2.fillPoly(m,[q],1,cv2.LINE_8,4); cv2.polylines(e,[q],True,1,line,cv2.LINE_8,4) if line and (top is None or top(col)) else None; w=(slice(y0,y1),slice(x0,x1)); col=np.asarray(col,np.float32); c=col if not P_ else P_[int(np.argmin([((srgb(p)-srgb(np.clip(col,0,1)))**2).sum() for p in P_]))]; k=np.ones(m.shape,np.float32)
        if mid is not None: yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); a,b=np.asarray(mid[0],np.float32),np.asarray(mid[1],np.float32); d=b-a; d/=np.linalg.norm(d)+1e-3; sd=(xx-a[0])*d[1]-(yy-a[1])*d[0]; k[sd*np.sign(d[1]*.8-d[0]*.5+.01)<0]=two
        M=m>0; s.c[w][M]=(c*k[...,None])[M] if P_ else (col*k[...,None])[M]; s.c[w][(e>0)]=INK if line else s.c[w][(e>0)]; s.a[w][M|(e>0)]=1
    ns['Pile'].leaf=leaf; ns['pn']=HALF
def ivy(name):
    ns=code('cuts.py',"if __name__=='__main__'",[("m=int(7*(1-t)**.6+2.2)","m=int(2.3*(1-t)**.6+1.25)"),("sz=r.uniform(30,56)*(1-.35*t)","sz=r.uniform(74,108)*(1-.30*t)"),("m=int(4.2*(1.15-min(d,1.1))**.5+1.3)","m=int(1.6*(1.15-min(d,1.1))**.5+1.0)"),("sz=r.uniform(30,56)*(1.05-.30*min(d,1.1))","sz=r.uniform(74,108)*(1.05-.28*min(d,1.1))"),("c=hx(G[min(6,int(abs(r.normal())*2.6))])*r.uniform(.7,1.35)*(.50+.38*l)","c=[HX('#2c5a3e'),HX('#3a7346'),HX('#5a9a4c')][l]"),("for x,y,"+("t" if name=='ivy' else "d")+" in J[l::3]:","for x,y,"+("t" if name=='ivy' else "d")+" in J[l::(2,3,7)[l]]:")]); pile(ns,[],3,1.,top=lambda c:c[1]>.25); ns['save']=lambda n,c,a:cutsave(n,c/1.25,sm(a,3.),edge=7.); ns[name]()
def weeds():
    ns=code('cuts.py',"if __name__=='__main__'",[("for i in range((120,120,95)[l]):","for i in range((40,30,16)[l]):"),("w=r.uniform(5,11)*(1.1 if l==2 else .9)","w=r.uniform(14,24)"),("c=hx(['#6a6a34','#7c7440','#4a5a2a','#8a7a48','#5a6630','#9a8a58'][r.integers(6)])*r.uniform(.6,1.2)*(.42+.33*l)","c=[HX('#55683a'),HX('#83954a'),HX('#c2b768') if r.random()<.5 else HX('#a5b658')][l]")]); pile(ns,[],0,1.); ns['save']=lambda n,c,a:cutsave(n,np.clip(c/1.3,0,1),a,edge=0.); ns['weeds']()
def litter():
    ns=code('cuts.py',"if __name__=='__main__'",[("for _ in range(34): oak","for _ in range(9): oak"),("for _ in range(12): oak","for _ in range(5): oak"),("for _ in range(60): x,y=W()","for _ in range(12): x,y=W()")]); pile(ns,['#c98a3a','#a35f2e','#ece2c8','#c9bfa6','#c23a3a','#b9bec8','#7f7a86'],4,.80); ns['save']=lambda n,c,a:cutsave(n,np.clip(c,0,1),a,edge=5.); ns['litter']()
def leaves():
    ns=code('cuts.py',"if __name__=='__main__'",[("for _ in range(330):","for _ in range(66):"),("for _ in range(70):","for _ in range(20):"),("r.uniform(24,50),r,OAK)\n","r.uniform(44,72),r,OAK)\n"),("r.uniform(22,42),r,OAK)\n    save('leaves'","r.uniform(40,62),r,OAK)\n    save('leaves'")]); pile(ns,['#d0923c','#b5652f','#8c4a2c','#e0b04a'],4,.78); ns['save']=lambda n,c,a:cutsave(n,np.clip(c/1.1,0,1),a,edge=5.); ns['leaves']()
def blood():
    def save(n,c,a): m=sm(a>.5,7.); d=edt(m); o=np.ones(c.shape,np.float32)*hexl('#8e1020'); o[(d>34)]=hexl('#6d0a18'); hi=ndi(m,d); o[hi]=hexl('#d0475a'); cutsave(n,o,m,edge=5.)
    def ndi(m,d): n=m.shape[0]; y,x=np.mgrid[0:n,0:n]/n; q=np.zeros(m.shape,bool); [q.__ior__((((x-a)/s)**2+((y-b)/(s*.32))**2)<1) for a,b,s in((.43,.42,.045),(.585,.385,.028))]; return q&(d>20)
    ns=code('cuts.py',"if __name__=='__main__'"); keep=ns['pn']; ns['pn']=lambda h,w,b,s,*a:keep(h,w,2.6,s) if s==21 else np.full((h,w),.5,np.float32); ns['save']=save; ns['blood']()
def mesh():
    n=1536; k=12; y,x=np.mgrid[0:n,0:n].astype(np.float32)/n*k; a=np.zeros((n,n),bool); c=np.ones((n,n,3),np.float32)*hexl('#9a96a6'); hole=np.hypot(x/k-.70,(y/k-.70)*1.1)+(pn(n,n,2.4,31)-.5)*.10
    for sg in(1,-1): f=(x+sg*y+.5)%1-.5; a|=np.abs(f)*.7071<.031
    a&=cv2.GaussianBlur(hole,(0,0),12)>.105; bar=(y<.13)|(y>k-.13); a|=bar; c[bar]=hexl('#6a6676'); cutsave('mesh',c,a,edge=0.)
def fence():
    n=1536; im=Image.new('L',(n,n)); d=ImageDraw.Draw(im); k=n/2.2; Y=lambda v:n-v*k
    for y in(.36,1.82): d.rectangle([0,Y(y+.045),n,Y(y)],fill=255)
    for i in range(0,14): x=i*k*2.2/14; w=.016*k; tall=min(2.02 if i%2 else 1.92,2.0); d.rectangle([x-w,Y(tall),x+w,Y(.08)],fill=255); d.polygon([(x,Y(tall+.17)),(x+.042*k,Y(tall+.03)),(x,Y(tall-.02)),(x-.042*k,Y(tall+.03))],fill=255)
    a=np.asarray(im)>127; cutsave('fence',np.ones((n,n,3),np.float32)*hexl('#2b2733'),a,edge=5.)
def zebra():
    n=1536; y,x=np.mgrid[0:n,0:n].astype(np.float32)/n; f=(x*5)%1; q=pn(n,n,2.6,40); m=(f>.14)&(f<.68)&(y>.012)&(y<.988)&(q<.66); r=pn(n,n,2.6,41); m&=~((r>.63)&(np.abs(y-.33)<.12)); c=np.ones((n,n,3),np.float32)*hexl('#d9d3c4'); a=sm(m,7.); down_=down(a.astype(np.float32),512,512); np.save(CT+'zebra.npy',np.dstack([(srgb(down(c,512,512))*255+.5).astype(np.uint8),(down_*255+.5).astype(np.uint8)])); A=np.load(CT+'zebra.npy')/255.; K=A[...,3:]; Image.fromarray(((A[...,:3]*K+.3*(1-K))*255).astype(np.uint8)).save(S+'cpic/zebra.png'); print('cut zebra')
def graf(q):
    ns=code('cuts.py',"if __name__=='__main__'",[("m=cv2.GaussianBlur(m,(0,0),soft); m=np.clip(m*(.75+.7*pn(n,n,.6,61+q)),0,1);","m=(cv2.GaussianBlur(m,(0,0),2.)>.5)*1.;"),("w=int(r.uniform(4,8))","w=int(r.uniform(8,13))")]); ns['pn']=HALF; ns['save']=lambda n,c,a:cutsave(n,np.clip(c/.95,0,1),sm(a>.4,2.),edge=2.5); ns['graf'](q)
J={'posters':posters,'neon0':lambda:neon('neon0'),'neon1':lambda:neon('neon1'),'stained':lambda:glass('stained'),'altar':lambda:glass('altar'),'curtains':curtains,'cracks':cracks,**{n:(lambda n=n:rooms(n)) for n in('rooms0','rooms1','rooms2','room_shop','room_shopB','room_shopC','room_shopD','room_shoplit')},'ivy':lambda:ivy('ivy'),'ivyb':lambda:ivy('ivyb'),**{f.__name__:f for f in(weeds,litter,leaves,blood,mesh,fence,zebra)},**{f'graf{q}':(lambda q=q:graf(q)) for q in range(3)}}
if __name__=='__main__':
    import traceback
    for n in sys.argv[1:] or J:
        try: J[n]()
        except Exception as e: print('FAIL',n); traceback.print_exc(limit=4)

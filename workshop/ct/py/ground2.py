# the ground of the city: road (centre line at the bottom, kerb at the top; 5.5 m), pavement, cobbles, grass, earth, flat roof; and plain building materials.  ground2.py [name ...]
import sys,tex; from tex import *
OUTG=S+'ct/cells/'; T=tex
def grid(w,h,n=1024): # another piece of ground
    T.W,T.H=w,h; T.NX=n; T.PX=n/w; T.NY=int(round(h*T.PX)); T.PXM=1/T.PX; y,x=np.mgrid[0:T.NY,0:T.NX].astype(np.float32); T.X=(x+.5)*T.PXM; T.Y=h-(y+.5)*T.PXM; T.tick=0
def out(name,col,hgt,rough,ao=None,k=1.):
    P=T.PXM; g0=(np.roll(hgt,-1,1)-np.roll(hgt,1,1))/(2*P)*k; g1=-(np.roll(hgt,-1,0)-np.roll(hgt,1,0))/(2*P)*k; l=np.sqrt(g0*g0+g1*g1+1); N=np.stack([-g0/l,-g1/l,1/l],-1)
    if ao is None: ao=np.clip(1-np.maximum(blur(hgt,.010)-hgt,0)*46,.25,1)*np.clip(1-np.maximum(blur(hgt,.045)-hgt,0)*14,.4,1)
    m=np.stack([np.broadcast_to(np.clip(rough,.02,1),ao.shape),ao,np.zeros_like(ao)],-1); np.savez(OUTG+name+'.npz',box=np.array([0,T.W,0,T.H]),alb=np.clip(col,0,1).astype(np.float16),nor=N.astype(np.float16),msc=m.astype(np.float16),dep=np.zeros(hgt.shape+(3,),np.float16)); print('CELL',name,T.NX,T.NY,flush=True)
def ph(name,s,at=(0,0),kind='Color'): nx=max(1,round(T.W/s)); ny=max(1,round(T.H/s)); return photo(name,(T.W/nx,T.H/ny),kind,at)
def vor(n,seed,jit=1.): # distance to the nearest and second nearest of n random points, seamless
    from scipy.spatial import cKDTree
    r=np.random.default_rng(seed); P=r.uniform(0,1,(n,2))*[T.W,T.H]; xx=T.X+fb(seed+1,.5,.02,1.2)*.03*jit; yy=T.Y+fb(seed+2,.5,.02,1.2)*.03*jit; d,i=cKDTree(P,boxsize=[T.W,T.H]).query(np.stack([xx%T.W,yy%T.H],-1).reshape(-1,2),k=2,workers=2); d=d.reshape(xx.shape+(2,)).astype(np.float32); return d[...,0],d[...,1],i[:,0].reshape(xx.shape)
def leaves(col,hgt,dens,seed,n=900,size=(.035,.07),mask=None):
    "single leaves lie on the ground"
    import cv2; r=np.random.default_rng(seed); C=[hexl(c) for c in('#6b4a26','#7c5a2c','#54331c','#8a6a35','#3f2a1a','#74401f','#5a5230')]; h,w=hgt.shape; lay=np.zeros((h,w),np.float32); cl=np.zeros((h,w,3),np.float32); 
    for i in range(n):
        x,y=r.uniform(0,w),r.uniform(0,h)
        if mask is not None and r.random()>mask[int(y),int(x)]*dens: continue
        a=r.uniform(0,6.28); s=r.uniform(*size)*T.PX; t=np.linspace(0,2*np.pi,15); rr=s*(.62+.38*np.cos(t))*(1+.10*np.cos(5*t)); u=np.c_[rr*np.cos(t)*1.0,rr*np.sin(t)*.72]; R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); u=u@R.T; c=C[r.integers(len(C))]*r.uniform(.6,1.25)
        for ox in (-w,0,w):
            for oy in (-h,0,h):
                p=np.round((u+[x+ox,y+oy])*8).astype(np.int32)
                if p[:,0].max()<0 or p[:,0].min()>w*8 or p[:,1].max()<0 or p[:,1].min()>h*8: continue
                cv2.fillPoly(lay,[p],1.,cv2.LINE_AA,3); cv2.fillPoly(cl,[p],c.tolist(),cv2.LINE_AA,3); q=np.round((np.array([[-s*.2,0],[s*1.0,0]])@R.T+[x+ox,y+oy])*8).astype(np.int32); cv2.line(cl,tuple(q[0].tolist()),tuple(q[1].tolist()),(c*.55).tolist(),1,cv2.LINE_AA,3)
    m=np.clip(lay,0,1); return col*(1-m[...,None])+cl*m[...,None],hgt+m*.006,m
def asphalt(seed):
    a=ph('Asphalt003',1.41); g=rel(a,.05); n0=fb(seed,.12,.006,1.); n1=fb(seed+1,.8,.02,1.2); n2=fb(seed+2,3.5,.2,1.5); n3=pn(.004,.016,.4,seed+3); Y=T.Y; X=T.X; c=pal(np.clip(.5+.13*n2+.05*n1,0,1),[hexl(q) for q in('#262627','#363534','#474542')])*(g**1.5)[...,None]*(1+.10*n3)[...,None]
    tr=np.exp(-((Y-1.15-.03*n1)/.33)**2)+np.exp(-((Y-2.75-.03*n1)/.36)**2); c=c*(1-.20*tr*np.clip(1+.4*n1,0,2))[...,None]; oil=np.exp(-((Y-1.95)/.28)**2)*ss(.3,1.8,n1+.5*n2); c=c*(1-.38*oil)[...,None]; gut=ss(T.H-.55,T.H-.05,Y+n1*.06); c=c*(1-gut*.45)[...,None]+hexl('#3a2d20')*(gut*.30*np.clip(.7+.3*n1,0,1.6))[...,None]
    h=n3*.0011+n0*.0010+n1*.0014+(g-1)*.004-tr*.003; r=.86-.16*tr-.18*oil; return c,h,r,n0,n1,n2,n3,g
def cracks(c,h,seed,n=9,w=.007,mask=1.,seal=0):
    a,b,i=vor(n,seed,2.2); m=ss(w,w*.25,b-a)*mask; h=h-.010*m; c=c*(1-.86*m)[...,None]; return c,h
def line(c,h,r,n0,n1,y0,y1,x0,x1,col='#b9b09a',wear=.35): # old road paint
    X,Y=T.X,T.Y; m=ss(y0-.006,y0+.006,Y+n0*.004)*ss(y1+.006,y1-.006,Y+n0*.004)*ss(x0-.006,x0+.006,X+n0*.004)*ss(x1+.006,x1-.006,X+n0*.004)*ss(wear+.35,wear-.35,n1*.5+n0*.35+rel(T.Y*0+n0,.1)*0); return c*(1-.80*m[...,None])+hexl(col)*.80*m[...,None],h+m*.0012,r-.12*m
def road(kind):
    grid(62/11,5.5,1100); s=100+kind*17; c,h,r,n0,n1,n2,n3,g=asphalt(s); X,Y=T.X,T.Y
    c,h=cracks(c,h,s+5,9,.050,ss(-.9,.2,fb(s+6,1.6,.2,1.4))); c,h=cracks(c,h,s+7,260,.030,ss(.85,1.5,fb(s+8,1.8,.2,1.5))); a_,b_,_=vor(6,s+51,2.5); tar=ss(.075,.055,b_-a_)*ss(.0,.35,fb(s+52,1.8,.3,1.4)); c=c*(1-.72*tar)[...,None]; h=h+.002*tar; r=r-.35*tar
    if kind==0: c,h,r=line(c,h,r,n0,n1,-.5,.07,.35,2.75)
    if kind==1: # a repaired trench and a manhole
        d=np.minimum(np.minimum(X-1.0,3.05-X),np.minimum(Y-1.55,4.15-Y))+n1*.012; m=ss(-.01,.01,d); q=ss(.035,.012,np.abs(d)); c=c*(1-m[...,None]*.42); h=h+m*.006*np.clip(d*8,0,1)+q*.005; c=c*(1-.72*q[...,None])+hexl('#0c0c0e')*.72*q[...,None]; r=r-.4*q
        cx,cy=4.45,2.0; R=np.hypot(X-cx,Y-cy); A=np.arctan2(Y-cy,X-cx); m=ss(.335,.328,R); ring=ss(.41,.40,R)*(1-m); u=((X-cx)*np.cos(.6)+(Y-cy)*np.sin(.6))/.062; v=(-(X-cx)*np.sin(.6)+(Y-cy)*np.cos(.6))/.062; k=ss(.30,.36,np.maximum(np.abs(u%1-.5),np.abs(v%1-.5))); k=1-k; k=np.where(R>.285,ss(.30,.295,R)*0+ss(.300,.304,R),k); hole=sum(ss(.022,.016,np.hypot(X-cx-.20*np.cos(t),Y-cy-.20*np.sin(t))) for t in(.4,2.5,4.6)); iron=pal(np.clip(.5+.2*n0+.1*n1,0,1),[hexl('#241c19'),hexl('#3a2f2a'),hexl('#4d3a2e')])*(.62+.5*k)[...,None]; iron=iron*(1-.9*np.clip(hole,0,1))[...,None]
        c=c*(1-m-ring)[...,None]+iron*m[...,None]+hexl('#2c2a2b')*(1+.2*n0)[...,None]*ring[...,None]; h=h*(1-m-ring)+m*(-.004+.0045*k-.02*np.clip(hole,0,1))+ring*(.002-.012*ss(.352,.336,R)); r=r*(1-m)+(.48-.08*k)*m
        c,h,r=line(c,h,r,n0,n1,-.5,.07,1.6,4.0)
    if kind==2: # the old cobbles come through
        f=fb(s+9,1.9,.05,1.7)+.35*np.exp(-(((X-2.8)/1.1)**2+((Y-2.6)/.9)**2))*4-1.0; f=f*ss(.2,.9,np.minimum(Y,T.H-Y)); e=(f-.95)*.10; m=ss(-.004,.006,e); cc,ch,cr=setts(s+20,.135,.115); c=c*(1-m)[...,None]+cc*m[...,None]*.85; h=h*(1-m)+(ch-.045)*m; q=ss(.06,.0,np.abs(e))*(1-m); c=c*(1-.35*q)[...,None]; r=r*(1-m)+cr*m; 
        c,h,r=line(c,h,r,n0,n1,-.5,.07,.6,3.0,wear=.0)
    mk=ss(T.H-1.1,T.H-.12,Y); c,h,m=leaves(c,h,1.,s+40,1500,(.03,.06),mk**1.6*.8+.015); r=r+m*.1; out('road%d'%kind,c,h,r)
def setts(seed,bw=.14,bh=.12):
    nr=int(round(T.H/bh)); nc=int(round(T.W/bw))
    def lay(q): return [(q%2)*.5*T.W/nc+i*T.W/nc+(h1(q*97+i,seed)-.5)*bw*.22 for i in range(nc)]
    dx,dy,i,u,v,w,r=rows(nr,lay,seed,.006); n0=fb(seed+1,.06,.004,1.); n1=fb(seed+2,.6,.02,1.2); n2=fb(seed+3,2.4,.2,1.4); d=rrect(dx,dy,.030)-.007-np.maximum(n0,0)*.002; k1,k2,k3=h1(i,seed+4),h1(i,seed+5),h1(i,seed+6); up=ss(-.002,.010,d); dome=1-np.clip(1-d/.045,0,1)**2.2; hb=.012*dome+(k1-.5)*.008+(u-.5)*(k2-.5)*.012+(v-.5)*(k3-.5)*.012+n0*.0007; h=(-.012+n0*.0016)*(1-up)+hb*up
    c=pal(np.clip(k1*.8+.1+.08*n1,0,1),[hexl(q) for q in('#3b3a3e','#4d4b4e','#5e5a59','#6a625b','#494d55')])*(1+.10*n0)[...,None]; c=c*(1-.35*ss(.2,2.,n2+n1*.4))[...,None]; j=pal(np.clip(.5+.25*n1,0,1),[hexl('#15130f'),hexl('#2a2419'),hexl('#33371d')]); c=j*(1-up)[...,None]+c*up[...,None]; return c,h,.80-.22*up*dome
def cobble(): grid(4,4,1024); c,h,r=setts(301,.14,.125); m=ss(.2,1.4,fb(305,1.5,.2,1.4)); c,h,q=leaves(c,h,1.,306,420,(.03,.055),m); out('cobble',c,h,r)
def walk(kind):
    grid(3,3,1024); s=400+kind*13; 
    def lay(q): return [(q%2)*.5+i*1.0+(h1(q*7+i,s)-.5)*.004 for i in range(3)]
    dx,dy,i,u,v,w,r=rows(4,lay,s,.0018); n0=fb(s+1,.08,.005,1.); n1=fb(s+2,.5,.012,1.2); n2=fb(s+3,2.,.2,1.4); n3=pn(.004,.014,.4,s+4); k1,k2,k3=h1(i,s+5),h1(i,s+6),h1(i,s+7); d=rrect(dx,dy,.012)-.005-np.maximum(n0,0)*.0012; g=rel(ph('Concrete034',1.5),.10); a,b,_=vor(26 if kind else 9,s+9,1.6); ck=ss(.0055,.0012,b-a)*ss(.55 if kind else .8,.95,k2+(.3 if kind else 0)*k3)
    up=ss(-.0015,.004,d)*(1-ck); tl=.020 if kind else .005; hb=(k1-.5)*tl*.5+(u-.5)*(k2-.5)*tl+(v-.5)*(k3-.5)*tl+n0*.0006+n3*.0003+(g-1)*.004; h=(-.012+n0*.0015)*(1-up)+hb*up; c=pal(np.clip(k1*.7+.15+.06*n1,0,1),[hexl(q) for q in('#5f5b57','#726d67','#837d74','#6b6a6b')])*(g**1.1)[...,None]*(1+.05*n3)[...,None]; c=c*(1-.36*ss(.0,2.,n2+.5*n1))[...,None]
    spots=ss(2.3,2.7,pn(.02,.05,.3,s+8)); c=c*(1-.5*spots)[...,None]; j=pal(np.clip(.5+.25*n1,0,1),[hexl('#191712'),hexl('#2b271b'),hexl('#3a421f')]); c=j*(1-up)[...,None]+c*up[...,None]
    if kind: # weeds in the joints, and an iron grid over a cellar light
        gr=ss(.03,.0,d)*ss(.3,1.1,fb(s+12,.5,.03,1.2)); c=c*(1-.8*gr[...,None])+hexl('#3c4a20')*(1+.4*n0)[...,None]*.8*gr[...,None]; h=h+gr*.010*(1+.5*n3)
        X,Y=T.X,T.Y; x0,x1,y0,y1=1.75,2.65,1.75,2.35; m=ss(-.004,.004,np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y))); fr=ss(.05,.044,np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y))); bar=np.maximum(ss(.24,.18,np.abs(((X-x0)/.045)%1-.5)),ss(.10,.06,np.abs(((Y-y0)/.15)%1-.5))); q=np.maximum(fr,bar); ic=pal(np.clip(.5+.25*n0,0,1),[hexl('#2a211d'),hexl('#43352c')])*q[...,None]+hexl('#040405')*(1-q)[...,None]; c=c*(1-m)[...,None]+ic*m[...,None]; h=h*(1-m)+m*(q*.006-.030*(1-q))
    c,h,q=leaves(c,h,1.,s+30,240,(.03,.055),ss(.4,1.5,n2)*.8+.05); out('walk%d'%kind,c,h,.84-.06*k2*up)
def grass():
    grid(4,4,1024); g=ph('Ground003',2.); l=ph('Ground042',2.,(.7,.3)); n0=fb(501,.1,.006,1.); n1=fb(502,.9,.02,1.2); n2=fb(503,3.,.2,1.4); m=ss(.1,.9,n2+.45*n1); mud=ss(1.,1.7,fb(504,1.6,.05,1.4)); gg=g.mean(-1,keepdims=True); c=(gg+(g-gg)*.75)*np.array([.66,.60,.50])*.80; c=c*(1-m)[...,None]+l*np.array([.80,.72,.66])*m[...,None]; e=pal(np.clip(.5+.2*n1,0,1),[hexl('#2a1e15'),hexl('#3d2d20'),hexl('#4d3b2b')])*(1+.12*n0)[...,None]; c=c*(1-mud)[...,None]+e*mud[...,None]; h=rel(c,.05)*.010+n1*.006+n0*.0015; c,h,q=leaves(c,h,1.,506,900,(.03,.06),.35+.5*m); out('grass',c,h,.9-.2*mud)
def dirt():
    grid(4,4,1024); l=ph('Ground042',2.); n0=fb(511,.1,.006,1.); n1=fb(512,.9,.02,1.2); n2=fb(513,3.,.2,1.4); m=ss(.25,1.2,n2+.4*n1); c=pal(np.clip(.5+.17*n1+.12*n2+.05*n0,0,1),[hexl(q) for q in('#241a13','#38291d','#4b392a','#5c4a38')])*(1+.14*n0)[...,None]; c=c*(1-m*.8)[...,None]+l*.72*(m*.8)[...,None]; a,b,i=vor(260,514,1.); st=ss(.030,.018,a)*ss(.55,.6,h1(i,515)); sc=pal(h1(i,516),[hexl('#5a544d'),hexl('#77706a'),hexl('#6a4a3c')])*(1+.1*n0)[...,None]; c=c*(1-st)[...,None]+sc*st[...,None]; h=n1*.007+n0*.002+st*.012*(1-(a/.03)**2); c,h,q=leaves(c,h,1.,517,500,(.03,.055)); out('dirt',c,h,.93-.25*ss(.8,1.8,-n2))
def roof():
    grid(3,3,1024); n0=fb(521,.1,.006,1.); n1=fb(522,.8,.02,1.2); n2=fb(523,3.,.2,1.4); n3=pn(.004,.014,.4,524); Y,X=T.Y,T.X; k=(Y/1.0); d=(k%1)*1.0+n1*.006; seam=ss(.10,.095,d); lip=ss(.012,.0,np.abs(d-.10)); c=pal(np.clip(.45+.14*n2+.08*n1+(h1(np.floor(k).astype(int),525)-.5)*.3,0,1),[hexl(q) for q in('#1b1c20','#2a2b2f','#3a3937','#4a4640')])*(1+.14*n3)[...,None]; c=c*(1-.45*lip)[...,None]; pond=ss(.8,1.5,n2+.4*n1); rim=ss(.25,.0,np.abs(n2+.4*n1-1.05)); c=c*(1-.35*pond)[...,None]+hexl('#6a6252')*(rim*.16)[...,None]; gr=ss(.3,1.2,-n2+.5*n1); a,b,i=vor(2200,526,.3); st=ss(.024,.016,a)*gr; c=c*(1-st)[...,None]+pal(h1(i,527),[hexl('#4d4a46'),hexl('#6d6860'),hexl('#7d7466'),hexl('#3b3a3c')])*st[...,None]; h=n1*.002+n3*.0005+seam*.004+lip*.003+st*.009
    m=ss(-.005,.005,np.minimum(np.minimum(X-1.1,2.05-X),np.minimum(Y-1.25,1.95-Y))+n0*.004); c=c*(1-.45*m*(1-st))[...,None]; h=h+m*.003; out('roof',c,h,.88-.42*pond*(1-st))
def slate():
    grid(3,3,1024); nr=15; nc=12
    def lay(q): return [(q%2)*.125+i*.25+(h1(q*31+i,531)-.5)*.018 for i in range(nc)]
    dx,dy,i,u,v,w,r=rows(nr,lay,531,.0014); n0=fb(532,.1,.005,1.); n1=fb(533,.6,.012,1.2); n2=fb(534,2.5,.2,1.4); g=1+.10*fb(538,.30,.006,1.,(.35,1.))+.06*pn(.004,.02,.4,539); k1,k2,k3=h1(i,535),h1(i,536),h1(i,537); vv=(T.Y%(T.H/nr))/(T.H/nr); gap=ss(.0035,.0008,dx); low=ss(.10,.0,vv); h=(1-vv)*.013+(k1-.5)*.004+(u-.5)*(k2-.5)*.006+n0*.0005-(gap*.012); c=pal(np.clip(k1*.85+.07+.05*n1,0,1),[hexl(q) for q in('#24272c','#32363c','#40444b','#4a4a4d','#393844','#504b45')])*g[...,None]*(1+.07*n0)[...,None]; mo=ss(.5,1.4,n1*.6+n2)*ss(.0,.7,1-vv); c=c*(1-.55*mo)[...,None]+hexl('#333a1c')*(1+.2*n0)[...,None]*.55*mo[...,None]; top=ss(.90,1.,vv); c=c*(1-.75*gap)[...,None]*(1-.6*top)[...,None]; out('slate',c,h,.66+.2*mo,k=1.)
def stone(n,src): # plain stone wall without ornaments
    grid(3.,3.2,1024); d=np.load(tex.OUT+src+'.npz'); f=lambda a: np.asarray(Image.fromarray(a).resize((T.NX,T.NY),Image.BOX)); q=lambda a: np.stack([f(a[...,i].astype(np.float32)) for i in range(3)],-1); N=q(d['nor']); N/=np.linalg.norm(N,axis=-1,keepdims=True); m=np.stack([f(d['rough'].astype(np.float32)),f(d['ao'].astype(np.float32)),np.zeros((T.NY,T.NX),np.float32)],-1); np.savez(OUTG+n+'.npz',box=np.array([0,3.,0,3.2]),alb=q(d['col']).astype(np.float16),nor=N.astype(np.float16),msc=m.astype(np.float16),dep=np.zeros((T.NY,T.NX,3),np.float16)); print('CELL',n)
def wood():
    grid(2,2,1024); w=ph('Wood026',1.,(.2,.1)); nb=8; k=np.floor(T.Y/T.H*nb).astype(int); v=(T.Y/T.H*nb)%1; n0=fb(551,.12,.005,1.,(.12,1.)); n1=fb(552,.9,.02,1.2); e=np.minimum(v,1-v)*T.H/nb; gap=ss(.006,.002,e+n1*.0008); t=h1(k,553); c=w*(.55+.6*t)[...,None]*np.array([.46,.52,.60]); c=c*(1+.13*n0)[...,None]; c=c*(1-.35*ss(.3,1.8,n1))[...,None]; ck=ss(1.6,2.2,fb(554,.35,.006,1.,(.05,1.))); c=c*(1-.6*ck)[...,None]*(1-.92*gap)[...,None]; nail=np.zeros_like(T.X)
    for x in (.30,1.30): nail=np.maximum(nail,ss(.008,.005,np.hypot((T.X-x)%2.,np.abs(v-.25)*T.H/nb)))+0; nail=np.maximum(nail,ss(.008,.005,np.hypot((T.X-x)%2.,np.abs(v-.75)*T.H/nb)))
    c=c*(1-.8*nail)[...,None]; out('wood',c,n0*.0009+(t-.5)*.006-gap*.012-ck*.003,.78)
def metal():
    grid(2,2,1024); n0=fb(561,.1,.005,1.); n1=fb(562,.6,.012,1.2); n2=fb(563,2.,.1,1.4); dr=fb(564,1.6,.012,1.2,(.10,1.)); q=n1*.6+n0*.35+n2*.35+dr*.45; r=ss(1.0,1.35,q); c=np.ones(T.X.shape+(3,),np.float32)*hexl('#bdb9b4'); c=c*(1+.05*n1)[...,None]*(1-.22*ss(.0,1.8,dr+n2*.4))[...,None]; st=ss(.35,1.3,dr+.4*n1)*.5; c=c*(1-st)[...,None]+hexl('#8a5a34')*st[...,None]; rc=pal(np.clip(.5+.25*n0+.1*n1,0,1),[hexl('#2b140c'),hexl('#4f2514'),hexl('#7a3d1e'),hexl('#96572c')]); c=c*(1-r)[...,None]+rc*r[...,None]; e=ss(.06,.0,np.abs(q-1.12)); out('rust',c,n0*.0004+r*(.0010+n0*.0008)-e*(1-r)*.0006,.45+.45*r)
def plain(n,col,src='Concrete034',var=.10):
    grid(3,3,1024); s=sum(map(ord,n)); n0=fb(s+1,.1,.005,1.); n1=fb(s+2,.7,.012,1.2); n2=fb(s+3,2.5,.2,1.4); g=rel(ph(src,1.5),.10); c=hexl(col)*(g**1.2)[...,None]*(1+var*.5*n1+var*n2*.6+.04*n0)[...,None]; a,b,_=vor(7,s+5,1.8); ck=ss(.006,.0012,b-a)*ss(.4,1.,n2); c=c*(1-.6*ck)[...,None]; pit=ss(1.9,2.5,pn(.008,.03,.4,s+6)); c=c*(1-.4*pit)[...,None]; out(n,c,(g-1)*.004+n0*.0005-ck*.006-pit*.003,.84)
J2={'road0':lambda:road(0),'road1':lambda:road(1),'road2':lambda:road(2),'walk0':lambda:walk(0),'walk1':lambda:walk(1),'cobble':cobble,'grass':grass,'dirt':dirt,'roof':roof,'slate':slate,'stone':lambda:stone('stone','s1'),'stoneD':lambda:stone('stoneD','s5'),'wood':wood,'rust':metal,'concrete':lambda:plain('concrete','#8a867e'),'white':lambda:plain('white','#e6e3dd','Plaster002',.05)}
if __name__=='__main__':
    for n in sys.argv[1:] or J2: J2[n]()

import sys; sys.path.insert(0,'.')
from human import *; import faces, sculpted
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
OUT=sys.argv[1]; W=int(sys.argv[2]); SPP=int(sys.argv[3]); Q=float(sys.argv[4]) if len(sys.argv)>4 else 1.
reset(W,W*5//4,SPP,threads=int(os.environ.get('TH','0'))); b=faces.capra_body(1); b.grid(); pose=make_pose(yaw=.24,pitch=.07,roll=-.05,body=-.10); s=Portrait(b,pose,seed=9); rng=s.rng
def make(V,col):
    x=np.abs(V[:,0]); y=V[:,1]; z=V[:,2]; e=b.eyes['l'][0]; f=ss(.6,1.,z); lid=np.clip(ss(.30,.10,np.sqrt(((x-e[0]-.04)/1.2)**2+((y-e[1]-.05)/.72)**2))*f,0,1)[:,None]; col=col*(1-lid*.75)+np.array(rgb('1e0828'))*lid*.75
    ck=(ss(.26,.0,np.sqrt(((x-.52)/1.4)**2+((y-7.80+(x-.5)*-.5)/.6)**2))*f)[:,None]; col=col*(1-ck*.45)+np.array(rgb('a03a7c'))*ck*.45
    ns=(ss(.17,.08,np.sqrt((x/1.15)**2+((y-7.76)/.70)**2))*ss(1.6,1.75,z))[:,None]; col=col*(1-ns*.75)+np.array(rgb('260c34'))*ns*.75
    dk=(ss(8.65,9.05,y)*.5+ss(.55,.85,x)*.45*(y>7.))[:,None]; return col*(1-dk)+np.array(rgb('34144a'))*dk
sk=skin_mat('skin',rgb('5e0a2c'),veins=0.,mottle=.45,lipgloss=.18,pores=.55,rough=.47,liner=.85,linercol=(.004,.002,.006),sss=.32,radius=(.9,.35,.6),scale=.06,tone=(.86,.72,.95),coat=.02)
s.skin(sk,rgb('5c2c78'),socket=.35,socketcol=rgb('2c1040'),flush=.10,flushcol=rgb('8a3a80'),extra=make,keepf=lambda V:s.earm<.35)
s.eyes(rgb('d8780a'),glow=.26,pupil=.40,gaze=(0,7.6,30.),inner=rgb('ffe060'),dark=rgb('4a1404'),sclera=(.70,.64,.66))
hb=hair_mat('hairb',G,melanin=.99,red=.2,rnd=.1,rough=.3); s.lashes(hb,up=.150,low=.040,n=110,r=.0021); wh=hair2('white',G,rough=.24,root=.62,coat=.2)
s.brows(hair_mat('brow',G,col=(.80,.76,.86),rough=.3,rnd=.15),[(.105,8.40),(.22,8.485),(.38,8.585),(.52,8.600),(.68,8.47)],n=560,w=(.030,.034,.010),L=.085,r=.0025)
# velvet: a fine short coat, none in the middle of the face
Nf=b.N; dens=lambda p:(ss(.36,.72,np.abs(p[:,0]))*.9+ss(8.60,8.95,p[:,1])+ss(7.10,6.90,p[:,1])*.8)*(p[:,1]>4.6)*(p[:,2]>-1.)
e=s.earm[b.F].max(1); A,B_=scatter(b.V,b.N,b.F[(e<.05)&(b.V[b.F][:,:,1].min(1)>4.5)],int(150000*Q),rng,dens); hd=ss(6.9,7.2,A[:,1])[:,None]; d=nz(np.stack([np.sign(A[:,0])*.9,.25*np.ones(len(A)),-.5*np.ones(len(A))],1))*hd+np.stack([np.sign(A[:,0])*.3,-np.ones(len(A)),0*A[:,0]],1)*(1-hd); S=fur(A,B_,.034+.020*rng.rand(len(A)),d,rng,seg=5,lift=.22,grav=.05,clump=.03,cl_amt=.3,frizz=.1,spread=.16,lenvar=.4); k=rng.rand(len(A))[:,None]; col=np.array(rgb('3c1654'))*(1-k)+np.array(rgb('8a4aa4'))*k; strands('velvet',pose(S),.0020,.0007,hair2('velvet',G,rough=.4,root=.6),col=col,taper=.4)
# white hair
part=-.06
def hl(P):
    x=np.abs(P[:,0]); az=np.arctan2(x,P[:,2]-.35); y=np.interp(az,[0,.15,.35,.60,.85,1.05,1.15,1.25,1.35,1.50,1.70,1.90,2.02,2.2,3.2],[8.98,9.00,9.00,8.95,8.80,8.62,8.42,8.12,8.10,8.44,8.48,8.44,7.95,7.55,7.45]); return ss(-.01,.05,P[:,1]-y)
def flow(p,t,r):
    n=len(p); sg=np.where(r[:,0]>part,1.,-1.); v=p-np.array([0,8.25,.20]); T=np.stack([sg*np.maximum(v[:,1],.05),-sg*v[:,0]*1.0-.12,-.80*ss(-.1,1.0,r[:,2])*ss(.9,.0,t)*np.ones(n)-.15],1); T=nz(T); fr=ss(-.15,.30,r[:,2]); lo=ss(8.25,7.75,p[:,1])[:,None]; fwd=(.60*fr-.10)*ss(7.7,6.9,p[:,1])*ss(1.15,.6,p[:,2]); dn=nz(np.stack([sg*(.16*ss(8.,7.2,p[:,1])-.05*ss(6.9,5.5,p[:,1])),-np.ones(n),fwd],1)); h=np.stack([np.sin(r[:,1]*23+r[:,0]*17),0*r[:,0],np.sin(r[:,2]*29+r[:,0]*23)],1)*.08; d=nz(T*(1-lo)+dn*lo+h); g=b.g(p); D=b.d(p); up=ss(8.0,8.5,p[:,1])[:,None]; return nz(d-up*g*((d*g).sum(1,keepdims=True)*.8+1.0*np.clip(D-.13,0,.5)[:,None]))
off=lambda q:.022+.26*ss(6.75,6.35,q[...,1]); gP,gN=s.scalp(2600,hl); L=3.3+1.0*rng.rand(len(gP)); lay=.02+.12*rng.rand(len(gP)); GD=grow(gP,gN,L,flow,b,steps=56,off=off,layer=lay,lift=.20,stiff=.64); P,N=s.scalp(int(105000*Q),hl); S,_=children(GD,P,N,rng,clump=.70,spread=.050,frizz=.006,wave=.075,wavef=2.8,body=b,off=off,lenvar=.22)
fz=(np.abs(S[:,:,0])<.62+.25*ss(8.7,9.1,S[:,:,1]))&(S[:,:,2]>.75)&(S[:,:,1]<8.93)&(S[:,:,1]>7.0); S=S[~fz.any(1)]; col=lc('b8accb','fffafd',rng.rand(len(S))) if 'lc' in globals() else np.array(rgb('b8accb'))*(1-rng.rand(len(S),1))+np.array(rgb('fffafd'))*rng.rand(len(S),1); strands('hair',pose(S),.0027,.0010,wh,col=np.clip(col,.01,.93),taper=.75)
M=dict(skin2=skin_mat('ear',rgb('5e0a2c'),veins=0.,mottle=.4) if False else mats.rubber('ear',(.05,.012,.08),rough=.5),fur=mats.rubber('under2',(.20,.18,.24),rough=.8),suit=mats.steel('suit',rough=.28),horn=mats.horn('horn',rough=.30),metal=mats.steel('metal',rough=.28),gold=mats.gold(),dark=mats.leather('dark',(.040,.022,.016)),gem=mats.gem('gem',(.80,.01,.03)))
g=G('earm'); n=g.noise(None,14.,4.,.6); g.out(g.pbr(base=g.attr('Col'),rough=.45,sss=.35,radius=(1.,.4,.5),sssscale=.06,normal=g.bump(n,.2,.015))); M['skin2']=g.mat
bw=lambda P,k:pose(P,ss(6.75,7.5,np.asarray(P)[:,1])); sculpted.parts('capra',M,pose=bw)
# fur on the ears
Pe,Fe,_=sculpted.load(sculpted.CC+'capra_skin2.bin'); Pe=Pe.astype(float); Ne=normals(Pe,Fe); A,B_=scatter(Pe,Ne,Fe,int(26000*Q),rng); d=np.stack([np.sign(A[:,0]),-.35*np.ones(len(A)),.1*np.ones(len(A))],1); inn=(B_[:,2]>.55); S=fur(A,B_,np.where(inn,.030,.075)*(.7+.6*rng.rand(len(A))),d,rng,seg=6,lift=.25,grav=.1,clump=.04,cl_amt=.4,frizz=.1,spread=.15); k=rng.rand(len(A))[:,None]; col=np.array(rgb('3c1654'))*(1-k)+np.array(rgb('8a4aa4'))*k; col[inn]=np.array(rgb('b878b0')); strands('earfur',pose(S,1.),.0026,.0008,hair2('velvet2',G,rough=.4,root=.6),col=col,taper=.4)
# pelt
Pp,Fp,_=sculpted.load(sculpted.CC+'capra_fur.bin'); Pp=Pp.astype(float); Np=normals(Pp,Fp); A,B_=scatter(Pp,Np,Fp,int(60000*Q),rng,lambda p:p[:,2]>-1.4); ce=np.array([1.35,6.45,0.]); d=nz((A-ce)*np.array([1.,.2,1.]))*.8+np.array([.25,-.75,.15]); L=.34+.22*rng.rand(len(A)); S=fur(A,B_,L,d,rng,seg=10,lift=.55,grav=.55,clump=.17,cl_amt=.85,frizz=.14,spread=.12,lenvar=.45); no=.5+.25*np.sin(A[:,0]*5+4)*np.cos(A[:,1]*4)+.25*np.sin(A[:,2]*3.3+A[:,1]*2.7); k=np.clip(rng.rand(len(A))*.6+no*.5,0,1)[:,None]; col=np.array(rgb('8a769c'))*(1-k)+np.array(rgb('fbf4fb'))*k; strands('pelt',bw(S.reshape(-1,3),'').reshape(S.shape),.0042,.0012,hair2('pelt',G,rough=.40,root=.22,to=.6),col=np.clip(col,.002,.93),taper=.4)
# two plaits with gold rings, in front of the shoulders
for sd in (1,-1):
    K=np.array([[sd*.44,9.10,.48],[sd*.62,8.82,.66],[sd*.76,8.46,.78],[sd*.87,7.95,.84],[sd*.92,7.45,.90],[sd*.92,6.95,1.03],[sd*.86,6.42,1.35],[sd*.80,5.75,1.75],[sd*.76,5.05,1.98],[sd*.72,4.35,1.95]]); pa=CubicSpline(np.linspace(0,1,len(K)),K)(np.linspace(0,1,100)); tt_=np.linspace(0,1,100)
    for _ in range(10):
        D=np.minimum(b.d(pa)-.09*ss(6.2,5.6,pa[:,1]),9.); g_=b.g(pa); pa=pa+g_*np.maximum(.015+.115*ss(.05,.24,tt_)-D,0)[:,None]*.8-np.array([0,0,1.])*(np.maximum(D-.15,0)*.6*ss(.42,.6,tt_)+np.maximum(D-(.03+.12*ss(.05,.24,tt_)),0)*.7*ss(.40,.25,tt_))[:,None]
    pa=gaussian_filter1d(pa,3,axis=0); S,c,T,R=braid(pa,.140,int(9000*Q)+600,9.4,rng,start=(.16,3.6)); k=rng.rand(len(S),1); col=np.array(rgb('b8accb'))*(1-k)+np.array(rgb('fffafd'))*k; strands('braid',bw(S.reshape(-1,3),'').reshape(S.shape),.0040,.0030,wh,col=np.clip(col,.01,.93),taper=.9)
    for t in (.47,.65,.82):
        i=int(t*(len(c)-1)); o=c[i]; tt=T[i]; r=R[i]*1.02; m,k=28,72; th,ph=np.meshgrid(np.linspace(0,2*np.pi,k,endpoint=False),np.linspace(0,2*np.pi,m,endpoint=False),indexing='ij'); u=nz(np.cross(tt,[0,0,1.])); w=np.cross(u,tt); rr=r+.030*np.cos(ph)*(1+.12*np.sin(th*12)); V=o+(u[None,None]*np.cos(th)[...,None]+w[None,None]*np.sin(th)[...,None]*.85)*rr[...,None]+tt*(.052*np.sin(ph))[...,None]; idx=np.arange(k*m).reshape(k,m); Fq=np.stack([idx,np.roll(idx,-1,0),np.roll(np.roll(idx,-1,0),-1,1),np.roll(idx,-1,1)],-1).reshape(-1,4); mesh('ring',bw(V.reshape(-1,3),''),Fq,M['gold'],attrs={'Col':np.tile(rgb('dca650'),(k*m,1)),'cav':np.ones(k*m),'edge':np.ones(k*m)})
s.fangs(mats.tooth(col=(.9,.84,.76)),x=.112,L=.085,r=.018,out=.004)
lights(np.array([0,8.0,.5]),flip=True); (camera([float(os.environ.get('ZX','0')),float(os.environ.get('ZY','7.95')),.6],float(os.environ.get('ZH','2.6'))) if 'zoom' in sys.argv else camera([0,7.44,.6],5.95)); render(OUT,bloom=.35)

import sys; sys.path.insert(0,'.')
from human import *; import faces, sculpted
OUT=sys.argv[1]; W=int(sys.argv[2]); SPP=int(sys.argv[3]); Q=float(sys.argv[4]) if len(sys.argv)>4 else 1.; CLAY='clay' in sys.argv
reset(W,W*5//4,SPP,threads=int(os.environ.get('TH','0'))); b=Body(faces.vlad(2)); b.grid(); pose=make_pose(yaw=-.24,pitch=.045,roll=.035,body=.12); s=Portrait(b,pose)
sk=skin_mat('skin',rgb('9c6a62'),veins=.28,mottle=.70,lines=.32,lipgloss=.42,pores=.62); s.skin(sk,rgb('dac6ba'),socket=.55,socketcol=rgb('6a4650'),flush=.28,flushcol=rgb('b8706a'),stubble=.45,stubcol=rgb('6a6468'),veinsf=lambda V:ss(.35,.7,np.abs(V[:,0]))*ss(8.1,8.4,V[:,1])*.8+ss(6.9,6.6,V[:,1])*.6)
s.eyes(rgb('b80c14'),glow=.30,pupil=.38,gaze=(0,7.4,30.),inner=rgb('ff5a28')); 
hm=hair_mat('hair',G,melanin=.94,red=.25,rnd=.15,rough=.24,coat=.15); hb=hair_mat('hairb',G,melanin=.90,red=.30,rnd=.25,rough=.30)
s.lashes(hb,up=.045,low=.012,n=64,r=.0012); s.brows(hb,[(.095,8.355),(.20,8.415),(.36,8.505),(.49,8.535),(.61,8.455)],n=760,w=(.034,.036,.012),L=.085,r=.0019)
# hairline with a widow's peak
def hl(P):
    x=np.abs(P[:,0]); az=np.arctan2(x,P[:,2]-.35); y=np.interp(az,[0,.10,.30,.55,.80,1.0,1.12,1.22,1.30,1.42,1.60,1.85,1.98,2.2,3.2],[8.78,8.86,8.98,8.95,8.78,8.60,8.36,7.95,7.86,8.44,8.50,8.47,7.98,7.55,7.45]); return ss(-.015,.05,P[:,1]-y)
def flow(p,t,r):
    x=r[:,0]; ax=np.abs(x); sg=np.sign(x); v=p-np.array([0,8.30,.25]); T=np.stack([v[:,0]*.10,v[:,2],-v[:,1]],1); T=nz(T); side=ss(.34,.62,ax)[:,None]; back=nz(np.stack([sg*.12,.10-.55*ss(.25,-.25,p[:,2]),-np.ones(len(p))],1)); d=T*(1-side)+back*side; be=np.maximum(ss(-.02,-.42,p[:,2]),ss(8.0,7.6,p[:,1])*ss(.4,.1,p[:,2]))[:,None]; dn=nz(np.stack([v[:,0]*.25,-np.ones(len(p)),.12*np.ones(len(p))],1)); h=np.stack([np.sin(r[:,1]*31+r[:,0]*17),np.sin(r[:,2]*29+r[:,0]*23),np.sin(r[:,0]*37)],1)*.10; d=nz(d*(1-be)+dn*be+h); n=b.g(p); D=b.d(p); up=(ss(7.9,8.4,p[:,1])*ss(-.6,-.2,p[:,2]))[:,None]; return nz(d-up*n*((d*n).sum(1,keepdims=True)*.95+1.3*np.clip(D-.135,0,.5)[:,None]))
gP,gN=s.scalp(int(2600),hl); tp=ss(8.7,9.2,gP[:,1])*ss(.0,.9,gP[:,2]); L=2.0+.7*s.rng.rand(len(gP)); L=np.where(gP[:,1]<8.1,1.1,L); lay=(.015+.095*s.rng.rand(len(gP)))*(1+.5*tp); GD=grow(gP,gN,L,flow,b,steps=40,off=.025,layer=lay,lift=.10+.12*tp[:,None],stiff=.62)
P,N=s.scalp(int(115000*Q),hl); S,_=children(GD,P,N,s.rng,clump=.72,spread=.040,frizz=.006,wave=.018,wavef=1.6,body=b,lenvar=.25); ea=(np.abs(S[:,:,0])>.66)&(S[:,:,2]>.12)&(S[:,:,2]<.95)&(S[:,:,1]<8.40)&(S[:,:,1]>7.55); fl=(np.abs(S[:,:,0])>.93)&(S[:,:,1]<8.55)&(S[:,:,2]>-.25); S=S[~(((S[:,:,2]>.45)&(S[:,:,1]<8.0)|ea|fl)&(np.arange(S.shape[1])[None]>5)).any(1)]; rt=S[:,0]; sv=(np.abs(np.abs(rt[:,0])-.60+.35*(rt[:,1]-8.75))<.050)&(rt[:,1]>8.55)&(rt[:,2]>.45)&(s.rng.rand(len(S))<.55); strands('hair',pose(S[~sv]),.0022,.0009,hm,taper=.75); strands('silver',pose(S[sv]),.0026,.0010,hair_mat('silver',G,col=(.62,.63,.68),rough=.22,rnd=.1),taper=.75)
# beard
bz=s.beard_zone; F=b.F[(b.V[b.F][:,:,2].min(1)>0)&(b.V[b.F][:,:,1].min(1)>6.6)]; P,N=scatter(b.V,b.N,F,int(56000*Q),s.rng,lambda p:bz(p)*np.where(p[:,1]>7.50,ss(.52,.66,p[:,2])*ss(.80,.72,np.abs(p[:,0])),1.))
x=np.abs(P[:,0]); chin=ss(.34,.05,x)*ss(7.40,7.15,P[:,1])*ss(1.0,1.3,P[:,2]); mo=ss(7.52,7.58,P[:,1])*ss(1.2,1.4,P[:,2]); L=.050+.045*ss(7.55,7.2,P[:,1])+.46*chin+.10*mo; D=np.stack([np.sign(P[:,0])*(.10+1.1*mo)-P[:,0]*1.3*chin,-np.ones(len(P))*(1-.45*mo),.25*chin+.05-.35*(1-mo)*(1-chin)],1); S=fur(P,N,L,D,s.rng,seg=11,lift=.30,grav=.35,clump=.050,cl_amt=.55,frizz=.12,spread=.13,lenvar=.35); strands('beard',pose(S,1.),.0018,.0007,hb,taper=.5)
s.fangs(mats.tooth(col=(.9,.84,.72)),x=.128,L=.150,r=.026,out=.006)
M=dict(suit=mats.brocade('suit'),metal=mats.steel('metal',rough=.27),gold=mats.gold(),cape=mats.velvet('cape',(.012,.010,.018),sheen=(.35,.35,.6),k=.5),red=mats.satin('red',(.36,.008,.014)),dark=mats.leather('dark',(.03,.02,.025)),gem=mats.gem('gem',(.75,.01,.03)))
bp=make_pose(body=.12); sculpted.parts('vlad',M,pose=lambda P,k:bp(P,0.))
c=np.array([0,8.0,.5]); lights(c,kred=.7); (camera([0,7.95,.6],2.5) if 'zoom' in sys.argv else camera([0,7.42,.6],5.25))
render(OUT,bloom=.55)

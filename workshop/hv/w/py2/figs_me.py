from fig import *
import faces
def build(q=1):
    f=Fig('me',faces.vlad(2),'m',curl=[.25,.35,.42,.48,.52],spread=.05,headk=1.04,shape=slim(waist=.13,belly=.20,chest=.03)); A=f.A; b=f.b; nk=b.J['Neck'][1]
    def v_p(P): y=P[:,1]; return np.where(A.armness(P)>0,-9,np.minimum(10.3-y,y-2.2))
    f.garment('pants',v_p,.15,lambda P:np.maximum(ss(9.8,10.1,P[:,1]),ss(2.7,2.4,P[:,1])),grow=.09,frames=26)
    def v_s(P): t=A.arm(P); a=A.armness(P); y=P[:,1]; return np.minimum(np.minimum(nk+.25-y-.35*np.clip(P[:,2],-.6,1.),np.where(a>0,(1.88-t)*2.8,9.)),np.where(a>0,9.,y-10.0))
    f.garment('shirt',v_s,.10,lambda P:np.maximum(ss(1.76,1.86,A.arm(P))*(A.armness(P)>0),np.maximum(ss(nk-.3,nk,P[:,1])*(A.armness(P)<0),ss(10.4,10.1,P[:,1])*(A.armness(P)<0))),grow=.075,frames=26)
    f.grids(); return f
def mats_(f):
    vb=velv((.012,.010,.018),(.35,.35,.6)); gt=goldt()
    f.M=dict(pants=mats.velvet('pants',(.022,.019,.026),sheen=(.4,.4,.6),k=.35),shirt=mats.velvet('shirt',(.030,.009,.015),sheen=(.6,.25,.3),k=.5),metal=mats.steel('metal',rough=.27),gold=mats.gold(),cape=mats.velvet('cape',(.012,.010,.018),sheen=(.35,.35,.6),k=.5),cape2=edge('cape2',vb,gt,uw=.016,vw=.018,inner=(1.6,1.9)),skirt=edge('skirt',vb,gt,uw=.05,vw=.035,inner=(1.5,1.9)),tab=edge('tab',velv((.10,.004,.010),(1.,.25,.3),k=.8),gt,uw=.11,vw=.030,inner=(1.5,2.0)),red=mats.satin('red',(.36,.008,.014)),dark=mats.leather('dark',(.03,.02,.025)),gem=mats.gem('gem',(.75,.01,.03)),belt=mats.leather('belt',(.045,.018,.012)),glove=mats.leather('glove',(.018,.014,.016)),boot=mats.leather('boot',(.022,.017,.019),rough=.36),horn=mats.horn('horn',rough=.22))
def sheets(f):
    f.sculpt('me',.05,'me_u',uni=True); F=Field.file(OUT+'me_u.grid'); f.full=F
    x=np.linspace(-2.2,2.2,21); y=14.60-.42*np.abs(x/2.2)**2; z=np.full(21,-3.4)
    for _ in range(50): z+=np.maximum(F.d(np.stack([x,y,z],-1))-.16,0)*.8
    for sd,(a,b) in (('skl',(.62,2.95)),('skr',(-2.95,-.62))): skirt(f,sd,f.dress,a,b,10.35,lambda a:5.0-.5*ss(1.2,2.6,np.abs(a)),off=.09,flare=.55,folds=4,amp=.14,mat='skirt',over=('pants',),frames=34)
    skirt(f,'tab',f.dress,-.33,.33,10.30,5.3,off=.10,flare=.10,folds=1,amp=.02,nu=17,nv=41,mat='tab',lining='tab',over=('pants',),frames=34,wave=.3)
    z=np.minimum(z,-1.0); capew(f,'cape',np.stack([x,y,z],-1),mat='cape2',over=('me_u','@skl','@skr'),flare=2.0,folds=6,back=1.7,amp=.36,frames=44,quality=4,nu=61,nv=49)
def head(f,Q=1.,seed=1):
    s=f.port(seed); b=s.b; b.grid(); b.with_dress(f.full) if hasattr(f,'full') else 0; pose=f.headpose; rng=s.rng
    sk=skin_mat('skin',rgb('9c6a62'),veins=.28,mottle=.70,lines=.32,lipgloss=.42,pores=.62); skinpart(f,sk,rgb('dac6ba'),socket=.55,socketcol=rgb('6a4650'),flush=.28,flushcol=rgb('b8706a'),stubble=.45,stubcol=rgb('6a6468'),veinsf=lambda V:ss(.35,.7,np.abs(V[:,0]))*ss(8.1,8.4,V[:,1])*.8+ss(6.9,6.6,V[:,1])*.6)
    s.eyes(rgb('b80c14'),glow=.30,pupil=.38,gaze=getattr(f,'gaze',(0,16.2,60.)),inner=rgb('ff5a28'),sc=b.sc)
    hm=hair_mat('hair',G,melanin=.94,red=.25,rnd=.15,rough=.24,coat=.15); hb=hair_mat('hairb',G,melanin=.90,red=.30,rnd=.25,rough=.30); sm=hair_mat('silver',G,col=(.62,.63,.68),rough=.22,rnd=.1); k=b.sc; q=Q**-.5
    ST=lambda n,P,r0,r1,m,**a:strands(n,P,r0*k*q,r1*k*q,m,**a)
    s.lashes(hb,up=.045,low=.012,n=64,r=.0012*k); s.brows(hb,[(.095,8.355),(.20,8.415),(.36,8.505),(.49,8.535),(.61,8.455)],n=760,w=(.034,.036,.012),L=.085,r=.0019*k)
    def hl(P): x=np.abs(P[:,0]); az=np.arctan2(x,P[:,2]-.35); y=np.interp(az,[0,.10,.30,.55,.80,1.0,1.12,1.22,1.30,1.42,1.60,1.85,1.98,2.2,3.2],[8.78,8.86,8.98,8.95,8.78,8.60,8.36,7.95,7.86,8.44,8.50,8.47,7.98,7.55,7.45]); return ss(-.015,.05,P[:,1]-y)
    def flow(p,t,r):
        x=r[:,0]; ax=np.abs(x); sg=np.sign(x); v=p-np.array([0,8.30,.25]); T=np.stack([v[:,0]*.10,v[:,2],-v[:,1]],1); T=nz(T); side=ss(.34,.62,ax)[:,None]; back=nz(np.stack([sg*.12,.10-.55*ss(.25,-.25,p[:,2]),-np.ones(len(p))],1)); d=T*(1-side)+back*side; be=np.maximum(ss(-.02,-.42,p[:,2]),ss(8.0,7.6,p[:,1])*ss(.4,.1,p[:,2]))[:,None]; dn=nz(np.stack([v[:,0]*.25,-np.ones(len(p)),.12*np.ones(len(p))],1)); h=np.stack([np.sin(r[:,1]*31+r[:,0]*17),np.sin(r[:,2]*29+r[:,0]*23),np.sin(r[:,0]*37)],1)*.10; d=nz(d*(1-be)+dn*be+h); n=b.g(p); D=b.d(p); up=(ss(7.9,8.4,p[:,1])*ss(-.6,-.2,p[:,2]))[:,None]; return nz(d-up*n*((d*n).sum(1,keepdims=True)*.95+1.3*np.clip(D-.135,0,.5)[:,None]))
    gP,gN=s.scalp(2600,hl); tp=ss(8.7,9.2,gP[:,1])*ss(.0,.9,gP[:,2]); L=2.0+.7*rng.rand(len(gP)); L=np.where(gP[:,1]<8.1,1.1,L); lay=(.015+.095*rng.rand(len(gP)))*(1+.5*tp); GD=grow(gP,gN,L,flow,b,steps=40,off=.025,layer=lay,lift=.10+.12*tp[:,None],stiff=.62)
    P,N=s.scalp(int(115000*Q),hl); H,_=children(GD,P,N,rng,clump=.72,spread=.040,frizz=.006,wave=.018,wavef=1.6,body=b,lenvar=.25); ea=(np.abs(H[:,:,0])>.66)&(H[:,:,2]>.12)&(H[:,:,2]<.95)&(H[:,:,1]<8.40)&(H[:,:,1]>7.55); fl=(np.abs(H[:,:,0])>.93)&(H[:,:,1]<8.55)&(H[:,:,2]>-.25); H=H[~(((H[:,:,2]>.45)&(H[:,:,1]<8.0)|ea|fl)&(np.arange(H.shape[1])[None]>5)).any(1)]; rt=H[:,0]; sv=(np.abs(np.abs(rt[:,0])-.60+.35*(rt[:,1]-8.75))<.050)&(rt[:,1]>8.55)&(rt[:,2]>.45)&(rng.rand(len(H))<.55); ST('hair',pose(H[~sv],1.),.0022,.0009,hm,taper=.75); ST('silver',pose(H[sv],1.),.0026,.0010,sm,taper=.75)
    # beard: black at the sides, grey in the middle
    bz=s.beard_zone; F=b.F[(b.V[b.F][:,:,2].min(1)>0)&(b.V[b.F][:,:,1].min(1)>6.6)&(b.V[b.F][:,:,1].max(1)<8.6)&(np.abs(b.V[b.F][:,:,0]).max(1)<1.2)]; P,N=scatter(b.V,b.N,F,int(56000*Q),rng,lambda p:bz(p)*np.where(p[:,1]>7.50,ss(.52,.66,p[:,2])*ss(.80,.72,np.abs(p[:,0])),1.))
    x=np.abs(P[:,0]); chin=ss(.34,.05,x)*ss(7.40,7.15,P[:,1])*ss(1.0,1.3,P[:,2]); mo=ss(7.52,7.58,P[:,1])*ss(1.2,1.4,P[:,2]); L=.050+.045*ss(7.55,7.2,P[:,1])+.46*chin+.10*mo; D=np.stack([np.sign(P[:,0])*(.10+1.1*mo)-P[:,0]*1.3*chin,-np.ones(len(P))*(1-.45*mo),.25*chin+.05-.35*(1-mo)*(1-chin)],1); H=fur(P,N,L,D,rng,seg=11,lift=.30,grav=.35,clump=.050,cl_amt=.55,frizz=.05,spread=.09,lenvar=.35); gr=(rng.rand(len(P))<.80*ss(.150,.055,x)*ss(7.42,7.30,P[:,1])); ST('beard',pose(H[~gr],1.),.0018,.0007,hb,taper=.5); ST('silver2',pose(H[gr],1.),.0019,.0007,sm,taper=.5)
    s.fangs(mats.tooth(col=(.9,.84,.72)),x=.128,L=.150,r=.026,out=.006); return s
def rigid(f):
    b=f.b; A=f.A; hv=f.hv
    def collar(P,k): h=hv.I(P); r=np.hypot(h[:,0],h[:,2]+.1); return ((k in('cape','red','dark'))|((k=='gold')&(h[:,1]>7.9)))&(h[:,1]>5.9)&(h[:,1]<10)&(P[:,1]>13.5),'Spine2'
    def paul(P,k): t=A.arm(P); a=A.armness(P); return (k in('metal','gold'))&(P[:,1]>12.2)&(np.abs(P[:,0])>1.75)&(t<.72)&(f.bare.d(P)>.14),None
    def pl(P,k): m,_=paul(P,k); return m&(P[:,0]>0),{'L_UpperArm':.55,'L_Clavicle':.45}
    def pr(P,k): m,_=paul(P,k); return m&(P[:,0]<0),{'R_UpperArm':.55,'R_Clavicle':.45}
    def chest(P,k): return (k in('metal','gold','gem'))&(np.abs(P[:,0])<1.95)&(P[:,1]>11.2)&(P[:,1]<14.75)&(A.armness(P)<.2),{'Spine2':.6,'Spine1':.4}
    def belt(P,k): return (k in('metal','gold','gem','belt'))&(P[:,1]>10.0)&(P[:,1]<=11.2)&(np.abs(P[:,0])<2.2),{'Pelvis':.6,'Spine':.4}
    def tas(s): return lambda P,k:((k in('metal','gold'))&(P[:,1]>7.4)&(P[:,1]<=10.0)&(P[:,0]*s>0)&(np.abs(P[:,0])<2.6),{'Pelvis':.5,('L' if s>0 else 'R')+'_Thigh':.5})
    def shin(s): return lambda P,k:((k in('metal','gold','boot','belt','dark'))&(P[:,1]>1.35)&(P[:,1]<4.6)&(P[:,0]*s>0),('L' if s>0 else 'R')+'_Calf')
    f.rigid=[chest,belt,pl,pr,tas(1),tas(-1),shin(1),shin(-1),collar]
LOW=dict(tris=6900,close=.21,far=2100,sheets=dict(cape=(4,4),skl=(6,4),skr=(6,4),tab=(8,5)))
POSE={}

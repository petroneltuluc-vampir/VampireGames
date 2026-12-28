# insect wings: thin skins with a net of veins, light shines through
from studio import *
from scipy.spatial import cKDTree
def wing(name,side,root,tip,lead=.4,trail=1.1,bend=.4,seed=1,nu=420,nv=200):
    r=np.array(root,float); t=np.array(tip,float); ax=t-r; L=np.linalg.norm(ax); ax/=L; z=np.array([0,0,1.]); pr=np.cross(z,ax); pr/=np.linalg.norm(pr); nr=np.cross(ax,pr) # pr: towards the inside/top
    u=np.linspace(0,1,nu); v=np.linspace(-1,1,nv); U,Vv=np.meshgrid(u,v,indexing='ij')
    sh=lambda a,b,c:np.power(np.clip(np.sin(np.pi*np.power(u,a)),0,1),b)*c
    wl=sh(.80,.55,lead)*(1-.0*u); wt=sh(.62,.62,trail)*(1+.05*np.sin(u*26)*ss(.2,.5,u)); wl=np.maximum(wl,.03*ss(0,.05,u)); W=np.where(Vv>0,wl[:,None]*Vv,wt[:,None]*Vv)
    cb=bend*np.sin(np.pi*U*.9)*.35; P=r+ax*(U*L)[...,None]+pr*(W+cb)[...,None]*1.
    # veins: long ones out of the root, a net of cells between them
    rng=np.random.RandomState(seed); x=U*L; y=W; ph=np.where(Vv>0,Vv*2.2,Vv*6.); lv=np.abs(ph-np.round(ph)); wd=np.where(Vv>0,wl[:,None]/2.2,wt[:,None]/6.); d1=lv*wd; big=ss(.030*(1-.55*U),.010*(1-.55*U),d1)
    dens=1.; n=int(520*L/4.7); S=np.stack([rng.rand(n)*L,rng.uniform(-trail,lead,n)],1); T=cKDTree(S*np.array([1.,1.25])); dd,_=T.query(np.stack([x.ravel(),y.ravel()*1.25],1),k=2); e=(dd[:,1]-dd[:,0]).reshape(x.shape); net=ss(.024,.006,e)*.8; rim=np.maximum(ss(.93,.985,np.abs(Vv)),ss(.985,.997,U)); vein=np.clip(np.maximum(np.maximum(big,net),rim),0,1)
    R=np.clip(U*1.0+.25*np.abs(Vv)*U,0,1.2); c1,c2,c3=np.array(rgb('5a1c96')),np.array(rgb('e0389c')),np.array(rgb('ffb04a')); col=c1+(c2-c1)*ss(.15,.62,R)[...,None]; col=col+(c3-col)*ss(.62,1.05,R)[...,None]
    # an eye spot
    es=np.sqrt(((U-.70)*L/.42)**2+((W+.30*trail)/.34)**2); ring=ss(1.0,.86,es)*ss(.52,.64,es); core=ss(.46,.36,es); col=col*(1-ring[...,None])+np.array(rgb('1a0a3a'))*ring[...,None]; col=col*(1-core[...,None])+np.array(rgb('30f0c0'))*core[...,None]
    dark=np.array(rgb('24081e')); col=col*(1-vein[...,None]*.9)+dark*vein[...,None]*.9; al=np.clip(.46+.20*ss(.7,1.,R)+.5*vein+.4*ring+.3*core,0,1); gl=core*(1-vein)*1.0
    # pleats and curve
    zz=-.35*np.sin(np.pi*U*.5)**2*.6+.030*np.cos(ph*2*np.pi)*ss(.05,.3,U)+.10*Vv*np.abs(Vv)*np.sin(np.pi*U)+.016*vein; P=P+nr[None,None]*zz[...,None]*(-1 if nr[2]<0 else 1); P=P*np.array([side,1,1.])
    i=np.arange(nu*nv).reshape(nu,nv); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); 
    m=bpy.data.materials.get('wing')
    if m is None:
        g=G('wing'); c=g.attr('Col'); a=g.attr('al','Fac'); n=g.noise(None,5.,3.,.5); fr=g.n('ShaderNodeLayerWeight',Blend=.35).outputs['Facing']; b=g.bump(g.noise(None,30.,3.,.6),.15,.01); pb=g.pbr(base=c,rough=.16,spec=.7,coat=.5,coatrough=.05,film=g.add(260.,g.mul(n,420.)),filmior=1.7,normal=b,emit=c,emits=g.add(.12,g.mul(g.attr('gl','Fac'),1.4))); tl=g.n('ShaderNodeBsdfTranslucent',Color=c,Normal=b).outputs[0]; mx=g.n('ShaderNodeMixShader',i0=.55,i1=pb,i2=tl).outputs[0]; tr=g.n('ShaderNodeBsdfTransparent').outputs[0]; g.out(g.n('ShaderNodeMixShader',i0=g.m('MINIMUM',g.add(a,g.mul(fr,.25)),1.),i1=tr,i2=mx).outputs[0]); m=g.mat
    return mesh(name,P.reshape(-1,3),F,m,attrs={'Col':col.reshape(-1,3),'al':al.reshape(-1),'gl':gl.reshape(-1)})

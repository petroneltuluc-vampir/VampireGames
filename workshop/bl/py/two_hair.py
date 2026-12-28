def vec(n,*a): return np.stack([np.broadcast_to(np.asarray(x,float),(n,)) for x in a],1)
P,F,_=sculpted.load(sculpted.CC+who+'_skin.bin'); P=P.astype(float); N=normals(P,F); so=Solid(C+'.col'); GG=[h.g(P) for h in HS]; UP=np.array([0,1.,0]); EYEY=(8.27,8.31) if not F_ else (8.33,8.33); ER=(.345,.400) if not F_ else (.375,.395); EZ=(1.30,1.30) if not F_ else (1.27,1.28)
def two_col(a,b,n,p=1.): k=rng.rand(n,1)**p; return np.array(rgb(a))*(1-k)+np.array(rgb(b))*k
def dens(k,f):
    "density in the coordinates of head k"
    def d(p): g=HS[k].g(p); return f(g)*(np.linalg.norm((g-np.array([0,8.25,.35]))/np.array([1.05,1.6,1.7]),axis=1)<1)
    return d
def grad(name,cols,rough=.30,coat=.1):
    "colour along the hair"
    g=G(name); t=g.attr('t','Fac'); c=cols[0]; n=len(cols)-1
    for i in range(n): c=g.mix(g.ss(i/n,(i+1)/n,t),c,cols[i+1])
    c=g.mix(1.,c,g.attr('Col'),'MULTIPLY'); nd=g.t.nodes.new('ShaderNodeBsdfHairPrincipled'); nd.parametrization='COLOR'
    try: nd.model='CHIANG'
    except Exception: pass
    g.put(nd.inputs['Color'],c); g.put(nd.inputs['Roughness'],rough); g.put(nd.inputs['Radial Roughness'],.45); g.put(nd.inputs['Coat'],coat); g.put(nd.inputs['IOR'],1.55); return g.out(nd.outputs[0])
# ---- the shawl of fur
Pp,Fp,_=sculpted.load(sculpted.CC+who+'_fur.bin'); Pp=Pp.astype(float); Np=normals(Pp,Fp); A,B_=scatter(Pp,Np,Fp,int(95000*Q),rng,lambda p:p[:,2]>-1.5); d=np.stack([np.sign(A[:,0])*(.25+.45*ss(1.,2.2,np.abs(A[:,0]))),-.75*np.ones(len(A)),.25+.35*ss(-.2,.8,A[:,2])],1); L=.40+.24*rng.rand(len(A)); S=fur(A,B_,L,d,rng,seg=10,lift=.52,grav=.55,clump=.16,cl_amt=.85,frizz=.14,spread=.12,lenvar=.45); no=.5+.25*np.sin(A[:,0]*5+4)*np.cos(A[:,1]*4)+.25*np.sin(A[:,2]*3.3+A[:,1]*2.7); k=np.clip(rng.rand(len(A))*.6+no*.45,0,1)[:,None]; a_,b_=(('5a4638','e6d6c0') if not F_ else ('4a2470','c890e0')); col=np.array(rgb(a_))*(1-k)+np.array(rgb(b_))*k; strands('shawl',S,.0044,.0012,hair2('shawl',G,rough=.40,root=.16,to=.65),col=np.clip(col,.002,.93),taper=.4)
def long_hair(name,k,dn,flow,n,ng,L,mat,col,off=.03,layer=(.02,.14),clump=.70,spread=.05,frizz=.007,wave=.06,wavef=2.2,lift=.25,stiff=.6,steps=46,r=.0030,keep=None,taper=.7):
    gP,gN=scatter(P,N,F,ng,rng,dn); GD=grow(gP,gN,L(len(gP)),flow,so,steps=steps,off=off,layer=layer[0]+(layer[1]-layer[0])*rng.rand(len(gP)),lift=lift,stiff=stiff); A,B_=scatter(P,N,F,int(n*Q),rng,dn); S,_=children(GD,A,B_,rng,clump=clump,spread=spread,frizz=frizz,wave=wave,wavef=wavef,body=so,off=off*.7,lenvar=.25)
    if keep is not None: S=S[keep(S)]
    strands(name,S,r,.0010,mat,col=np.clip(col(len(S)),.002,.93),taper=taper); return S
H0,H1=HS
if not F_:
    wh=hair2('white',G,rough=.27,root=.55,coat=.1); wc=lambda n:two_col('b4b4c4','fbfbff',n)
    # Gog: a wreath of old white hair, a brow like a bush, a long beard with a gold ring
    fr=lambda g:ss(.42,.22,g[:,2])*ss(7.55,7.75,g[:,1])*ss(9.22,9.02,g[:,1])*(np.abs(g[:,0])<.80)
    def fl(p,t,r): g=H0.g(p); sg=np.sign(H0.g(r)[:,0]); n=len(p); w=vec(n,np.sin(r[:,1]*21+r[:,2]*13),0,np.sin(r[:,2]*19))*.16; return nz(vec(n,sg*(.55*ss(8.9,7.6,g[:,1])*(1-.9*t)+.10),-1.,-.15+.25*t)+w)
    long_hair('wreath',0,dens(0,fr),fl,30000,700,lambda n:1.25+.75*rng.rand(n),wh,wc,layer=(.03,.26),wave=.10,clump=.62)
    e=np.array([0,EYEY[0],0]); 
    def bd(g): v=g-e; r=np.sqrt(v[:,0]**2*.86+v[:,1]**2*1.1); a=np.arctan2(v[:,1],np.abs(v[:,0])); return ss(ER[0]+.07,ER[0]+.11,r)*ss(ER[0]+.27,ER[0]+.20,r)*ss(.42,.62,a)*(g[:,2]>.9)
    A,B_=scatter(P,N,F,int(5200*max(Q,.6)),rng,dens(0,bd)); g=H0.g(A); d=H0.dirout(np.stack([g[:,0]*3.2+.25*np.sign(g[:,0]),.55-1.1*np.abs(g[:,0]),.9*np.ones(len(A))],1)); S=fur(A,B_,.26+.20*rng.rand(len(A)),d,rng,seg=9,lift=.30,grav=.40,clump=.07,cl_amt=.6,frizz=.10,spread=.12,lenvar=.4); strands('brow',S,.0040,.0012,wh,col=wc(len(S)),taper=.4)
    ax=H0.w(np.array([0,6.75,1.30])); 
    be=lambda g:ss(.50,.75,g[:,2])*ss(7.33,7.24,g[:,1]+.35*np.abs(g[:,0])**2*-1.)*ss(6.75,6.95,g[:,1])*(np.abs(g[:,0])<.52)
    def fb(p,t,r): n=len(p); c=vec(n,ax[0]+.10*(ax[1]-p[:,1]),p[:,1],ax[2]+.30*np.clip(ax[1]-p[:,1],0,1.5)); q=c-p; q[:,1]=0; w=vec(n,np.sin(r[:,1]*27+r[:,0]*19),0,np.sin(r[:,0]*31))*.10; pull=np.where(p[:,1]>ax[1]-.75,.9,-.1)[:,None]*ss(ax[1]+.4,ax[1]-.3,p[:,1])[:,None]; return nz(vec(n,0,-1.,.25*float(ss(.3,.0,t)))+q*pull*1.6+w)
    S=long_hair('beard',0,dens(0,be),fb,26000,650,lambda n:1.75+.65*rng.rand(n),wh,wc,layer=(.02,.16),wave=.07,clump=.70,off=.03)
    y0=ax[1]-.62; near=np.abs(S[:,:,1]-y0)<.04; q=S[near]; c=np.median(q,0); R=np.quantile(np.linalg.norm((q-c)[:,[0,2]],axis=1),.86)*1.02+.012; print('ring of the beard',c.round(2),R.round(3)); th,ph=np.meshgrid(np.linspace(0,2*np.pi,72,endpoint=False),np.linspace(0,2*np.pi,28,endpoint=False),indexing='ij'); rr=R+.034*np.cos(ph)*(1+.12*np.sin(th*12)); V=np.stack([c[0]+rr*np.cos(th),c[1]+.085*np.sin(ph),c[2]+rr*np.sin(th)],-1).reshape(-1,3); idx=np.arange(72*28).reshape(72,28); Fq=np.stack([idx,np.roll(idx,-1,0),np.roll(np.roll(idx,-1,0),-1,1),np.roll(idx,-1,1)],-1).reshape(-1,4); mesh('ring',V,Fq,M['gold'],attrs={'Col':np.tile(rgb('dca650'),(len(V),1)),'cav':np.ones(len(V)),'edge':np.ones(len(V))})
    # Mog: some stiff whiskers on the chin and in the ears
    ch=lambda g:ss(1.0,1.2,g[:,2])*ss(7.22,7.12,g[:,1])*ss(6.98,7.05,g[:,1])*(np.abs(g[:,0])<.20); A,B_=scatter(P,N,F,int(900*max(Q,.6)),rng,dens(1,ch)); d=H1.dirout(np.tile([0,-1.,.45],(len(A),1))); S=fur(A,B_,.38+.25*rng.rand(len(A)),d,rng,seg=10,lift=.4,grav=.5,clump=.09,cl_amt=.8,frizz=.08,spread=.1,lenvar=.4); strands('goat',S,.0038,.0010,hair2('goat',G,rough=.3,root=.5),col=two_col('102c34','4c8a86',len(S)),taper=.4)
else:
    # Ida: long violet hair, parted, held by the diadem, one plait in front
    vm=hair2('violet',G,rough=.24,root=.50,coat=.25); vc=lambda n:two_col('3c0e78','b050dc',n,1.3)
    def hl(g): x=np.abs(g[:,0]); az=np.arctan2(x,g[:,2]-.35); y=np.interp(az,[0,.35,.70,1.0,1.2,1.4,1.7,2.,3.2],[8.99,8.97,8.90,8.72,8.42,8.35,8.20,7.65,7.45]); return ss(-.01,.05,g[:,1]-y)*(np.abs(g[:,0])<.82)
    def fv(p,t,r): g=H0.g(p); g0=H0.g(r); sg=np.where(g0[:,0]>0,1.,-1.); v=g-np.array([0,8.25,.20]); T=nz(np.stack([sg*np.maximum(v[:,1],.05),-np.abs(v[:,0])-.12,-.75*ss(-.1,1.,g0[:,2])*ss(.9,.0,t)-.15],1)); lo=ss(8.30,7.85,g[:,1])[:,None]; n=len(p); dn=nz(vec(n,sg*(.20*ss(8.,7.2,g[:,1])),-1.,-.12)); w=vec(n,np.sin(g0[:,1]*23+g0[:,0]*17),0,np.sin(g0[:,2]*29+g0[:,0]*23))*.10; D=so.d(p); gr=H0.dirin(so.g(p)); up=ss(8.0,8.5,g[:,1])[:,None]; dd=nz(T*(1-lo)+dn*lo+w); return H0.dirout(nz(dd-up*gr*((dd*gr).sum(1,keepdims=True)*.8+1.0*np.clip(D-.13,0,.5)[:,None])))
    def kp(S): g=H0.g(S.reshape(-1,3)).reshape(S.shape); return ~((np.abs(g[:,:,0])<.60)&(g[:,:,2]>.62)&(g[:,:,1]<8.90)&(g[:,:,1]>6.6)).any(1)
    long_hair('hair',0,dens(0,hl),fv,80000,2000,lambda n:2.7+1.0*rng.rand(n),vm,vc,off=.025,layer=(.02,.14),wave=.09,wavef=2.6,clump=.70,steps=54,keep=kp,r=.0028)
    from scipy.interpolate import CubicSpline
    from scipy.ndimage import gaussian_filter1d
    K=np.array([H0.w([-.70,8.45,.62]),H0.w([-.82,7.85,.72]),H0.w([-.84,7.2,.82]),[-1.52,6.25,.95],[-1.42,5.62,1.18],[-1.36,5.0,1.45],[-1.32,4.4,1.55],[-1.30,3.8,1.5]]); pa=CubicSpline(np.linspace(0,1,len(K)),K)(np.linspace(0,1,110))
    pa=gaussian_filter1d(pa,3,axis=0); S,c,T,R=braid(pa,.165,int(10000*Q)+600,8.5,rng); strands('braid',S,.0042,.0030,vm,col=np.clip(vc(len(S)),.002,.93),taper=.9)
    for t in (.30,.55,.76):
        i=int(t*(len(c)-1)); o=c[i]; tt=T[i]; r=R[i]*1.02; m,k=28,72; th,ph=np.meshgrid(np.linspace(0,2*np.pi,k,endpoint=False),np.linspace(0,2*np.pi,m,endpoint=False),indexing='ij'); u=nz(np.cross(tt,[0,0,1.])); w=np.cross(u,tt); rr=r+.030*np.cos(ph)*(1+.12*np.sin(th*12)); V=o+(u[None,None]*np.cos(th)[...,None]+w[None,None]*np.sin(th)[...,None]*.85)*rr[...,None]+tt*(.055*np.sin(ph))[...,None]; idx=np.arange(k*m).reshape(k,m); Fq=np.stack([idx,np.roll(idx,-1,0),np.roll(np.roll(idx,-1,0),-1,1),np.roll(idx,-1,1)],-1).reshape(-1,4); mesh('ring',V.reshape(-1,3),Fq,M['gold'],attrs={'Col':np.tile(rgb('dca650'),(k*m,1)),'cav':np.ones(k*m),'edge':np.ones(k*m)})
    # Ada: a crest like fire
    cr=lambda g:ss(.21,.12,np.abs(g[:,0]))*ss(9.02,9.12,g[:,1]+.45*ss(.9,.2,g[:,2]))*(g[:,2]<1.15)*(g[:,1]>7.7); A,B_=scatter(P,N,F,int(17000*Q)+1500,rng,dens(1,cr)); g=H1.g(A); th=np.arctan2(g[:,1]-8.15,g[:,2]-.35); d=np.stack([g[:,0]*1.6+.05*rng.randn(len(A)),np.sin(th)+.25,np.cos(th)*.75-.10],1); L=(.72+.42*ss(.6,1.7,th)*ss(3.0,2.0,th))*(.72+.4*rng.rand(len(A))); S=fur(A,B_,L,H1.dirout(nz(d)),rng,seg=14,lift=1.2,grav=-.05,clump=.13,cl_amt=.80,frizz=.07,spread=.055,lenvar=.25); strands('crest',S,.0044,.0010,grad('fire',[(.30,.01,.01),(.85,.07,.01),(.95,.25,.02),(.98,.62,.12)],rough=.28),col=.75+.25*rng.rand(len(S),1)*np.ones((1,3)),taper=.45)
    # lashes
    for h,k,up_,n in ((H0,0,.52,120),(H1,1,.66,120)):
        R=ER[k]; u=np.linspace(-.90,.90,n); y=up_*R*(1-.62*u*u)+.012; x=u*R; z=np.sqrt(np.clip((R+.062)**2-x*x-y*y,0,1)); q=np.stack([x,y+EYEY[k],z+EZ[k]],1); ln=(.17+.13*np.abs(u))*(.85+.3*rng.rand(n)); m=10; t=np.linspace(0,1,m)[None,:,None]; dr=nz(np.stack([u*1.0,.25+0*u,.85-.2*np.abs(u)],1)+rng.randn(n,3)*.06); S=q[:,None]+dr[:,None]*(ln[:,None,None]*t)+UP*(ln[:,None,None]*t**2*.75); strands('lash',h.w(S.reshape(-1,3)).reshape(S.shape),.0052,.0008,hair_mat('lash',G,melanin=.99,red=.2),taper=.2)

from studio import *; from body import Body,make_pose,vmask,marks; from groom import *; import mats, mh
def skin_mat(name,lips,lines=0.,rough=.43,sss=.45,scale=.085,radius=(1.,.32,.18),pores=1.,mottle=.6,lipgloss=.30,liner=0.,linercol=(.01,.006,.008),veins=0.,veincol=(.10,.10,.26),spec=.45,coat=.05,tone=(1.05,.70,.66)):
    g=G(name); p=g.attr('P0','Vector'); c=g.attr('Col'); uv=g.n('ShaderNodeUVMap',{'uv_map':'uv'}).outputs[0]
    def im(n):
        i=g.n('ShaderNodeTexImage',Vector=uv); f=mh.D+'textures/mpfb_%s.jpg'%n; i.image=bpy.data.images.load(f,check_existing=True); i.image.colorspace_settings.name='Non-Color'; return i.outputs[0]
    lp=g.ss(.25,.75,im('lips')); ld=g.ss(.2,.8,im('eyelids'))
    n1=g.noise(p,3.0,5.,.6); n2=g.noise(p,15.,4.,.6); n3=g.noise(p,70.,2.,.5)
    c=g.mix(g.mul(g.ss(.40,.70,n1),.60*mottle),c,g.mix(1.,c,tone,'MULTIPLY')); c=g.mix(g.mul(g.ss(.42,.72,n2),.40*mottle),c,g.mix(1.,c,(.84,.80,.88),'MULTIPLY'))
    if veins:
        q=g.warp(p,.30,2.2); a=g.m('ABSOLUTE',g.add(g.noise(q,2.4,3.,.5),-.5)); q2=g.warp(p,.18,5.); a2=g.m('ABSOLUTE',g.add(g.noise(q2,5.5,2.,.5),-.5)); k=g.m('MAXIMUM',g.ss(.017,.002,a),g.mul(g.ss(.018,.0,a2),.6)); k=g.mul(k,g.attr('veins','Fac')); c=g.mix(g.mul(k,veins),c,g.mix(.7,c,veincol))
    if liner: c=g.mix(g.mul(ld,liner),c,linercol)
    # lips with fine folds
    lc=g.mix(g.ss(.3,.7,n2),lips,tuple(x*.72 for x in lips)); c=g.mix(lp,c,lc)
    po=g.voro(p,30.,'F1'); po2=g.voro(p,55.,'F1'); q2=g.warp(p,.06,16.); ln=g.voro(q2,18.,'DISTANCE_TO_EDGE'); pk=g.attr('pore','Fac')
    h=g.add(g.mul(g.ss(.0,.45,po),.60),g.add(g.mul(g.ss(.0,.45,po2),.35),g.mul(g.ss(.0,.12,ln),.18))); h=g.add(h,g.mul(n3,.45)); h=g.mul(h,g.add(.30,g.mul(pk,.70)))
    lf=g.noise(g.vscale(p,(26,3.5,5)),1.,3.,.6); h=g.mix(lp,h,g.mul(lf,1.6)); b1=g.bump(h,.40*pores,.011); b2=g.bump(n2,.14,.035,b1)
    if lines:
        x=g.n('ShaderNodeSeparateXYZ',Vector=p).outputs; nn=g.noise(g.vscale(p,(1.2,3.,1.)),1.7,3.,.5); w=g.m('ABSOLUTE',g.m('SINE',g.mul(g.add(x[1],g.mul(nn,.32)),23.))); f=g.mul(g.ss(.0,.40,w),g.attr('wf','Fac')); w2=g.m('ABSOLUTE',g.m('SINE',g.add(g.mul(g.m('ABSOLUTE',x[0]),46.),g.mul(nn,3.)))); f2=g.mul(g.ss(.0,.5,w2),g.attr('wb','Fac')); b2=g.bump(g.add(f,f2),.55*lines,.030,b2)
    r=g.add(rough,g.mul(g.add(n2,-.5),.20)); r=g.add(r,g.mul(g.attr('oil','Fac'),-.13)); r=g.mix(lp,r,lipgloss); r=g.mix(g.mul(ld,.6),r,.28)
    return g.out(g.pbr(base=c,rough=r,normal=b2,sss=sss,radius=radius,sssscale=scale,spec=spec,coat=coat,coatrough=.25,coatnormal=b2))
class Portrait:
    def __init__(s,b,pose,seed=1): s.b=b; s.pose=pose; s.rng=np.random.RandomState(seed); s.L=vmask(b,'lips'); s.earm=vmask(b,'ears')
    def front(s,x,y,z0=2.4):
        x=np.asarray(x,float); y=np.broadcast_to(np.asarray(y,float),x.shape); z=np.full(x.shape,z0)
        for _ in range(60): z=z-np.maximum(s.b.d(np.stack([x,y,z],-1)),.0)*.8
        return np.stack([x,y,z],-1)
    def skin(s,mat,base,ymin=4.4,sub=3,socket=.35,socketcol=(.42,.26,.34),flush=.30,flushcol=(.62,.24,.20),stubble=0.,stubcol=(.16,.15,.18),veinsf=None,keepf=None,extra=None):
        b=s.b; V=b.V; col=np.ones((len(V),3))*np.array(base); q=np.abs(V[:,0]); e=b.eyes['l'][0]; R=b.eyes['l'][1]; fr=ss(.5,1.0,V[:,2])*ss(6.9,7.1,V[:,1])
        mixc=lambda c,k,t:c*(1-k[:,None])+np.array(t)*k[:,None]
        d=np.sqrt(((q-e[0])/1.25)**2+((V[:,1]-e[1]+.02)/.95)**2); col=mixc(col,socket*ss(.30,.13,d)*fr,socketcol)
        for (x,y,r,k) in ((.0,7.80,.20,.8),(.42,7.86,.26,.7),(.0,7.12,.22,.4)): dd=np.sqrt((q-x)**2+(V[:,1]-y)**2); col=mixc(col,flush*k*ss(r,.0,dd)*fr,flushcol)
        col=mixc(col,flush*.9*np.clip(s.earm,0,1),flushcol)
        if stubble: col=mixc(col,stubble*s.beard_zone(V),stubcol)
        if extra: col=extra(V,col)
        wf=ss(8.52,8.64,V[:,1])*ss(8.98,8.85,V[:,1])*ss(.52,.30,q)*fr; wb=ss(.11,.05,q)*ss(8.28,8.36,V[:,1])*ss(8.64,8.50,V[:,1])*fr
        pore=ss(.75,.1,q)*fr*.7+.3; oil=np.maximum(ss(.22,.05,q)*fr,ss(.35,.1,np.abs(V[:,1]-8.75))*fr*.7); ve=(veinsf(V) if veinsf else np.zeros(len(V)))
        ok=V[:,1]>ymin; fk=ok[b.F].all(1); 
        if keepf is not None: fk&=keepf(V)[b.F].any(1)
        used=np.unique(b.F[fk]); re=-np.ones(len(V),int); re[used]=np.arange(len(used)); return mesh('skin',s.pose(V[used]),re[b.F[fk]],mat,sub=sub,attrs={'P0':V[used],'wf':wf[used],'wb':wb[used],'Col':col[used],'pore':pore[used],'oil':oil[used],'veins':ve[used]},uv=b.UV[fk])
    def eyes(s,iris,gaze=(0,8.0,30.),only=None,sc=1.0,**k):
        for sd in ('l','r'):
            if only and sd not in only: continue
            c,R=s.b.eyes[sd]; eye(s.pose(c[None],1.)[0],R*sc,gaze,iris,seed=3 if sd=='l' else 8,**k)
    def lashes(s,mat,up=.13,low=.05,n=110,r=.0032,curl=1.,sides='lr'):
        h=s.b.h; out=[]
        for sd in sides:
            c,R=s.b.eyes[sd]
            for g,L,sg in ((f'helper-{sd}-eyelashes-2',up,1),(f'helper-{sd}-eyelashes-1',low,-1)):
                v=h.V[h.verts(g)]; d=np.linalg.norm(v-c,axis=1); near=v[d<np.quantile(d,.45)]; o=np.argsort(near[:,0]); X=near[o]; x=np.linspace(X[0,0],X[-1,0],n if sg>0 else n//2); x=x+s.rng.randn(len(x))*.002; P=np.stack([np.interp(x,X[:,0],np.convolve(np.pad(X[:,i],2,'edge'),np.ones(5)/5,'valid')) for i in range(3)],1); side=1 if sd=='l' else -1; u=(x-x.min())/(x.max()-x.min()); u=u if side>0 else 1-u
                l=L*(.45+.75*u)*(1-.35*ss(.92,1.,u))*(.75+.4*s.rng.rand(len(x))); m=9; t=np.linspace(0,1,m)[None,:,None]; dr=np.stack([side*(.05+.75*u**1.5)+s.rng.randn(len(x))*.07,np.full(len(x),.05*sg),np.ones(len(x))*.8],1); dr/=np.linalg.norm(dr,axis=1,keepdims=True); S=P[:,None]+dr[:,None]*l[:,None,None]*t+np.array([0,1.,0])*sg*(l[:,None,None]*t**2*.95*curl); out.append(S)
        for S in out: strands('lash',s.pose(S,1.),r,r*.15,mat,taper=.2)
    def brows(s,mat,pts,n=520,w=(.045,.05,.018),L=.115,r=.0036,mess=.10,up=.8,sides=(1,-1)):
        "pts: (x,y) of the middle line from the nose outwards, for the left side"
        p=np.array(pts,float); u=np.linspace(0,1,len(p))
        for sd in sides:
            t=s.rng.rand(n)**.9; x=np.interp(t,u,p[:,0]); y=np.interp(t,u,p[:,1]); wd=np.interp(t,np.linspace(0,1,len(w)),w); off=s.rng.uniform(-1,1,n); dx=np.interp(np.clip(t+.02,0,1),u,p[:,0])-np.interp(np.clip(t-.02,0,1),u,p[:,0]); dy=np.interp(np.clip(t+.02,0,1),u,p[:,1])-np.interp(np.clip(t-.02,0,1),u,p[:,1]); T=np.stack([dx,dy],1); T/=np.linalg.norm(T,axis=1,keepdims=True); nn=np.stack([-T[:,1],T[:,0]],1); q=np.stack([x,y],1)+nn*(off*wd)[:,None]
            P=s.front(q[:,0]*sd,q[:,1]); a=up*(1-t)**1.5*ss(-1.,.6,off)-.35*ss(-.2,1.,off)*t; D=T*np.cos(a)[:,None]+nn*np.sin(a)[:,None]; D=np.stack([D[:,0]*sd,D[:,1],np.zeros(n)],1)+s.rng.randn(n,3)*mess; N=s.b.g(P); D=nz(D-N*(D*N).sum(1,keepdims=True)); l=L*(.6+.6*s.rng.rand(n))*(1-.35*t); m=7; tt=np.linspace(0,1,m)[None,:,None]; S=P[:,None]+N[:,None]*(.004+.020*np.sin(tt*2.4))+D[:,None]*l[:,None,None]*tt; S=S-N[:,None]*(s.b.d(S)[...,None]<.004)*(s.b.d(S)[...,None]-.004); strands('brow',s.pose(S,1.),r*(.7+.6*s.rng.rand(n)),r*.2,mat,taper=.3)
    def fangs(s,mat,x=.115,L=.15,r=.030,top=None,out=.015,lean=.0):
        ly=s.b.V[s.L>.5]; c=(ly[:,1].min()+ly[:,1].max())/2 if top is None else top
        from scipy.spatial import cKDTree
        q0=np.abs(s.b.V[s.b.F].mean(1)); f0=(q0[:,0]<.45)&(np.abs(q0[:,1]-c)<.45)&(s.b.V[s.b.F].mean(1)[:,2]>.9); P0,_=s.b.fine(s.b.F[f0],5); T0=cKDTree(P0[:,:2])
        def surf(xs,ys):
            o=[]
            for a,e in zip(xs,ys): i=T0.query_ball_point([a,e],r*1.1+.010); o.append(P0[i][:,2].max() if len(i) else 1.5)
            return np.array(o)
        for sd in (1,-1):
            m=12; k=18; t=np.linspace(0,1,m); ys=c+.035-(L+.035)*t; xs=sd*(x+lean*t); f=surf(xs,ys); zz=np.maximum.accumulate(f)*.8+f*.2+r*.30*np.minimum(1,t*4); ax=zz+out*t-r*.55*(1-t)**2; ax=np.convolve(np.pad(ax,1,'edge'),[.25,.5,.25],'valid'); P=[]
            for i,ti in enumerate(t): rr=r*(1-ti**1.8)+.0012; q=np.linspace(0,2*np.pi,k,endpoint=False); P.append(np.stack([xs[i]+np.cos(q)*rr*.85,np.full(k,ys[i]),ax[i]+np.sin(q)*rr],1))
            V=np.concatenate(P); i=np.arange(m*k).reshape(m,k); F=np.stack([i[:-1],np.roll(i,-1,1)[:-1],np.roll(i,-1,1)[1:],i[1:]],-1).reshape(-1,4); mesh('fang',s.pose(V,1.),F,mat,sub=1)
    def beard_zone(s,P):
        "1 where a beard grows: jaw, chin, over the lip; nothing on the lips"
        x=np.abs(P[...,0]); y=P[...,1]; z=P[...,2]; l=s.b.V[s.L>.5]; ly0,ly1=l[:,1].min(),l[:,1].max(); cy=(ly0+ly1)/2; lx=l[:,0].max()
        top=np.interp(x,[0,.10,.22,lx+.06,lx+.16,.52,.62,.70],[ly0-.06,ly0-.09,ly0-.12,cy+.02,cy+.13,cy+.20,cy+.42,cy+.75]); jaw=ss(.03,-.05,y-top)*ss(6.72,6.86,y)*ss(.10,.34,z)
        mt=ss(ly1+.01,ly1+.045,y)*ss(ly1+.20-.25*x,ly1+.13-.25*x,y)*ss(lx+.10,lx+.0,x)*ss(1.,1.2,z); side=ss(lx-.02,lx+.05,x)*ss(lx+.20,lx+.10,x)*ss(ly1+.10,ly1-.02,y)*ss(cy-.2,cy-.05,y)*ss(.9,1.1,z); lipz=ss(1.05,.85,np.sqrt((x/(lx+.02))**2+((y-cy)/((ly1-ly0)/2+.035))**2)); return np.clip(np.maximum(np.maximum(jaw,mt),side)*(1-lipz),0,1)
    def scalp(s,n,dens,faces=None):
        b=s.b; e=s.earm[b.F].max(1); F=b.F[(e<.05)&(b.V[b.F][:,:,1].min(1)>7.)]; return scatter(b.V,b.N,F,n,s.rng,dens)

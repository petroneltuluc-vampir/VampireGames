# a figure = Person + head tools in the old head space + hanging cloth + materials + pictures
from person import *
import copy, mats
from human import Portrait, skin_mat
from groom import *
from body import Body, make_pose
from studio import lights
import sculpted
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def qem(V,F,n,W=None,el=2e-5):
    fn=TMP+'q_%d'%os.getpid(); W=np.ones(len(V)) if W is None else W; f=open(fn+'.i','wb'); f.write(np.array([len(V),len(F)],np.int32).tobytes()); f.write(V.astype(np.float32).tobytes()); f.write(F.astype(np.int32).tobytes()); f.write(np.zeros(len(F),np.int32).tobytes()); f.write(np.asarray(W,np.float32).tobytes()); f.close(); subprocess.check_call([W0_+'qem',fn+'.i',fn+'.o',str(n),str(el)]); d=open(fn+'.o','rb').read(); nv,nf=np.frombuffer(d[:8],np.int32); V=np.frombuffer(d[8:8+nv*12],np.float32).reshape(-1,3).astype(float); F=np.frombuffer(d[8+nv*12:8+nv*12+nf*12],np.int32).reshape(-1,3).astype(int); os.remove(fn+'.i'); os.remove(fn+'.o'); return V,F
W0_='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/lo/'
def rotv(ax,a): return axis(np.asarray(ax,float),math.radians(a))
class HeadView(Body):
    "the same body seen in the old head space (eyes at height 8.2): hair, skin and beard recipes work there"
    def __init__(s,b):
        h=b.h; base=b.eyes; hh=2.27; V=b.V; sol=V[np.unique(h.F[mh.faces_of('face_solid')])]; top=V[b.used][:,1].max(); s.sc=(top-sol[:,1].min())/hh
        e=(h.center('helper-l-eye')+h.center('helper-r-eye'))/2; s.of=np.array([0,e[1],e[2]])-np.array([0,8.2,1.30])*s.sc; s.h=copy.copy(h); s.h.V=(h.V-s.of)/s.sc; s.V=s.h.V; s.F=b.F; s.UV=b.UV; s.eyes={k:((c-s.of)/s.sc,R/s.sc) for k,(c,R) in base.items()}; s.k=1.; s.normals(); s.extra=None
    def T(s,P): return np.asarray(P,float)*s.sc+s.of
    def I(s,P): return (np.asarray(P,float)-s.of)/s.sc
    def with_dress(s,F): s.extra=F; return s # hair also stays outside of clothes and gear
    def d(s,P):
        a=Body.d(s,P)
        if s.extra is not None: a=np.minimum(a,s.extra.d(s.T(P))/s.sc)
        return a
    def g(s,P):
        a=Body.g(s,P)
        if s.extra is not None: k=s.extra.d(s.T(P))/s.sc<Body.d(s,P); q=s.extra.g(s.T(P)); a=np.where(k[...,None],q,a)
        return a
class Fig(Person):
    def __init__(s,name,h,sex,**k): Person.__init__(s,name,h,sex,**k); s.hv=HeadView(s.b); open(TMP+name+'.hd','w').write('%f %f %f %f\n'%(s.hv.sc,*s.hv.of)); s.sheets={}; s.M={}; s.rigid=[]; s.gear=None; s.obj=[]; s.lows={}; s.rec=None
    # ---- pose of the whole figure for pictures: turns per bone (degrees round x, y, z of the room), forward kinematics
    def pose(s,turns=None,move=(0,0,0)):
        t=turns or {}; par=PP.J['parent']; J=s.b.J; T=[None]*len(BN)
        for i,n in enumerate(BN):
            M=np.eye(4); a=J.get(n,s.b.RB[n]); R=np.eye(3)
            for ax,v in zip(np.eye(3),t.get(n,(0,0,0))):
                if v: R=rotv(ax,v)@R
            M[:3,:3]=R; M[:3,3]=a-R@a; T[i]=M if par[i]<0 else T[par[i]]@M
        s.T=np.array(T); s.T[:,:3,3]+=np.asarray(move,float); s.posed=bool(t); return s
    def bend(s,P,W=None):
        P=np.asarray(P,float); sh=P.shape; Q=P.reshape(-1,3)
        if not getattr(s,'posed',False): return P
        W=s.b.weights(Q) if W is None else np.asarray(W).reshape(-1,len(BN)); o=np.zeros_like(Q)
        for i in range(len(BN)):
            k=W[:,i]>1e-4
            if k.any(): o[k]+=W[k,i,None]*(Q[k]@s.T[i][:3,:3].T+s.T[i][:3,3])
        return o.reshape(sh)
    def headpose(s,P,w=None): # head space -> room, for hair, eyes ...
        return s.bend(s.hv.T(P),None if w is None else s.hw(P,w))
    def hw(s,P,w):
        P=np.asarray(P,float).reshape(-1,3); W=np.zeros((len(P),len(BN))); W[:,BI['Head']]=1; return W
    def port(s,seed=1): s.p=Portrait(s.hv,s.headpose,seed); return s.p
    # ---- hanging cloth: a sheet from a top line downwards, falls by itself
    def sheet(s,name,top,down,nu,nv,W,over=(),key='',mat='cape',lining=None,frames=60,pin=None,uvs=(1,1),thick=.02,keep=None,flip=False,out=.06,hidetop=False,**sim):
        """top(u)->points of the upper edge; down(u,t)->offset from there; W(u,t)->weights (n,bones); wave amount: s.wave[name](u,t)"""
        import inspect
        src=lambda f:inspect.getsource(f) if callable(f) else repr(f); u,t=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv)); u=u.ravel(); t=t.ravel(); i=np.arange(nu*nv).reshape(nv,nu); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); F=F[:,::-1] if flip else F
        P=top(u)+down(u,t); k=s.tag(name,np.round(P,3).tobytes(),key,nu,nv,sorted(sim.items()),frames,src(pin),[s.cl[o]['key'] for o in over if o in s.cl],*([[s.sheets[o[1:]]['key'] for o in over if o[0]=='@'],out,hidetop] if any(o[0]=='@' for o in over) or hidetop else [])); f=TMP+'s_%s_%s_%s.npz'%(s.name,name,k)
        if os.path.exists(f): Q=np.load(f)['Q']
        else:
            t0=time.time(); col=[(s.V0,s.F0)]+[(s.sheets[n[1:]]['V'],s.sheets[n[1:]]['F']) if n[0]=='@' else (s.cl[n]['V'],s.cl[n]['F']) if n in s.cl else s.low(n) for n in over]; pn=(t<1e-6).astype(float) if pin is None else pin(u,t); Q=simulate(P,F,col,pin=pn,grow=0.,frames=frames,**sim); s.say('sheet',name,len(P),'points %.1fs'%(time.time()-t0)); np.savez(f,Q=Q)
        H=getattr(s,'full',None)
        if H is not None and out: # never inside the figure
            tw=ss(.0,.05,t) if hidetop else np.ones(len(t))
            for _ in range(4): d=H.d(Q); g=H.g(Q); Q=Q+g*(np.clip(out-d,0,.25)*tw)[:,None]
            i_=np.arange(nu*nv).reshape(nv,nu); q=Q.reshape(nv,nu,3); m=q.copy(); m[1:-1,1:-1]=(q[1:-1,1:-1]*2+q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:])/6; Q=m.reshape(-1,3); d=H.d(Q); Q=Q+H.g(Q)*(np.clip(out*.8-d,0,.2)*tw)[:,None]
        for o_ in over: # stays outside of the other hanging cloth
            if o_[0]!='@': continue
            c_=s.sheets[o_[1:]]; f_=c_['F']; q_=np.concatenate([c_['V'],c_['V'][f_].mean(1)]); m_=vnormals(c_['V'],f_); m_=np.concatenate([m_,m_[f_].mean(1)]); m_/=np.linalg.norm(m_,axis=1,keepdims=True)+1e-9; m_*=np.sign((m_*(q_-np.array([0,0,.15]))*np.array([1,0,1])).sum(1).mean()); T_=cKDTree(q_)
            for _ in range(5): dd,ii=T_.query(Q); h_=((Q-q_[ii])*m_[ii]).sum(1); Q=Q+m_[ii]*np.where((dd<.9)&(h_>-.8),np.clip(.09-h_,0,.2),0.)[:,None]
        s.sheets[name]=dict(V=Q,F=F,u=u,t=t,nu=nu,nv=nv,W=W(u,t),mat=mat,lining=lining,thick=thick,key=k,uvs=uvs,keep=keep); return s.sheets[name]
    def low(s,n):
        "a rough mesh of a grid file (for collisions)"
        if n not in s.lows: F=Field.file(OUT+n+'.grid'); from skimage.measure import marching_cubes; V,f,_,_=marching_cubes(F.D[::2,::2,::2],.0); V=V*F.h*2+F.o; f=f.astype(int); f=f if (V[f[:,0]]*np.cross(V[f[:,1]],V[f[:,2]])).sum()>0 else f[:,::-1]; V,f=qem(V,f,9000); s.lows[n]=(V,f)
        return s.lows[n]
    # ---- everything into the scene
    def put(s,name,V,F,mat,W=None,sub=0,attrs=None,uv=None):
        if s.rec is not None: s.rec.append((np.asarray(V,float),s.b.weights(V) if W is None else np.asarray(W)))
        o=mesh(name,s.bend(V,W),F,mat,sub=sub,attrs=attrs,uv=uv); s.obj.append(o); return o
    def cloth(s,sub=1):
        for n,c in s.cl.items():
            m=s.M.get(n)
            if m is None: continue
            N=vnormals(c['V'],c['F']); o=s.put('cl_'+n,c['V'],c['F'],m,c['W'],attrs={'P0':c['R'],'PQ':pq(s.A,c['R']),'Col':np.ones((len(N),3))*.5,'cav':np.ones(len(N)),'edge':np.ones(len(N))}); md=o.modifiers.new('so','SOLIDIFY'); md.thickness=.035; md.offset=-1.; md=o.modifiers.new('su','SUBSURF'); md.levels=sub; md.render_levels=sub
        for n,c in s.sheets.items():
            uv=np.stack([c['u'],1-c['t']],1); N=vnormals(c['V'],c['F']); at={'PQ':np.stack([c['u']*3.2,c['V'][:,1],0*c['u']],1),'Col':np.ones((len(N),3))*.5,'cav':np.ones(len(N)),'edge':np.ones(len(N)),'P0':c['V']}; F=c['F']; th=c['thick']
            if c['keep'] is not None: F=F[c['keep'](c['u'],c['t'])[F].all(1)]
            for side in (0,1):
                m=s.M[c['mat'] if side==0 else (c['lining'] or c['mat'])]; V=c['V']+N*(th/2 if side==0 else -th/2); f=F if side==0 else F[:,::-1]; o=s.put('sh_%s%d'%(n,side),V,f,m,c['W'],attrs=at,uv=uv[f.reshape(-1)]); md=o.modifiers.new('su','SUBSURF'); md.levels=sub; md.render_levels=sub
    def parts(s,name,skip=()):
        "what the sculptor made"
        for f in sorted(__import__('glob').glob(OUT+name+'_*.bin')):
            k=os.path.basename(f)[len(name)+1:-4]
            if k in skip: continue
            if k not in s.M: print('no material for',k); continue
            P,F,C=sculpted.load(f); s.put('p_'+k,P,F,s.M[k],s.gearw(P,k),attrs={'Col':C[:,:3],'cav':C[:,3],'edge':C[:,4],'P0':P,**({'PQ':pq(s.A,P)} if s.M[k].get('pq') else {})})
    def gearw(s,P,k):
        W=s.b.weights(P,8)
        for r in s.rigid: # r(P,material)->(mask, bone or {bone:weight})
            m,b=r(P,k)
            if m.any():
                W[m]=0
                for n,v in (b.items() if isinstance(b,dict) else ((b,1.),)): W[m,BI[n]]=v
        return W
def view(what,H=1.):
    t={'front':([0,9.3,0],20.4,(0,0)),'bust':([0,15.4,.5],7.4,(0,0)),'face':([0,16.45,.8],3.6,(0,0)),'half':([0,13.4,.3],11.5,(0,0)),'legs':([0,4.6,0],10.5,(0,0))}[what]; return t
def shoot(path,what='front',yaw=0.,w=700,h=900,spp=24,k=1.,bloom=0.,aim=None,H=None,pitch=0.,flip=False,kred=1.,exposure=0.):
    "light and camera turned round the figure by yaw degrees"
    s=bpy.context.scene; s.render.resolution_x=w; s.render.resolution_y=h; s.cycles.samples=spp; s.view_settings.exposure=exposure; t,HH,_=view(what); t=np.array(aim if aim is not None else t,float); HH=H or HH; keep=set(bpy.data.objects); z=HH/7.4
    c=t+np.array([0,.8*z,0]) if what!='face' else t; f=max(1.,z*.9); s0=1.
    def ar(p,tt,size,power,color=(1,1,1),**q): return area(p,tt,size*f,power*f*f,color,**q)
    sg=-1 if flip else 1; P=lambda x,y,zz:c+np.array([x*sg,y,zz])*f
    ar(P(-6.4,4.8,5.6),c,2.6,1150*k,(1.,.93,.84)); ar(P(6.5,.5,6.5),c,6.,110*k,(.55,.65,1.)); ar(P(-5.5,2.2,-4.8),c,1.8,1500*k,(.25,.55,1.),size_y=5.); ar(P(5.6,2.,-4.6),c,1.8,1900*k*kred,(1.,.22,.25),size_y=5.); ar(P(.6,7.5,-2.4),c,2.6,420*k,(.85,.9,1.)); ar(P(.8,-6.5,5.),c,5.,90*k,(1.,.62,.5)); ar(P(-1.7,1.9,10.),c,.8,55*k,vis_diffuse=False); world(k=1.6)
    cam=camera(t,HH,dist=60. if what in('front','legs') else 26.); new=[o for o in bpy.data.objects if o not in keep]
    piv=bpy.data.objects.new('piv',None); bpy.context.collection.objects.link(piv)
    for o in new: o.parent=piv
    piv.rotation_euler=(0,0,math.radians(yaw))
    render(path,bloom=bloom); 
    for o in new: bpy.data.objects.remove(o)
    bpy.data.objects.remove(piv)
def pq(A,P):
    "pattern coordinates on clothes: round the trunk or the arm, and along it"
    a=A.armness(P)>0; q=np.array(P); q[:,0]=np.abs(q[:,0]); J=A.J; s0,e0,w0=J['L_UpperArm'],J['L_Forearm'],J['L_Hand']; t=A.arm(P); c=np.where((t<1)[:,None],s0+(e0-s0)*t[:,None],e0+(w0-e0)*np.clip(t-1,0,2)[:,None]); u=e0-s0; u/=np.linalg.norm(u); o=np.cross([0,0,1.],u); o/=np.linalg.norm(o); fr=np.cross(u,o); v=q-c; an=np.arctan2(v@fr,v@o); return np.where(a[:,None],np.stack([an*.62,-t*2.75,0*t],1),np.stack([np.arctan2(P[:,0],P[:,2]+.1)*1.5,P[:,1],0*t],1))
def fill(V0,W0,V): d,i=cKDTree(V0).query(V); return W0[i]

def ring(F,y,a,off=.05,zc=.15,r1=2.5,xc=0.):
    "the place where a ray from the middle (angle a: 0 front, + to the left) leaves the figure at height y"
    a=np.asarray(a,float); y=np.broadcast_to(np.asarray(y,float),a.shape); D=np.stack([np.sin(a),0*a,np.cos(a)],-1); C=np.stack([0*a+xc,y,0*a+zc],-1); r=np.full(a.shape,r1)
    for _ in range(60): r=np.maximum(.2,r-np.maximum(F.d(C+D*r[...,None])-off,0)*.7)
    return C+D*r[...,None]
def wcape(u,t):
    k=np.clip(1.05-t*.9,.15,1); W=np.zeros((len(u),len(BN))); W[:,BI['Spine2']]=k; W[:,BI['Pelvis']]=1-k; return W
def capew(f,name='cape',top=None,len_=13.2,flare=1.6,folds=7,back=1.15,amp=.30,nu=73,nv=61,mat='cape',lining='red',over=(),key='',y0=.9,bot=None,**k):
    "top: points of the upper edge from the right to the left side (n x 3)"
    top=np.asarray(top,float); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(top,axis=0),axis=1))]); L/=L[-1]; tp=lambda u:np.stack([np.interp(u,L,top[:,i]) for i in range(3)],-1); mx=np.abs(top[:,0]).max()
    def down(u,t):
        P=tp(u); s=t**.85; F_=getattr(f,'full',None); y1=y0+.35*np.abs(2*u-1)**2+(bot(u) if bot is not None else 0); x=P[:,0]*(1+(flare-1)*s); ph=2*np.pi*folds*u+.9*np.sin(5*u); fo=np.cos(ph)*amp*ss(.0,.5,t); z=P[:,2]*(1-s)+(-back-.35*(1-(P[:,0]/mx)**2)-.25*t)*s; q=np.stack([x+np.sin(ph)*amp*.5*ss(.1,.6,t),P[:,1]+(y1-P[:,1])*t,z+fo],-1)
        if F_ is not None:
            Z=np.full(len(u),-4.2)
            for _ in range(70): Z+=np.clip(F_.d(np.stack([q[:,0],q[:,1],Z],-1))-.14,0,.3)*.85*(Z<.5)
            q[:,2]=np.where(t>1e-6,np.minimum(q[:,2],Z),q[:,2])
        return q-P
    c=f.sheet(name,tp,down,nu,nv,wcape,over=over,key=key+repr((len_,flare,folds,back,amp)),mat=mat,lining=lining,flip=True,**k); c['wave']=.001+c['t']; return c
def wskirt(f,P,follow=1.):
    "a skirt goes with the legs below it: thigh, from the knee on partly the lower leg, between the legs from one to the other"
    J=f.b.J; hy=J['L_Thigh'][1]; ky=J['L_Calf'][1]; x,y=P[:,0],P[:,1]; L=ss(-.55,.55,x); a=ss(hy+1.1,hy-1.0,y)*follow; b=ss(ky+.9,ky-1.9,y); th=a*(.95-.58*b); ca=a*.42*b; W=np.zeros((len(P),len(BN)))
    W[:,BI['L_Thigh']]=th*L; W[:,BI['R_Thigh']]=th*(1-L); W[:,BI['L_Calf']]=ca*L; W[:,BI['R_Calf']]=ca*(1-L); W[:,BI['Pelvis']]=1-th-ca; return W
def skirt(f,name,F,a0,a1,ytop,ybot,off=.06,flare=.35,folds=8,amp=.10,nu=49,nv=33,mat='cape',lining='red',over=(),key='',wave=.4,follow=.62,frames=36,zc=.15,side=True,**k):
    "a part of a skirt from angle a0 to a1 round the figure (0 front, + to the left side)"
    yt=ytop if callable(ytop) else (lambda a:np.full(np.shape(a),float(ytop))); ra=lambda u:a0+(a1-a0)*u; T=lambda u:ring(F,yt(ra(u)),ra(u),off,zc)
    def down(u,t):
        a=ra(u); P=T(u); yb=ybot(a) if callable(ybot) else ybot; ph=2*np.pi*folds*u+.7*np.sin(4*u); r=flare*t+amp*np.cos(ph)*ss(.0,.6,t); Q=P.copy(); d=np.stack([np.sin(a),0*a,np.cos(a)],-1); Q=Q+d*r[:,None]; Q[:,1]=P[:,1]+(yb-P[:,1])*t; m=ring(F,Q[:,1],a,off*.8,zc); far=((m-np.array([0,0,zc]))[:,[0,2]]**2).sum(1)>((Q-np.array([0,0,zc]))[:,[0,2]]**2).sum(1); Q[far]=m[far]; return Q-P
    P0=T(np.linspace(0,1,nu)); c=f.sheet(name,T,down,nu,nv,lambda u,t:np.zeros((len(u),len(BN))),over=over,key=key+repr((a0,a1,flare,folds,amp,off)),mat=mat,lining=lining,frames=frames,**k); c['W']=wskirt(f,c['V']); c['wave']=.001+wave*c['t']; return c
def edge(name,base,trim,uw=.045,vw=.03,both=True,top=False,inner=None,pat=None):
    "a cloth material with a golden border along the edges of a sheet (uv); base, trim: functions g->shader"
    g=G(name); uv=g.n('ShaderNodeSeparateXYZ',Vector=g.n('ShaderNodeUVMap',{'uv_map':'uv'}).outputs[0]).outputs; u,v=uv[0],uv[1]; d=g.m('MINIMUM',g.mul(g.m('MINIMUM',u,g.add(1.,g.mul(u,-1.))),1/uw) if both else 9.,g.mul(v,1/vw))
    if top: d=g.m('MINIMUM',d,g.mul(g.add(1.,g.mul(v,-1.)),1/vw))
    k=g.ss(1.05,.95,d); 
    if inner: k=g.m('MAXIMUM',k,g.mul(g.ss(inner[0]-.08,inner[0],d),g.ss(inner[1]+.08,inner[1],d)))
    if pat is not None: k=g.m('MAXIMUM',k,pat(g,u,v,d))
    return g.out(g.n('ShaderNodeMixShader',i0=k,i1=base(g),i2=trim(g)).outputs[0])
def velv(col,sheen,k=.5,rough=.85): return lambda g:(lambda p:(lambda n,w:g.pbr(base=g.mix(n,tuple(x*.7 for x in col),tuple(min(1,x*1.25) for x in col)),rough=rough,sheen=k,sheenrough=.35,sheentint=sheen,spec=.2,normal=g.bump(g.add(w,g.mul(n,.6)),.25,.012)))(g.noise(p,4.,5.,.6),g.noise(p,60.,2.,.5)))(g.pos())
def goldt(tint=(.95,.62,.25),rough=.34): return lambda g:(lambda p:(lambda n,w:g.pbr(base=g.mix(n,tint,tuple(x*.6 for x in tint)),metal=1.,rough=rough,normal=g.bump(g.add(w,n),.5,.02)))(g.noise(p,9.,4.,.6),g.voro(p,14.,'F1')))(g.pos())
def rim(a): return a
BAKE=False
def skinpart(f,mat,base,only=None,**k):
    "the skin where no cloth lies over it"
    p=f.p; V=f.b.V; hid=np.ones(len(V),bool); 
    if getattr(f,'dress',None) is not None: hid=f.dress.d(V)>-.075
    if getattr(f,'full',None) is not None: hid=hid&(f.full.d(V)>-.045)
    if any(k_ in getattr(f,'M',{}) for k_ in ('boot','rubber','plast')): hid=hid&(V[:,1]>.80) # feet are in shoes
    if BAKE and 'stubble' in k: k['stubble']=min(1.,k['stubble']*2.1)
    if f.rec is not None: # bare skin keeps the bones of the body
        Q=f.V1; h_=(np.ones(len(Q),bool) if getattr(f,'dress',None) is None else f.dress.d(Q)>-.075)&(np.ones(len(Q),bool) if getattr(f,'full',None) is None else f.full.d(Q)>-.045); f.rec.append((Q[h_],f.W1[h_]))
    return p.skin(mat,base,ymin=-99.,keepf=(lambda Q:hid if only is None else hid&only(V)),**k)

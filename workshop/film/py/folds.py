# wrinkles and folds of an old angry king, painted as a height picture on the skin (16 bit): R height, G colour of the grooves
import numpy as np, cv2; from scipy.spatial import cKDTree; from scipy.ndimage import gaussian_filter
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return t*t*(3-2*t)
L=[ # depth, width, points (x,y) of one half; both=mirrored
 (1.0,.024,[(.150,7.815),(.205,7.755),(.270,7.665),(.318,7.565),(.345,7.455),(.350,7.36)]),
 (.45,.016,[(.262,7.462),(.292,7.385),(.305,7.30),(.300,7.22)]),
 (.85,.013,[(.150,8.100),(.200,8.050),(.270,8.018),(.350,8.015),(.425,8.045),(.468,8.090)]),
 (.60,.016,[(.165,8.055),(.225,7.995),(.300,7.955),(.385,7.950),(.465,7.985)]),
 (.30,.010,[(.200,8.085),(.270,8.055),(.350,8.050),(.410,8.075)]),
 (.60,.009,[(.462,8.178),(.520,8.205),(.585,8.250)]),(.70,.009,[(.465,8.160),(.530,8.165),(.610,8.185)]),(.62,.009,[(.462,8.140),(.525,8.120),(.600,8.105)]),(.50,.009,[(.452,8.112),(.505,8.075),(.570,8.030)]),(.35,.008,[(.440,8.080),(.490,8.030),(.540,7.975)]),
 (1.0,.016,[(.040,8.285),(.050,8.355),(.058,8.430),(.050,8.520),(.036,8.590)]),(.62,.013,[(.098,8.375),(.112,8.440),(.112,8.505),(.098,8.560)]),
 (.75,.012,[(0,8.262),(.040,8.264),(.078,8.274)]),(.50,.010,[(0,8.228),(.035,8.230),(.070,8.238)]),
 (.50,.010,[(.050,8.150),(.085,8.120),(.120,8.080)]),(.42,.010,[(.060,8.185),(.100,8.160),(.135,8.125)]),(.36,.010,[(.055,8.110),(.085,8.075),(.112,8.035)]),
 (.60,.012,[(.160,8.215),(.225,8.258),(.310,8.275),(.395,8.255),(.460,8.210)]),
 (.34,.030,[(.520,7.960),(.480,7.840),(.462,7.700),(.470,7.560)]),(.25,.014,[(.560,7.900),(.525,7.780),(.510,7.650)]),(.22,.012,[(.420,7.900),(.400,7.800),(.395,7.700)]),
 (.40,.012,[(.030,7.665),(.034,7.605)]),
]
def forehead(rng):
    o=[]
    for y,d in((8.615,.55),(8.690,.75),(8.770,.80),(8.850,.62),(8.925,.42)):
        ph=rng.uniform(0,6.28,3); x=np.linspace(-.47,.47,40); yy=y+.016*np.sin(x*5+ph[0])+.008*np.sin(x*13+ph[1])-.09*x*x; brk=np.sin(x*9+ph[2])
        a=0
        for i in range(1,41):
            if i==40 or (brk[i-1]>.86): 
                if i-a>4: o.append((d,.013,list(zip(x[a:i],yy[a:i]))))
                a=i+1
    return o
def make(P,F,uv,out,N=2048):
    "P: points in the workshop pose of the head, F: quads, uv: per corner"
    rng=np.random.RandomState(4); hd=(P[F][:,:,1].min(1)>6.3)&(P[F][:,:,2].min(1)>-.1)&(np.abs(P[F][:,:,0]).max(1)<1.); Fh=F[hd]; UV=uv.reshape(-1,4,2)[hd]
    img=np.zeros((N,N,3),np.float32); w=np.zeros((N,N),np.float32)
    # a position for every texel of the face
    for tri in((0,1,2),(0,2,3)):
        A=UV[:,tri]*N; X=P[Fh][:,tri]; lo=np.floor(A.min(1)).astype(int); hi=np.ceil(A.max(1)).astype(int)
        for t in range(len(A)):
            x0,y0=lo[t]; x1,y1=hi[t]; 
            if x1-x0>200 or y1-y0>200: continue
            gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5); a,b,c=A[t]; D=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
            if abs(D)<1e-9: continue
            u=((gx-a[0])*(c[1]-a[1])-(c[0]-a[0])*(gy-a[1]))/D; v=((b[0]-a[0])*(gy-a[1])-(gx-a[0])*(b[1]-a[1]))/D; k=(u>=-.12)&(v>=-.12)&(u+v<=1.12); xi=np.clip(gx[k].astype(int),0,N-1); yi=np.clip(gy[k].astype(int),0,N-1); q=X[t,0]+u[k][:,None]*(X[t,1]-X[t,0])+v[k][:,None]*(X[t,2]-X[t,0]); img[yi,xi]=q; w[yi,xi]=1
    m=w>0; Q=img[m]; h=np.zeros(len(Q)); g=np.zeros(len(Q)); fr=P[(P[:,2]>.35)&(P[:,1]>6.6)]; T2=cKDTree(fr[:,:2]); LL=[]
    for d,wd,p in L: LL.append((d,wd,p)); LL.append((d*rng.uniform(.8,1.),wd,[(-x,y+rng.uniform(-.006,.006)) for x,y in p]))
    LL+=forehead(rng)
    for d,wd,p in LL:
        p=np.array(p,float); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]); t=np.linspace(0,s[-1],max(8,int(s[-1]/.004))); 
        from scipy.interpolate import PchipInterpolator
        c=np.stack([PchipInterpolator(s,p[:,0])(t),PchipInterpolator(s,p[:,1])(t)],-1); c+=np.stack([np.interp(t,np.linspace(0,s[-1],9),rng.uniform(-1,1,9)),np.interp(t,np.linspace(0,s[-1],9),rng.uniform(-1,1,9))],-1)*.0035; dd,ii=T2.query(c,k=6); z=np.array([fr[i][:,2].max() if True else 0 for i in ii]); z=gaussian_filter(z,3); C=np.concatenate([c,z[:,None]],1); fade=ss(0,.16,t/s[-1])*ss(1.,.80,t/s[-1]); K=cKDTree(C[:,:2]); near=(np.abs(Q[:,0]-c[:,0].mean())<1.)&(Q[:,2]>.3); q=Q[near]; e,j=K.query(q[:,:2],distance_upper_bound=wd*5); ok=np.isfinite(e); idx=np.where(near)[0][ok]; e=e[ok]; f=fade[j[ok]]*d
        h[idx]+=f*(-np.exp(-(e/wd)**2)+.42*np.exp(-((e-2.1*wd)/(1.25*wd))**2)); g[idx]=np.maximum(g[idx],f*np.exp(-(e/(1.15*wd))**2))
    H=np.zeros((N,N),np.float32); C=np.zeros((N,N),np.float32); H[m]=h; C[m]=g; k=np.ones((3,3)); 
    im=np.zeros((N,N,3),np.uint16); im[...,2]=np.clip((H*.35+.6)*65535,0,65535); im[...,1]=np.clip(C*65535,0,65535); im[...,0]=(m*65535); cv2.imwrite(out,im[::-1]); print('folds',m.mean(),H.min(),H.max(),C.max())
def attach(mat,img,bpy):
    t=mat.node_tree; n=t.nodes; l=t.links; b=[x for x in n if x.type=='BSDF_PRINCIPLED'][0]; uv=n.new('ShaderNodeUVMap'); uv.uv_map='uv'; i=n.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(img); i.image.colorspace_settings.name='Non-Color'; i.interpolation='Cubic'; l.new(uv.outputs[0],i.inputs[0]); s=n.new('ShaderNodeSeparateColor'); l.new(i.outputs[0],s.inputs[0]); v=n.new('ShaderNodeValue'); v.name='fold'; v.outputs[0].default_value=1.
    m1=n.new('ShaderNodeMath'); m1.operation='MULTIPLY'; m1.inputs[1].default_value=.85; l.new(v.outputs[0],m1.inputs[0]); q=n.new('ShaderNodeBump'); q.inputs['Distance'].default_value=.055; l.new(m1.outputs[0],q.inputs['Strength']); l.new(s.outputs[0],q.inputs['Height']); old=b.inputs['Normal'].links[0].from_socket; l.new(old,q.inputs['Normal']); l.new(q.outputs[0],b.inputs['Normal'])
    if b.inputs.get('Coat Normal') and b.inputs['Coat Normal'].links: l.new(q.outputs[0],b.inputs['Coat Normal'])
    m2=n.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=.62; l.new(s.outputs[1],m2.inputs[0]); m3=n.new('ShaderNodeMath'); m3.operation='MULTIPLY'; m3.use_clamp=True; l.new(m2.outputs[0],m3.inputs[0]); l.new(v.outputs[0],m3.inputs[1]); x=n.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; src=b.inputs['Base Color'].links[0].from_socket; A=[z for z in x.inputs if z.type=='RGBA']; l.new(src,A[0]); A[1].default_value=(.42,.24,.24,1); l.new(m3.outputs[0],x.inputs[0]); l.new([z for z in x.outputs if z.type=='RGBA'][0],b.inputs['Base Color'])

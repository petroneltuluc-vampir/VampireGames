import bpy,sys,math,numpy as np
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
RES=int(sys.argv[1]); SPP=int(sys.argv[2]); OUT=sys.argv[3]; HAIRK=float(sys.argv[4]) if len(sys.argv)>4 else 1
S0='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; B=S0+'rb/repo/Assets/Avatars/Professions/Business_Male_01/'; T=B+'Textures/m005_'
rs=np.random.RandomState(7)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
bpy.ops.import_scene.fbx(filepath=B+'Export/Business_Male_01.fbx',use_anim=False)
arm=bpy.data.objects['Bip01']; ob=[o for o in bpy.data.objects if o.type=='MESH'][0]; me=ob.data
rest=np.array([ob.matrix_world@v.co for v in me.vertices])
# arms down, a stern look
def turn(name,axis,deg):
    pb=arm.pose.bones.get(name)
    if not pb: print('no bone',name); return
    M=arm.matrix_world@pb.matrix; c=M.translation; R=Matrix.Translation(c)@Matrix.Rotation(math.radians(deg),4,axis)@Matrix.Translation(-c); pb.matrix=arm.matrix_world.inverted()@R@M; bpy.context.view_layer.update()
def move(name,d):
    pb=arm.pose.bones.get(name)
    if not pb: print('no bone',name); return
    M=arm.matrix_world@pb.matrix; pb.matrix=arm.matrix_world.inverted()@Matrix.Translation(Vector(d))@M; bpy.context.view_layer.update()
turn('Bip01 L Clavicle','Y',8); turn('Bip01 R Clavicle','Y',-8); turn('Bip01 L UpperArm','Y',62); turn('Bip01 R UpperArm','Y',-62)
for s,k in (('L',1),('R',-1)): move(f'Bip01 {s}InnerEyebrow',(-.0026*k,-.0012,-.0066)); move(f'Bip01 {s}OuterEyebrow',(0,0,.0030)); move(f'Bip01 {s}EyeBlinkTop',(0,0,-.0022))
move('Bip01 MMiddleEyebrow',(0,-.0008,-.0042))
dg=bpy.context.evaluated_depsgraph_get(); ev=ob.evaluated_get(dg).to_mesh(); pos=np.array([ob.matrix_world@v.co for v in ev.vertices])
uvl=np.array([d.uv for d in me.uv_layers.active.data]); me.calc_loop_triangles()
tri=np.array([t.vertices for t in me.loop_triangles]); tl=np.array([t.loops for t in me.loop_triangles]); tm=np.array([t.material_index for t in me.loop_triangles]); names=[m.name for m in me.materials]; iH=[i for i,n in enumerate(names) if 'head' in n][0]; iO=[i for i,n in enumerate(names) if 'opacity' in n][0]
_s=lambda a,b,t:(lambda q:q*q*(3-2*q))(np.clip((t-a)/(b-a),0,1))
_g=lambda t,c,w:np.exp(-((t-c)/w)**2)
def sculpt(q):
    q=q.copy(); x,y,z=q[:,0].copy(),q[:,1].copy(),q[:,2].copy(); ax=np.abs(x); sg=np.sign(x); hd_=_s(1.555,1.585,z); fr=_s(-.045,-.095,y)
    nose=_g(z,1.655,.020)*_s(.030,.012,ax)*_s(-.112,-.124,y); q[:,0]+=x*.34*nose; q[:,1]-=.0035*nose
    br=_g(z,1.7045,.0085)*fr*_s(.066,.045,ax); q[:,1]-=.0068*br; q[:,2]-=.0030*br
    gl=_g(z,1.701,.007)*_g(ax,.011,.006)*fr; q[:,1]-=.003*gl
    ch=_g(z,1.658,.013)*_g(ax,.062,.018)*_s(-.03,-.07,y); q[:,0]+=sg*.0045*ch; q[:,1]-=.0045*ch
    hol=_g(z,1.632,.012)*_g(ax,.058,.014)*_s(-.03,-.07,y); q[:,0]-=sg*.002*hol
    jaw=_s(1.655,1.605,z)*hd_*_s(.03,.06,ax); q[:,0]+=sg*.0075*jaw
    return q
pos=sculpt(pos)
# ---------- pictures ----------
def load(p): im=bpy.data.images.load(p); a=np.empty(im.size[0]*im.size[1]*im.channels,np.float32); im.pixels.foreach_get(a); return im,a.reshape(im.size[1],im.size[0],im.channels)[::-1,:,:3].copy()
def store(name,a,data=False):
    im=bpy.data.images.new(name,a.shape[1],a.shape[0],float_buffer=False,is_data=data); q=np.ones(a.shape[:2]+(4,),np.float32); q[...,:3]=np.clip(a,0,1); im.pixels.foreach_set(q[::-1].ravel()); im.pack(); return im
_,H=load(T+'head_color.tga'); n=H.shape[0]; YY,XX=np.mgrid[0:n,0:n]/n
ss=lambda a,b,t:(lambda q:q*q*(3-2*q))(np.clip((t-a)/(b-a),0,1))
def blob(cx,cy,rx,ry,soft): return ss(1+soft,1-soft*.5,np.hypot((XX-cx)/rx,(YY-cy)/ry))[...,None]
lum=(H*[.3,.55,.15]).sum(2,keepdims=True)
isskin=(ss(.05,.13,H[...,0]-H[...,2])*ss(.30,.42,H[...,0]))[...,None]
raw=H.copy()
pale=lum**.9*np.array([1.0,.93,.905]); pale=pale*.72+H*[.86,.92,1.0]*.28; H=H*(1-isskin)+np.clip(pale*1.04,0,1)*isskin
for k in(-1,1):
    H*=1-blob(.5+k*.066,.284,.036,.021,.9)*np.array([.30,.50,.46]); H*=1-blob(.5+k*.055,.302,.03,.014,1)*np.array([.10,.22,.16]); H*=1-blob(.5+k*.125,.385,.032,.06,1)*np.array([.09,.12,.09])
lip=blob(.5,.403,.046,.0145,.35); H=H*(1-lip*.6)+lum*np.array([.95,.46,.46])*lip*.6
FU=np.zeros((n,n))
def line(p,w,k):
    global FU
    p=np.array(p,float); t=np.linspace(0,1,60); tt=np.linspace(0,1,len(p)); d=np.full((n,n),9.)
    for a_,b_ in zip(*[np.convolve(np.pad(np.interp(t,tt,p[:,c_]),9,'edge'),np.ones(19)/19,'valid') for c_ in(0,1)]): d=np.minimum(d,np.hypot(XX-a_,YY-b_))
    FU=np.maximum(FU,k*np.exp(-(d/(w*1.5))**1.6))
for k in(-1,1):
    line([(.5+k*.011,.268),(.5+k*.0135,.248),(.5+k*.019,.222),(.5+k*.017,.205)],.0030,1); line([(.5+k*.029,.232),(.5+k*.026,.215)],.0025,.6)
    line([(.5+k*.040,.352),(.5+k*.058,.372),(.5+k*.068,.395)],.0035,.8)
    line([(.5+k*.045,.318),(.5+k*.06,.324),(.5+k*.08,.325),(.5+k*.098,.317)],.0030,.28); line([(.5+k*.122,.285),(.5+k*.145,.276)],.002,.5); line([(.5+k*.122,.293),(.5+k*.146,.297)],.002,.5)
line([(.40,.206),(.45,.199),(.5,.206),(.55,.199),(.6,.206)],.0028,.7); line([(.41,.182),(.46,.176),(.5,.181),(.54,.176),(.59,.182)],.0028,.6); line([(.485,.283),(.5,.287),(.515,.283)],.0025,.7)
H=H*(1-FU[...,None]**1.5*np.array([.16,.22,.21])); fim=store('furrow',np.repeat((1-FU)[...,None],3,2),True); fim.colorspace_settings.name='Non-Color'
# ---------- skin ----------
def nodes(m): m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); return nt,nt.nodes.new,nt.links.new
def tex(nt,im,uv=None,data=False): t=nt.nodes.new('ShaderNodeTexImage'); t.image=im; t.interpolation='Cubic'; return t
def skinmat(m,col,nrm,spec,rough,sss):
    nt,N,L=nodes(m); b=N('ShaderNodeBsdfPrincipled'); o=N('ShaderNodeOutputMaterial'); L(b.outputs[0],o.inputs[0]); t=tex(nt,col); L(t.outputs[0],b.inputs['Base Color'])
    im=bpy.data.images.load(nrm); im.colorspace_settings.name='Non-Color'; q=tex(nt,im); nm=N('ShaderNodeNormalMap'); nm.inputs[0].default_value=1.7 if sss else 1.0; L(q.outputs[0],nm.inputs[1]); last=nm.outputs[0]
    if sss:
        tc=N('ShaderNodeTexCoord'); nz=N('ShaderNodeTexVoronoi'); nz.inputs['Scale'].default_value=1300; L(tc.outputs['Object'],nz.inputs['Vector']); n2=N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=420; n2.inputs['Detail'].default_value=6; L(tc.outputs['Object'],n2.inputs['Vector']); ad=N('ShaderNodeMath'); ad.operation='ADD'; L(nz.outputs[0],ad.inputs[0]); L(n2.outputs[0],ad.inputs[1]); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.00035/ob.scale.x if ob.scale.x<1 else .00035; L(ad.outputs[0],bp.inputs['Height']); L(last,bp.inputs['Normal']); last=bp.outputs[0]; ft=tex(nt,fim); fb_=N('ShaderNodeBump'); fb_.inputs['Strength'].default_value=1; fb_.inputs['Distance'].default_value=.0042; L(ft.outputs[0],fb_.inputs['Height']); L(last,fb_.inputs['Normal']); last=fb_.outputs[0]
        b.inputs['Subsurface Weight'].default_value=.22; b.inputs['Subsurface Radius'].default_value=(1,.35,.2); b.inputs['Subsurface Scale'].default_value=.006
    L(last,b.inputs['Normal']); b.inputs['Roughness'].default_value=rough
    if spec: im=bpy.data.images.load(spec); im.colorspace_settings.name='Non-Color'; q=tex(nt,im); mr=N('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=.45; mr.inputs[3].default_value=.56; mr.inputs[4].default_value=.30; L(q.outputs[0],mr.inputs[0]); L(mr.outputs[0],b.inputs['Roughness'])
    return b
# ---------- where hair grows: sample points on the head ----------
P0,P1=rest[tri],pos[tri]; UVt=uvl[tl]; hd=np.nonzero(tm==iH)[0]
def sample(tris,n,weight,mul=30):
    a=P1[tris]; ar=np.linalg.norm(np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),axis=1); m=n*mul; pick=rs.choice(len(tris),m,p=ar/ar.sum()); r1,r2=np.sqrt(rs.rand(m)),rs.rand(m); w=np.stack([1-r1,r1*(1-r2),r1*r2],1)[...,None]; t=tris[pick]
    r=(P0[t]*w).sum(1); p=(P1[t]*w).sum(1); uv=(UVt[t]*w).sum(1); nn=np.cross(a[pick][:,1]-a[pick][:,0],a[pick][:,2]-a[pick][:,0]); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-12; k=np.nonzero(rs.rand(m)<weight(r,uv))[0][:n]; return r[k],p[k],uv[k],nn[k]
at=lambda img,uv:img[np.clip(((1-uv[:,1])*n).astype(int),0,n-1),np.clip((uv[:,0]*n).astype(int),0,n-1)]
def beardmask(r,uv):
    x,y,z=np.abs(r[:,0]),r[:,2],-r[:,1]
    top=np.interp(z,[.012,.034,.05,.068,.085,.105,.14],[1.672,1.655,1.637,1.619,1.613,1.621,1.640]); bot=np.interp(z,[.01,.03,.06,.09,.12],[1.606,1.592,1.572,1.553,1.546])
    m=ss(-.005,.006,top-y)*ss(-.004,.006,y-bot)*ss(.004,.014,z)*ss(.85,1.15,(x/.0275)**2+((y-1.6155)/.0085)**2)*(1-ss(.0,.0045,.0045-x)*ss(1.628,1.633,y)*.5); return m*(uv[:,1]>.41)*(z<.17)
hairL=ss(.40,.27,(raw*[.3,.55,.15]).sum(2))
def hairmask(r,uv): v=1-uv[:,1]; z=-r[:,1]; e=np.hypot((np.abs(uv[:,0]-.5)-.066)/.05,(v-.27)/.05)<1; return at(hairL,uv)*(v<.44)*(r[:,2]>1.605)*(r[:,2]<1.706)*(r[:,1]>.035)*(~e)*(~((np.abs(r[:,0])<.05)&(r[:,2]<1.725)&(z>.05)))
def browmask(r,uv): u=np.abs(uv[:,0]-.5); v=1-uv[:,1]; return (u>.028)*(u<.118)*(v>.228)*(v<.272)*ss(.52,.34,at((raw*[.3,.55,.15]).sum(2),uv))
bvh=BVHTree.FromPolygons([Vector(p) for p in pos],[tuple(t) for t in tri[tm==iH]])
def near(p):
    q=np.empty_like(p); nn=np.empty_like(p)
    for i,x in enumerate(p): c,m,_,_=bvh.find_nearest(Vector(x)); q[i]=c; nn[i]=m
    return q,nn
norm=lambda v:v/(np.linalg.norm(v,axis=1,keepdims=True)+1e-12)
def wav(p,k,seed): r=np.random.RandomState(seed); o=np.zeros_like(p); 
    
def wav(p,k,seed):
    r=np.random.RandomState(seed); o=np.zeros_like(p)
    for i in range(5): d=r.normal(size=3)*k*(1+i*.4); o+=np.sin(p@d+r.rand()*6.3)[:,None]*r.normal(size=3)/(1+i*.5)
    return o*.45
def paths(p,nr,dirf,steps,ds,lift): # guide hairs creep over the skin
    out=[p]; q=p.copy()
    for i in range(steps):
        c,m=near(q); m=norm(np.where(((m*(q-c)).sum(1,keepdims=True)<0),-m,m) if False else m); d=dirf(q,m,i/steps); d=norm(d-m*(d*m).sum(1,keepdims=True)); q=q+d*ds; c,m=near(q); h=lift((i+1)/steps,q); q=c+m*np.maximum(h,.0006)[:,None] if np.ndim(h) else c+m*max(h,.0006); out.append(q.copy())
    return np.stack(out,1)
def curves(name,pts,rad,col,mat): # pts: n,k,3
    n_,k=pts.shape[:2]; h=bpy.data.hair_curves.new(name); h.add_curves([k]*n_); h.attributes['position'].data.foreach_set('vector',pts.astype(np.float32).ravel()); a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT'); t=np.linspace(0,1,k); a.data.foreach_set('value',(rad[:,None]*(1-t**2.2*.85)[None]).astype(np.float32).ravel())
    c=h.attributes.new('hcol','FLOAT_COLOR','CURVE'); c.data.foreach_set('color',np.concatenate([col,np.ones((n_,1))],1).astype(np.float32).ravel()); h.materials.append(mat); o=bpy.data.objects.new(name,h); S.collection.objects.link(o); return o
hm=bpy.data.materials.new('hair'); nt,N,L=nodes(hm); hb=N('ShaderNodeBsdfHairPrincipled'); hb.parametrization='COLOR'; hb.inputs['Roughness'].default_value=.24; hb.inputs['Radial Roughness'].default_value=.5; hb.inputs['IOR'].default_value=1.42; at_=N('ShaderNodeAttribute'); at_.attribute_name='hcol'; at_.attribute_type='GEOMETRY'; L(at_.outputs['Color'],hb.inputs['Color']); o=N('ShaderNodeOutputMaterial'); L(hb.outputs[0],o.inputs[0])
def children(G,Groot,rp,nn,clump,spread,lenv,seed):
    from mathutils.kdtree import KDTree
    kd=KDTree(len(Groot)); [kd.insert(Vector(x),i) for i,x in enumerate(Groot)]; kd.balance(); g=np.array([kd.find(Vector(x))[1] for x in rp]); k=G.shape[1]; t=np.linspace(0,1,k); off=rp-Groot[g]
    path=G[g]; q=path+off[:,None]*(1-clump*t**(1.3 if clump<.85 else .55))[None,:,None]
    if lenv is not None: # shorter hairs: resample along the path
        s=t[None]*lenv[:,None]*(k-1); i0=np.clip(np.floor(s).astype(int),0,k-2); f=(s-i0)[...,None]; idx=np.arange(len(q))[:,None]; q=q[idx,i0]*(1-f)+q[idx,i0+1]*f
    r=np.random.RandomState(seed); fz=r.normal(size=(len(q),1,3))*spread*t[None,:,None]**1.5+np.sin(t[None,:,None]*r.uniform(6,16,(len(q),1,1))+r.rand(len(q),1,1)*6.3)*r.normal(size=(len(q),1,3))*spread*.35*t[None,:,None]; return q+fz
# the hair on the head: combed back, a little wavy
r,p,uv,nn=sample(hd,400,hairmask); print('hair guides',len(p))
def hd_dir(q,m,t): x=q[:,0:1]; z=q[:,2:3]; side=ss(1.75,1.70,z); return np.concatenate([x*2.2*(1-side)+.10,np.full_like(x,1.0),-.15-side*.75],1)+wav(q,34,3)*.42
G=paths(p,nn,hd_dir,13,.0011,lambda t,q:.0008+.0020*math.sin(min(t*1.15,1)*math.pi*.62)*(1+.5*np.sin(q@np.array([61,13,47.]))))
r,p2,uv,nn=sample(hd,int(46000*HAIRK),hairmask); hairUV=uv.copy(); H1=children(G,p,p2,nn,.72,.0016,rs.uniform(.6,1,len(p2)),1); gy=rs.rand(len(p2)); tm_=np.exp(-((np.abs(r[:,0])-.075)/.02)**2)*ss(1.73,1.68,r[:,2]); wh=(gy<.004+.16*tm_)
col=np.where(wh[:,None],np.array([[.20,.20,.21]]),np.array([[.0022,.0018,.0020]])*rs.uniform(.6,2.6,(len(p2),1))); curves('hair',H1,rs.uniform(.00004,.00007,len(p2)),col,hm)
# the beard
r,p,uv,nn=sample(hd,1300,beardmask); print('beard guides',len(p))
def bd_dir(q,m,t): x=q[:,0:1]; f=ss(.03,-.02,q[:,1:2]+.06); return np.concatenate([-x*3.0*(t+.1),-.10-.22*f,np.full_like(x,-1.0)],1)+m*(.75*(1-t)+.10)+wav(q,70,5)*.34
def bpaths(p,nn,rest_):
    q=p-nn*.0003; out=[q.copy()]; cen=1-ss(.02,.055,np.abs(rest_[:,0])); low=1-ss(1.585,1.628,rest_[:,2]); L_=.0085+.0205*cen*low+.005*low; ds=(L_/9)[:,None]; m=nn
    for i in range(9): d=norm(bd_dir(q,m,i/9)); q=q+d*ds; c,mm=near(q); ins=((q-c)*mm).sum(1); push=np.maximum(.0012+.0015*i/9-ins,0); q=q+mm*(push*(np.linalg.norm(q-c,axis=1)<.012))[:,None]; out.append(q.copy())
    return np.stack(out,1)

keep=[]
for i_ in range(len(p)):
    if all(np.linalg.norm(p[i_]-p[k_])>.0076 for k_ in keep): keep.append(i_)
p,nn,r=p[keep],nn[keep],r[keep]; print('locks',len(p)); nn=norm(np.where((nn[:,1:2]>0),-nn,nn))
def locks(p,nn,r):
    m_=len(p); cen=1-ss(.015,.07,np.abs(r[:,0])); low=1-ss(1.59,1.64,r[:,2]); L_=.026+.017*cen*(.35+.65*low); fro=.38+.62*ss(.045,.085,-r[:,1]); L_=L_*fro; ph=rs.uniform(0,6.3,m_); am=rs.uniform(.0048,.0078,m_); tw=rs.uniform(5.0,7.5,m_)*rs.choice([-1,1],m_); am=am*fro; K=18; out=[]
    mus=(r[:,2]>1.628)&(np.abs(r[:,0])<.05)&(r[:,1]<-.09); sg=np.where(r[:,0]>=0,1.,-1.); side=norm(np.stack([-nn[:,1],nn[:,0],0*nn[:,0]],1))
    for k in range(K):
        t=k/(K-1); o=.0005+.0105*math.sin(min(t*1.3,1)*math.pi*.6)*(.75+.45*cen); cu=np.sin(ph+t*tw)*am*(.25+.9*t); cv=(np.cos(ph+t*tw)-np.cos(ph))*am*.7*(.25+.9*t)
        q=p+nn*(o*fro+cv)[:,None]+side*cu[:,None]; q[:,2]-=L_*t; q[:,0]-=p[:,0]*.20*t*t
        q2=p+nn*(.0010+.0105*math.sin(min(t*1.2,1)*2.4)+cv*.3)[:,None]; q2[:,0]+=sg*.034*t; q2[:,2]-=.004*t+.026*t**2.1-cu*.35; q2[:,1]+=.012*t*t
        q=np.where(mus[:,None],q2,q); c,mm=near(q); ins=((q-c)*mm).sum(1); push=np.maximum(.0012+.0022*min(1,t*3)-ins,0)*(np.linalg.norm(q-c,axis=1)<.013); out.append(q+mm*push[:,None])
    return np.stack(out,1)
G=locks(p,nn,r); r,p2,uv,nn=sample(hd,int(60000*HAIRK),beardmask); H2=children(G,p,p2,nn,.90,.0004,rs.uniform(.6,1.05,len(p2)).clip(0,1),2)
ax=np.abs(r[:,0]); grey=1-ss(.026,.048,ax+rs.normal(0,.0075,len(ax))); w=rs.rand(len(ax))<grey*.84+.006; beardUV=uv.copy(); greyB=grey>.5; v=rs.uniform(.22,.74,(len(ax),1)); col=np.where(w[:,None],v*np.array([[.98,.98,1.0]]),np.array([[.0022,.0018,.0019]])*rs.uniform(.6,2.4,(len(ax),1))); from mathutils.kdtree import KDTree as KT; kd_=KT(len(p)); [kd_.insert(Vector(x),i) for i,x in enumerate(p)]; kd_.balance(); lv=rs.uniform(.45,1.5,len(p)); col=col*lv[[kd_.find(Vector(x))[1] for x in p2]][:,None]; curves('beard',H2,rs.uniform(.00004,.00008,len(p2)),col,hm)
# eyebrows
r,p,uv,nn=sample(hd,int(2600*HAIRK),browmask,900); print('brows',len(p)); sg=np.sign(p[:,:1]); pts=[p-nn*.0003]; q=p.copy(); up=np.clip((.045-np.abs(p[:,:1]))/.03,0,1)
for i in range(6): d=norm(np.concatenate([sg*1.0,0*sg,up*.9-.28*(i/6)],1)+nn*.42*(1-i/5)+rs.normal(size=p.shape)*.10); d=norm(d-nn*np.minimum((d*nn).sum(1,keepdims=True),0)); q=q+d*(.0019); pts.append(q.copy())
curves('brow',np.stack(pts,1),rs.uniform(.00004,.00007,len(p)),np.array([[.004,.003,.003]])*rs.uniform(.6,2,(len(p),1)),hm)
# skin under the hair gets darker, so that it looks dense
from_uv=np.zeros((n,n),np.float32); hs=at(np.zeros((n,n)),uv)
def under(uv_,w_,c_,k_): # paint the skin under the hair
    A=np.zeros((512,512)); np.add.at(A,(np.clip(((1-uv_[:,1])*512).astype(int),0,511),np.clip((uv_[:,0]*512).astype(int),0,511)),w_)
    for _ in range(14): A=(A+np.roll(A,1,0)+np.roll(A,-1,0)+np.roll(A,1,1)+np.roll(A,-1,1))/5
    A=np.clip(A/(np.percentile(A[A>1e-3],60)),0,1); ii=np.linspace(0,511,n); i0=np.floor(ii).astype(int); f=ii-i0; i1=np.minimum(i0+1,511); B_=A[i0]*(1-f)[:,None]+A[i1]*f[:,None]; B_=(B_[:,i0]*(1-f)+B_[:,i1]*f)[...,None]*k_; return H*(1-B_)+np.array(c_)*B_
H=under(hairUV,np.ones(len(hairUV)),(.05,.04,.045),.93); H=under(beardUV[~greyB],np.ones((~greyB).sum()),(.05,.04,.045),.85); H=under(beardUV[greyB],np.ones(greyB.sum()),(.07,.06,.065),.85)
# ---------- eyes ----------
gx=ob.vertex_groups; eyes=[]
ev_=[]
for k,nm in((-1,'Bip01 REye'),(1,'Bip01 LEye')):
    ix=ob.vertex_groups[nm].index; vs=np.array([v.index for v in me.vertices if any(g.group==ix and g.weight>.9 for g in v.groups)]); ev_+=vs.tolist()
    Q=pos[vs]; A=np.c_[2*Q,np.ones(len(Q))]; s_=np.linalg.lstsq(A,(Q**2).sum(1),rcond=None)[0]; c=s_[:3]; R=math.sqrt(s_[3]+c@c); eyes.append((c,R)); print('eye',k,len(vs),c.round(4),round(R,4))
kill=set(ev_)
m=1024; y,x=np.mgrid[0:m,0:m]/m*2-1; rr=np.hypot(x,y); an=np.arctan2(y,x); E=np.ones((m,m,3))*[.62,.53,.50]; red=ss(.45,1.0,rr)[...,None]; E=E*(1-red*[.12,.45,.45]) # planar picture of the eyeball, radius 1 = the ball
fr=np.random.RandomState(2)
def ringn(freqs): return sum(np.sin(an*f+fr.rand()*6.3+rr*fr.uniform(-18,18))*fr.uniform(.5,1) for f in freqs)/len(freqs)
for i in range(26): # small veins
    a=fr.rand()*6.3; wob=a+.10*np.sin(rr*fr.uniform(8,22)+fr.rand()*6)+.05*np.sin(rr*47+i); d=np.abs(np.angle(np.exp(1j*(an-wob))))*rr; E*=1-(ss(.010,.0,d)*ss(.50,.9,rr))[...,None]*np.array([.12,.55,.55])*fr.uniform(.4,1)
ir=.375; fib=ringn([23,37,51,64,83,97,121,150]); t=np.clip(rr/ir,0,1); I=np.stack([.55+.55*t*0+.45*(1-t)+fib*.42,.06+.30*(1-t)**1.6+fib*.10,.03+.05*(1-t)+fib*.03],2)*(1-.72*ss(.80,1.0,t))[...,None]; I*=(.55+.45*ss(.36,.55,t))[...,None]
E=E*(1-ss(ir+.018,ir-.018,rr)[...,None])+np.clip(I,0,1)*ss(ir+.018,ir-.018,rr)[...,None]; E*=(1-ss(.150,.128,rr))[...,None]; eim=store('eye',np.clip(E,0,1)**(1/1.0))
cam_at=None
# ---------- clothes, collar ----------
hb_=skinmat(me.materials[iH],store('head',H),T+'head_normal.tga',T+'head_specular.tga',.45,True)
_,BD=load(T+'body_color.tga'); lb=(BD*[.3,.55,.15]).sum(2,keepdims=True); suit=(lb<.32); BD=np.where(suit,BD*[.62,.60,.66],BD)
bb=skinmat(me.materials[0],store('body',BD),T+'body_normal.tga',None,.62,False); bb.inputs['Sheen Weight'].default_value=.12
# hair cards away; eyes away; the rest gets smooth
import bmesh
bpy.ops.object.select_all(action='DESELECT'); arm_mod=[md for md in ob.modifiers if md.type=='ARMATURE']
new=bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); o2=bpy.data.objects.new('man',new); o2.matrix_world=ob.matrix_world.copy(); S.collection.objects.link(o2); ob.hide_render=True; mi_=[q.material_index for q in me.polygons]; new.materials.clear(); [new.materials.append(mm) for mm in me.materials]; new.polygons.foreach_set('material_index',mi_)
_c=np.array([(ob.matrix_world.inverted()@Vector(p))[:] for p in pos],np.float32); new.vertices.foreach_set('co',_c.ravel()); new.update()
bm=bmesh.new(); bm.from_mesh(new); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index==iO or all(v.index in kill for v in f.verts)],context='FACES'); bm.to_mesh(new)
for pl in new.polygons: pl.use_smooth=True
sd=o2.modifiers.new('s','SUBSURF'); sd.levels=sd.render_levels=2
# ---------- camera ----------
yaw=math.radians(-9); C=Vector((.0,-.02,1.625)); D=1.55; co=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); S.collection.objects.link(co); S.camera=co; co.location=C+Vector((math.sin(yaw)*D,-math.cos(yaw)*D,-.10)); co.rotation_euler=(C-co.location).to_track_quat('-Z','Y').to_euler(); co.data.lens=85; co.data.sensor_width=36; co.data.clip_start=.01
co.data.dof.use_dof=True; co.data.dof.focus_distance=D-.115; co.data.dof.aperture_fstop=5.6
for i,(c,R) in enumerate(eyes):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=48,radius=R*.995,location=c); e=bpy.context.object; bpy.ops.object.shade_smooth(); look=(co.location-Vector(c)).normalized(); look=(look*.8+Vector((0,-1,0))*.2).normalized(); e.rotation_euler=look.to_track_quat('Z','Y').to_euler()
    mt=bpy.data.materials.new('eye'); nt,N,L=nodes(mt); tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.5/R,.5/R,1); mp.inputs['Location'].default_value=(.5,.5,0); L(tc.outputs['Object'],mp.inputs[0]); tx=tex(nt,eim); L(mp.outputs[0],tx.inputs[0]); b=N('ShaderNodeBsdfPrincipled'); L(tx.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.35; b.inputs['Coat Weight'].default_value=1; b.inputs['Coat Roughness'].default_value=.02; b.inputs['Coat IOR'].default_value=1.45
    # the red of the iris glows a little
    sx=N('ShaderNodeSeparateColor'); L(tx.outputs[0],sx.inputs[0]); su=N('ShaderNodeMath'); su.operation='SUBTRACT'; L(sx.outputs[0],su.inputs[0]); L(sx.outputs[2],su.inputs[1]); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.38; L(su.outputs[0],mu.inputs[0]); L(tx.outputs[0],b.inputs['Emission Color']); L(mu.outputs[0],b.inputs['Emission Strength']); o=N('ShaderNodeOutputMaterial'); L(b.outputs[0],o.inputs[0]); e.data.materials.append(mt)
def cloth(name,c,rough,sheen,spec=.5):
    mm=bpy.data.materials.new(name); nt,N,L=nodes(mm); b=N('ShaderNodeBsdfPrincipled'); b.inputs['Base Color'].default_value=c+(1,); b.inputs['Roughness'].default_value=rough; b.inputs['Sheen Weight'].default_value=sheen; b.inputs['Sheen Tint'].default_value=c+(1,); b.inputs['Specular IOR Level'].default_value=spec; o=N('ShaderNodeOutputMaterial'); L(b.outputs[0],o.inputs[0]); return mm
red=cloth('red',(.26,.005,.010),.5,.15); blk=cloth('blk',(.012,.009,.016),.6,.35)
def sheet(F,nu,nv,mats,thick):
    V=[F(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)]; Fc=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]; mm=bpy.data.meshes.new('c'); mm.from_pydata(V,[],Fc); o=bpy.data.objects.new('c',mm); S.collection.objects.link(o); [mm.materials.append(x) for x in mats]; so=o.modifiers.new('t','SOLIDIFY'); so.thickness=thick; so.material_offset=1; so.material_offset_rim=1; su=o.modifiers.new('s','SUBSURF'); su.levels=su.render_levels=2; [setattr(q,'use_smooth',True) for q in mm.polygons]; return o
body=BVHTree.FromPolygons([Vector(p) for p in pos],[tuple(int(i) for i in t) for t in tri[tm==0]])
def topz(x,y):
    h=body.ray_cast(Vector((x,y,2.2)),Vector((0,0,-1)))[0]; return h.z if h else -9
def collar(u,t):
    k=(u-.5)*2; a=k*1.68; side=ss(.35,1.0,abs(k)); h=.150+.075*float(side)-.02*(1-abs(k)); fl=.045+.075*float(side); q=t**1.25
    x=math.sin(a)*(.098+fl*q)*1.12; y=math.cos(a)*(.098+fl*q*.8)+.018-float(ss(.75,1,abs(k)))*.012*t; return (x+math.copysign(.034*t*float(side)**2,k),y,1.462+.030*math.cos(a*.5)**2+q*h+math.sin(k*23)*.0016*t)
c_=sheet(collar,44,8,[red,blk],-.0035)
def cape(u,t):
    k=(u-.5)*2; a=k*2.12; fo=(math.cos(k*22)*.011+math.cos(k*51+1)*.004)*min(t*1.6,1); rx=.105+t**.8*.235+fo; ry=.100+t**.8*.17+fo; x=math.sin(a)*rx; y=math.cos(a)*ry+.022; z=1.490-.30*max(t-.28,0)-1.5*max(t-.52,0)**1.35-.03*t
    m_=max(topz(x+i*.018,y+j*.018) for i in(-1,0,1) for j in(-1,0,1)); return (x,y,max(z,m_+.010 if m_>1.30 else -9))
sheet(cape,120,30,[blk,red],.0035)
# the cap: cloth laid around the head in folds, with a knot on top
def fold(a,t):
    w=.2+t**.85*7.6+math.sin(a+.6)*.55*min(1,t*3)+math.sin(a*2+2+t*4)*.32+.12*math.sin(a*5+t*9); f=w-math.floor(w); k=math.floor(w); return (1-(1-f)**2.0)*min(1,max(0,(1-f)*5))*(.6+.4*math.sin(k*3.7+a*2))
def cap(u,t):
    a=u*2*math.pi+math.pi; sx,cz=math.sin(a),math.cos(a); k=max(0,(t-.35)/.65); R=math.cos(min(1,k*.84)*math.pi/2)**.5; rr_=(.93 if t<.02 else 1)*(R+.045*math.sin(min(1,t/.45)*math.pi))*(1+(fold(a,t)-.5)*.060+.006*math.sin(a*5+t*21)+.004*math.sin(a*11+t*37)); b=1.697+.0195*max(0,cz)-.05*max(0,-cz)+.003*math.sin(a*3); return (sx*rr_*.1065,-((.1305 if cz>0 else .1225)*cz*rr_+.004-.012*t),b+(1.812-b)*t**1.12)
wool=cloth('wool',(.40,.335,.265),.9,.5,.2); nt=wool.node_tree; N,L=nt.nodes.new,nt.links.new; b=[q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'][0]; tc=N('ShaderNodeTexCoord'); wv=N('ShaderNodeTexWave'); wv.bands_direction='Z'; wv.inputs['Scale'].default_value=230; wv.inputs['Distortion'].default_value=2.5; wv.inputs['Detail'].default_value=2; wx=N('ShaderNodeTexNoise'); wx.inputs['Scale'].default_value=950; L(tc.outputs['Object'],wv.inputs['Vector']); L(tc.outputs['Object'],wx.inputs['Vector']); mx=N('ShaderNodeMath'); mx.operation='ADD'; L(wv.outputs[1],mx.inputs[0]); L(wx.outputs[0],mx.inputs[1]); bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=.45; bu.inputs['Distance'].default_value=.0006; L(mx.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal'])
n5=N('ShaderNodeTexNoise'); n5.inputs['Scale'].default_value=22; n5.inputs['Detail'].default_value=5; L(tc.outputs['Object'],n5.inputs['Vector']); cr=N('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[0].color=(.24,.19,.145,1); cr.color_ramp.elements[1].position=.72; cr.color_ramp.elements[1].color=(.50,.43,.35,1); L(n5.outputs[0],cr.inputs[0]); L(cr.outputs[0],b.inputs['Base Color'])
def closed(F,nu,nv):
    V=[F(i/nu,j/nv) for j in range(nv+1) for i in range(nu)]; Fc=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv) for i in range(nu)]; mm=bpy.data.meshes.new('k'); mm.from_pydata(V,[],Fc); o=bpy.data.objects.new('k',mm); S.collection.objects.link(o); mm.materials.append(wool); [setattr(q,'use_smooth',True) for q in mm.polygons]; mm.update(); return o
closed(cap,160,130)
def ball(x,y,z,a,b_,d,tw): return closed(lambda u,t:(lambda q,f:(x+math.sin(q)*math.sin(f)*a*(1+.07*math.sin(q*3+t*tw)+.012*math.sin(q*9+t*17)),-(z+math.cos(q)*math.sin(f)*d*(1+.07*math.sin(q*3+t*tw))),y-math.cos(f)*b_))(u*2*math.pi,.02+t*(math.pi-.04)),90,40)
ball(0,1.812,.0,.064,.016,.072,2); ball(.004,1.830,.004,.056,.019,.064,5); ball(-.006,1.846,.012,.044,.016,.050,8)
# two small fangs over the lower lip
fm=cloth('fang',(.80,.74,.62),.18,0)
for k in(-1,1):
    cx=k*.0125; hit=bvh.ray_cast(Vector((cx,-.4,1.6165)),Vector((0,1,0)))[0]; hy=hit.y if hit else -.128; bpy.ops.mesh.primitive_cone_add(vertices=20,radius1=.0017,radius2=.0002,depth=.0072,location=(cx,hy+.0004,1.6142),rotation=(math.pi+.12,0,0)); f=bpy.context.object; f.data.materials.append(fm); bpy.ops.object.shade_smooth()
# ---------- light ----------
def area(loc,target,size,power,colr): l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=power; l.color=colr; o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o); return o
area((-.95,-1.05,2.15),(0,-.05,1.62),.34,17,(1,.88,.80)); area((1.2,-.8,1.5),(0,-.05,1.6),1.1,3.4,(.60,.62,1)); area((.75,.95,2.05),(0,0,1.62),.5,15,(1,.25,.14)); area((-.85,.9,1.85),(0,0,1.62),.5,6,(1,.28,.17)); area((0,-1.0,1.05),(0,-.05,1.6),.7,.9,(1,.4,.35))
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.045,.06,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
S.render.engine='CYCLES'; S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.max_bounces=8; S.cycles.transparent_max_bounces=16; S.render.film_transparent=True; S.render.resolution_x=RES; S.render.resolution_y=RES; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.35; S.render.image_settings.color_mode='RGBA'; S.render.filepath=OUT; S.cycles.use_adaptive_sampling=True

if RES<900: S.render.use_border=True; S.render.border_min_x=.2; S.render.border_max_x=.8; S.render.border_min_y=.28; S.render.border_max_y=.97
bpy.ops.render.render(write_still=True)

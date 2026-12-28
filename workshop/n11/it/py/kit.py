# the workshop for the things one finds. x right, y up, z to the viewer; a thing is about two units large
import sys,os,math,numpy as np; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; sys.path[:0]=[S+'n11/it/py',S+'veh/py',S+'hv/w/py']
from lib import *; import bmesh; from mathutils import Matrix,Vector
IMG=S+'n11/it/img/'; FT=lambda n:next(p for p in(S+'n11/fonts/'+n+'.ttf',S+'ct/fonts/'+n+'.ttf') if os.path.exists(p)); PI=math.pi; TAU=2*PI
C2=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1))) # my space -> Blender
ST=[Matrix()]
class at: # with at(x,y,z, rx,ry,rz (degrees), scale):
    def __init__(s,x=0,y=0,z=0,rx=0,ry=0,rz=0,k=1.): r=math.radians; s.m=Matrix.Translation((x,y,z))@Matrix.Rotation(r(ry),4,'Y')@Matrix.Rotation(r(rx),4,'X')@Matrix.Rotation(r(rz),4,'Z')@(Matrix.Scale(k,4) if not hasattr(k,'__len__') else Matrix.Diagonal((*k,1)))
    def __enter__(s): ST.append(ST[-1]@s.m); return s
    def __exit__(s,*a): ST.pop()
def put(o,mat=None,smooth=35,bev=0,seg=3,local=None):
    if o.name not in bpy.context.collection.objects: bpy.context.collection.objects.link(o)
    o.matrix_world=C2@ST[-1]@(local or Matrix())
    if mat is not None and hasattr(o.data,'materials'): o.data.materials.clear(); o.data.materials.append(mat)
    if mat is not None and mat.name.startswith('clear'): o['noink']=1 # glass: what lies behind would make noise
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=math.radians(40); b.harden_normals=False
    if smooth and o.type=='MESH':
        me=o.data; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        with bpy.context.temp_override(object=o,active_object=o,selected_objects=[o],selected_editable_objects=[o]):
            try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(smooth))
            except Exception as e: pass
        if bev: w=o.modifiers.new('w','WEIGHTED_NORMAL'); w.keep_sharp=True
    return o
def raw(V,F,uv=None,name='m'):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,v)) for v in V],[],[tuple(map(int,f)) for f in F]); me.update()
    if uv is not None:
        l=me.uv_layers.new(name='uv')
        for p in me.polygons:
            for i in p.loop_indices: l.data[i].uv=uv[me.loops[i].vertex_index]
    return bpy.data.objects.new(name,me)
def box(w,h,d,mat,r=.03,seg=3,x=0,y=0,z=0,taper=1.,**k):
    a,b,c=w/2,h/2,d/2; t=taper; V=[(-a,-b,c),(a,-b,c),(a*t,b,c*t),(-a*t,b,c*t),(-a,-b,-c),(a,-b,-c),(a*t,b,-c*t),(-a*t,b,-c*t)]; F=[(0,1,2,3),(5,4,7,6),(1,5,6,2),(4,0,3,7),(3,2,6,7),(4,5,1,0)]
    with at(x,y,z): return put(raw(V,F),mat,bev=min(r,min(w,h,d)*.49),seg=seg,**k)
def lathe(P,mat,seg=72,x=0,y=0,z=0,smooth=38,fx=None,axis='y',bev=0,cap=True): # list of (radius, height) from bottom to top; fx(angle,i)->radius factor
    n=len(P); V=[]; F=[]
    for i,(r,h) in enumerate(P):
        for j in range(seg):
            a=j/seg*TAU; q=r*(fx(a,i) if fx else 1); V.append((q*math.sin(a),h,q*math.cos(a)))
    for i in range(n-1):
        for j in range(seg): k=(j+1)%seg; F.append((i*seg+j,i*seg+k,(i+1)*seg+k,(i+1)*seg+j))
    if cap and P[0][0]>1e-4: F.append(tuple(range(seg))[::-1])
    if cap and P[-1][0]>1e-4: F.append(tuple((n-1)*seg+j for j in range(seg)))
    o=raw(V,F); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bm.to_mesh(o.data); bm.free()
    R={'y':(0,0,0),'z':(90,0,0),'x':(0,0,-90)}[axis]
    with at(x,y,z,*R): return put(o,mat,smooth=smooth,bev=bev)
def cyl(r,h,mat,r2=None,b=.02,axis='y',seg=72,**k): r2=r if r2 is None else r2; b=min(b,h*.45,r*.9,max(r2,.001)*.9); H=h/2; return lathe([(0,-H),(r-b,-H),(r-b*.3,-H+b*.3),(r,-H+b),(r2,H-b),(r2-b*.3,H-b*.3),(r2-b,H),(0,H)],mat,seg=seg,axis=axis,smooth=30,**k)
def ball(r,mat,x=0,y=0,z=0,k=(1,1,1)): n=24; return lathe([(r*math.sin(i/n*PI)*k[0],-r*math.cos(i/n*PI)*k[1]) for i in range(n+1)],mat,x=x,y=y,z=z,smooth=80)
def torus(R,r,mat,x=0,y=0,z=0,axis='z',a0=0,a1=360,k=(1,1),n=96): return tube([(R*k[0]*math.cos(math.radians(a0+(a1-a0)*i/n)),R*k[1]*math.sin(math.radians(a0+(a1-a0)*i/n)),0) for i in range(n+(a1-a0<359.9))],r,mat,closed=a1-a0>359.9,smooth=False,x=x,y=y,z=z,axis=axis)
def spline(P,n=12,closed=False):
    P=[np.array(p,float) for p in P]; m=len(P); o=[]; R=range(m if closed else m-1)
    for i in R:
        g=lambda j:P[j%m] if closed else P[min(max(j,0),m-1)]; a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for q in range(n): t=q/n; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed: o.append(P[-1])
    return o
def tube(P,r,mat,closed=False,smooth=True,x=0,y=0,z=0,axis='z',rad=None,flat=1.,res=8): # a round wire along points; rad: factor along the way
    P=spline(P,closed=closed) if smooth else [np.array(p,float) for p in P]; c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.use_fill_caps=True; s=c.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=closed; s.use_smooth=True
    for i,p in enumerate(P): s.points[i].co=(*p,1); s.points[i].radius=1 if rad is None else float(np.interp(i/max(1,len(P)-1),np.linspace(0,1,len(rad)),rad))
    R={'z':(0,0,0),'y':(90,0,0),'x':(0,90,0)}[axis]
    with at(x,y,z,*R): o=put(bpy.data.objects.new('t',c),mat,smooth=0); return o
def plate(paths,d,mat,b=.02,x=0,y=0,z=0,holes=(),res=3,smooth=False): # a flat shape from outlines (in x, y), thickness d; holes cut out
    c=bpy.data.curves.new('p','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; b=min(b,d*.49); c.extrude=d/2-b; c.bevel_depth=b; c.bevel_resolution=res
    for q in ([paths] if np.ndim(paths[0][0])==0 else paths)+list(holes):
        q=spline(q,closed=True) if smooth else q; s=c.splines.new('POLY'); s.points.add(len(q)-1); s.use_cyclic_u=True
        for i,p in enumerate(q): s.points[i].co=(p[0],p[1],0,1)
    with at(x,y,z): return put(bpy.data.objects.new('p',c),mat,smooth=0)
def circle(r,x=0,y=0,n=48,kx=1.,a0=0,a1=360): return [(x+r*kx*math.cos(math.radians(a0+(a1-a0)*i/n)),y+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n if a1-a0>359.9 else n+1)]
def rrect(w,h,r,x=0,y=0,n=8): o=[]; [o.extend((x+sx*(w/2-r)+r*math.cos(math.radians(a+90*i/n)),y+sy*(h/2-r)+r*math.sin(math.radians(a+90*i/n))) for i in range(n+1)) for sx,sy,a in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270))]; return o
def heart(k=1.,x=0,y=0,n=60): return [(x+k*16*math.sin(t)**3/16,y+k*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/16) for t in np.linspace(0,TAU,n,endpoint=False)]
def text(s,size,mat,font='cinzel',d=.008,b=0.,x=0,y=0,z=0,align='CENTER'):
    c=bpy.data.curves.new('x','FONT'); c.body=s; c.size=size; c.font=bpy.data.fonts.load(FT(font),check_existing=True); c.align_x=align; c.align_y='CENTER'; c.extrude=d/2; c.bevel_depth=b
    with at(x,y,z): o=put(bpy.data.objects.new('x',c),mat,smooth=0); o['noink']=1; return o
def grid(f,nu,nv,mat,thick=0,uv=True,smooth=80): # f(u,v)->(x,y,z) for arrays; picture upright
    u,v=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1)); P=np.stack(np.broadcast_arrays(*f(u,v)),-1).reshape(-1,3); I=np.arange((nu+1)*(nv+1)).reshape(nv+1,nu+1); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); o=raw(P,F,np.stack([u,v],-1).reshape(-1,2)); put(o,mat,smooth=smooth)
    if thick: m=o.modifiers.new('s','SOLIDIFY'); m.thickness=thick; m.offset=-1
    return o
def pic_(im): p=im if os.path.isabs(im) else IMG+im; return bpy.data.images.load(p,check_existing=True)
def flatpic(im,w,h,x=0,y=0,z=0,glow=0.,rough=.5,coat=0.,**k): # a picture lying on a surface (looks to z)
    with at(x,y,z): return grid(lambda u,v:((u-.5)*w,(v-.5)*h,u*0),1,1,pmat(im,glow=glow,rough=rough,coat=coat,**k),smooth=0)
# ---------------------------------------------- materials
_M={}
def cached(f):
    def g(*a,**k):
        q=(f.__name__,a,tuple(sorted(k.items())))
        if q not in _M: _M[q]=f(*a,**k)
        return _M[q]
    return g
def col(c): return rgb(c) if isinstance(c,str) else c
def edges(g,r): # where the surface has an edge: 1
    b=g.n('ShaderNodeBevel',{'samples':4},Radius=r).outputs[0]; n=g.n('ShaderNodeNewGeometry').outputs['Normal']; d=g.n('ShaderNodeVectorMath',{'operation':'DOT_PRODUCT'},i0=b,i1=n).outputs['Value']; return g.map(d,.995,.88,0,1,True)
@cached
def solid(c,rough=.45,metal=0.,coat=0.,bump=.0,bs=40.,var=.10,wear=0.,wc='#b9b4ac',dirt=.35,sheen=0.,spec=.5,emit=None,es=0.,rv=.12,sss=0.):
    g=G('m'); p=g.pos(); n1=g.noise(p,3.5,5.,.6); n2=g.noise(p,22.,4.,.6); c=col(c); b=g.mix(g.map(n1,.3,.7,0,1),[q*(1-var) for q in c],[q*(1+var) for q in c]); R=g.add(rough,g.map(n2,.3,.7,-rv*.5,rv*.5)); M=metal
    if dirt: a=g.n('ShaderNodeAmbientOcclusion',{'samples':4,'only_local':False},Distance=.22).outputs['AO']; q=g.mul(g.map(a,.75,.25,0,1,True),dirt); b=g.mix(q,b,[v*.18 for v in c]); R=g.add(R,g.mul(q,.25))
    if wear: e=g.mul(edges(g,.035),g.ss(.42,.60,g.add(g.mul(n2,.7),g.mul(g.noise(p,70.,3.),.3)))); e=g.mul(e,wear); b=g.mix(e,b,col(wc)); M=g.m('MAXIMUM',M,g.mul(e,.9)) if metal<.5 else M; R=g.mix(e,(R,)*3 if not hasattr(R,'is_output') else R,(.32,)*3)
    k=dict(base=b,rough=R,metal=M,spec=spec,coat=coat,coatrough=.12)
    if bump: k['normal']=g.bump(g.noise(p,bs,3.,.6),bump,.01)
    if sheen: k.update(sheen=sheen,sheenrough=.4)
    if emit: k.update(emit=col(emit),emits=es)
    if sss: k.update(sss=sss,radius=(.3,.15,.1),sssscale=.15)
    return g.out(g.pbr(**k))
def metal(c='#aeb2b8',rough=.28,**k): k={'bump':.05,'bs':90.,'var':.06,'dirt':.55,**k}; return solid(c,rough,1.,**k)
gold=lambda r=.24,**k:metal('#f0ca6a',r,**k); brass=lambda r=.32,**k:metal('#dcb766',r,**k); silver=lambda r=.2,**k:metal('#cfd2d6',r,**k); iron=lambda r=.45,**k:metal('#4a4a4e',r,**k); copper=lambda r=.3,**k:metal('#b8694a',r,**k)
plastic=lambda c,r=.38,**k:solid(c,r,**{'coat':.25,'bump':.03,'bs':120.,'var':.05,**k})
@cached
def leather(c='#241a1c',scale=26.,rough=.42,wear=.5,wc='#6b4a3a'):
    g=G('leather'); p=g.pos(); w=g.warp(p,.06,6.); e=g.voro(w,scale,'DISTANCE_TO_EDGE'); h=g.map(e,0,.12,0,1,True); n=g.noise(p,5.,5.); c=col(c); b=g.mix(g.map(n,.3,.7,0,1),[q*.75 for q in c],[q*1.3 for q in c]); b=g.mix(g.mul(edges(g,.05),wear),b,col(wc)); b=g.mix(g.mul(g.m('SUBTRACT',1.,h),.5),b,[q*.4 for q in c]); return g.out(g.pbr(base=b,rough=g.add(rough,g.map(n,.3,.7,-.08,.1)),spec=.5,normal=g.bump(h,.35,.012)))
@cached
def wood(c1='#5b3522',c2='#2f1a10',scale=1.,rough=.38,coat=.4,axis='x'):
    g=G('wood'); p=g.pos(); q=g.vscale(p,{'x':(.35,3.2,3.2),'y':(3.2,3.2,.35),'z':(3.2,.35,3.2)}[axis]); w=g.warp(q,.35,1.4); r=g.wave(w,2.2*scale,3.,3.,direction='Y' if axis!='z' else 'X'); f=g.noise(g.vscale(p,{'x':(2,60,60),'y':(60,60,2),'z':(60,2,60)}[axis]),1.,3.); t=g.add(g.mul(r,.7),g.mul(f,.3)); return g.out(g.pbr(base=g.mix(g.map(t,.2,.8,0,1),col(c1),col(c2)),rough=rough,coat=coat,coatrough=.15,normal=g.bump(t,.12,.01)))
@cached
def cloth(c='#d8d4cc',scale=130.,rough=.85,sheen=.35,var=.06,bump=.25,c2=None,stripes=0.):
    g=G('cloth'); p=g.pos(); a=g.wave(p,scale/6.28,0,0,direction='X'); b=g.wave(p,scale/6.28,0,0,direction='Y'); h=g.mul(a,b); c=col(c); n=g.noise(p,4.,4.); B=g.mix(g.map(n,.3,.7,0,1),[q*(1-var) for q in c],[q*(1+var) for q in c])
    if c2: z=g.n('ShaderNodeSeparateXYZ',Vector=p).outputs['Y']; s=g.ss(.46,.54,g.m('FRACT',g.mul(z,stripes))); B=g.mix(s,B,col(c2))
    ao=g.n('ShaderNodeAmbientOcclusion',{'samples':4},Distance=.3).outputs['AO']; B=g.mix(g.map(ao,.8,.2,0,.6,True),B,[q*.35 for q in c]); return g.out(g.pbr(base=B,rough=rough,sheen=sheen,sheenrough=.5,spec=.2,normal=g.bump(h,bump,.006)))
velvet=lambda c='#7a0f1c':cloth(c,220.,.95,.28,.2,.12)
@cached
def glass(c='#ffffff',rough=.02,ior=1.45,tint=1.): g=G('glass'); return g.out(g.pbr(base=col(c),rough=rough,trans=1.,ior=ior,spec=.5))
@cached
def clear(a=.16,rough=.05,c='#ffffff',dust=.10): # thin clear pane: mostly see-through, with reflections and a little dust
    g=G('clear'); fr=g.n('ShaderNodeFresnel',IOR=1.5).outputs[0]; gb=g.n('ShaderNodeBsdfAnisotropic',Color=col(c),Roughness=rough).outputs[0]; tr=g.n('ShaderNodeBsdfTransparent',Color=(1,1,1)).outputs[0]; df=g.n('ShaderNodeBsdfDiffuse',Color=col('#a9c4cc')).outputs[0]; m=g.n('ShaderNodeMixShader',i0=dust,i1=tr,i2=df).outputs[0]; return g.out(g.n('ShaderNodeMixShader',i0=g.m('MINIMUM',g.add(g.mul(fr,.9),a*.3),.6),i1=m,i2=gb).outputs[0])
@cached
def glow(c,s=4.): g=G('glow'); s=s if s<=3 else 3+(s-3)*.15; return g.out(g.pbr(base=(0,0,0),rough=.4,emit=col(c),emits=s))
@cached
def beam(c,s=1.): # a cone of light: bright at the start, gone at the end (along z of the object, 0..1)
    g=G('beam'); z=g.n('ShaderNodeSeparateXYZ',Vector=g.n('ShaderNodeTexCoord').outputs['Generated']).outputs['Z']; lw=g.n('ShaderNodeLayerWeight',Blend=.35).outputs['Facing']; k=g.mul(g.m('POWER',z,1.6),g.map(lw,.0,.85,1,0,True)); e=g.n('ShaderNodeEmission',Color=col(c),Strength=s).outputs[0]; t=g.n('ShaderNodeBsdfTransparent').outputs[0]; return g.out(g.n('ShaderNodeMixShader',i0=g.mul(k,.55),i1=t,i2=e).outputs[0])
@cached
def pmat(im,rough=.75,glow=0.,trans=.0,back='#cfc4ae',alpha=False,coat=0.,metal=0.,bump=.10,bs=60.): # a picture on a surface; on the back plain paper
    g=G('paper'); t=g.n('ShaderNodeTexImage',{'image':pic_(im),'interpolation':'Cubic','extension':'EXTEND'},Vector=g.n('ShaderNodeTexCoord').outputs['UV']); c=t.outputs[0]; bf=g.n('ShaderNodeNewGeometry').outputs['Backfacing']; b=g.mix(bf,c,col(back)) if back else c; k=dict(base=b,rough=rough,spec=.35,coat=coat,coatrough=.06,metal=metal)
    if bump: k['normal']=g.bump(g.noise(g.pos(),bs,4.,.7),bump,.01)
    if glow: k.update(base=(0.004,)*3,emit=c,emits=glow,coat=coat*.12,spec=.1,rough=max(rough,.35)) # a lit screen mirrors little
    sh=g.pbr(**k)
    if trans: tl=g.n('ShaderNodeBsdfTranslucent',Color=b).outputs[0]; sh=g.n('ShaderNodeMixShader',i0=trans,i1=sh,i2=tl).outputs[0]
    if alpha: tr=g.n('ShaderNodeBsdfTransparent').outputs[0]; sh=g.n('ShaderNodeMixShader',i0=g.ss(.4,.6,t.outputs[1]),i1=tr,i2=sh).outputs[0]
    return g.out(sh)
# ---------------------------------------------- paper
def page(im,w=1.5,h=2.1,curl=.10,roll=0.,wr=.012,seed=1,folds=(),vfolds=(),alpha=False,trans=.12,rough=.8,corner=.12,thick=.006,back='#cfc4ae',**k): # a sheet that does not lie quite flat; folds: heights 0..1 where it was folded
    r=np.random.default_rng(seed); ph=r.uniform(0,TAU,8); fr=r.uniform(.6,2.2,8)
    def f(u,v):
        x=(u-.5)*w; y=(v-.5)*h; z=curl*(2*(u-.5))**2*(.6+.8*v)*.8-roll*(1-v)**2+corner*np.clip(u+v-1.55,0,1)**1.5*3+corner*.7*np.clip(.5-u-v,0,1)**1.5*3
        for i,q in enumerate(folds): z=z+(.035*(1 if i%2 else -1))*np.maximum(0,1-np.abs(v-q)/.22)
        for i,q in enumerate(vfolds): z=z+(.035*(1 if i%2 else -1))*np.maximum(0,1-np.abs(u-q)/.22)
        for i in range(8): z=z+wr*np.sin(fr[i]*TAU*(u*math.cos(ph[i])+v*math.sin(ph[i]))+ph[i])
        return x,y,z
    return grid(f,64,84,pmat(im,rough=rough,trans=trans,alpha=alpha,back=back,**k),thick=0 if alpha else thick,smooth=80)
# ---------------------------------------------- stage
def bounds():
    dg=bpy.context.evaluated_depsgraph_get(); P=[]
    for o in bpy.context.scene.objects:
        if o.type in('MESH','CURVE','FONT') and not o.get('free'):
            e=o.evaluated_get(dg); m=e.to_mesh(); n=len(m.vertices)
            if n: a=np.empty(n*3,np.float32); m.vertices.foreach_get('co',a); a=a.reshape(-1,3); M=np.array(o.matrix_world); P.append(a@M[:3,:3].T+M[:3,3])
            e.to_mesh_clear()
    return np.concatenate(P)
def stage(el=20,az=-24,fill=.90,key=1.,rim=1.,warm='#ffe8cc',cool='#8f7bff',amb=1.,side='#c3cdf0'): # camera by angle, framed by itself; light always comes from the same side of the picture
    P=bounds(); c=(P.min(0)+P.max(0))/2; R=np.linalg.norm(P-c,axis=1).max(); e,a=math.radians(el),math.radians(az); d=np.array([math.cos(e)*math.sin(a),-math.cos(e)*math.cos(a),math.sin(e)]); D=R*8.5
    cam=bpy.data.cameras.new('cam'); o=bpy.data.objects.new('cam',cam); bpy.context.collection.objects.link(o); o.location=Vector(c+d*D); o.rotation_euler=Vector(-d).to_track_quat('-Z','Y').to_euler(); bpy.context.view_layer.update(); W=np.array(o.matrix_world); Q=(P-W[:3,3])@W[:3,:3]; x,y=Q[:,0]/-Q[:,2],Q[:,1]/-Q[:,2]; w=max(np.ptp(x),np.ptp(y))/fill; cam.sensor_width=36; cam.lens=36/w; cam.shift_x=(x.max()+x.min())/2/w; cam.shift_y=(y.max()+y.min())/2/w; cam.clip_end=D*3; cam.clip_start=.01; bpy.context.scene.camera=o
    X,Y,Z=W[:3,0],W[:3,1],W[:3,2]
    def L(p,size,pw,co,sy=None,**k):
        q=c+(X*p[0]+Y*p[1]+Z*p[2])*R; l=bpy.data.lights.new('l','AREA'); l.energy=pw*R*R; l.color=col(co)[:3]; l.shape='RECTANGLE'; l.size=size*R; l.size_y=(sy or size)*R; h=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(h); h.location=Vector(q); h.rotation_euler=Vector(c-q).to_track_quat('-Z','Y').to_euler(); h.visible_camera=False; return h
    L((-2.6,3.0,3.4),1.9,430*key,warm); L((3.0,.6,3.4),3.2,120*amb,side); L((2.9,1.9,-2.7),1.6,520*rim,cool); L((-3.1,.8,-2.4),1.4,240*rim,'#ff8a92'); L((0,4.2,.2),2.8,150*amb,'#fff4e6'); L((-.6,-.4,4.6),2.4,46*amb,'#ffeedd'); world(top=(.30,.30,.36),bot=(.08,.065,.075),hor=(.24,.22,.28),k=1.0*amb)
def begin(px=512,spp=40,threads=0): _M.clear(); ST[:]=[Matrix()]; reset(px,px,spp,exposure=.30,threads=threads); bpy.context.scene.cycles.adaptive_threshold=.03

# ---------------------------------------------- parts used again and again
def key(m,bow='ring',L=1.5,bits=((-.62,.30),(-.80,.22)),r=.075,k=1.,plate_=None): # hangs down from its bow; the bow is at the top
    if bow=='ring': torus(.36,.085,m,y=.45)
    elif bow=='heart': tube([(x*.46,y*.46+.46,0) for x,y in heart(1.,n=48)],.075,m,closed=True,smooth=False)
    elif bow=='disc': cyl(.44,.11,m,axis='z',y=.45,b=.03); torus(.40,.035,m,y=.45,z=.055)
    elif bow=='trefoil': [torus(.20,.065,m,x=x,y=y) for x,y in((-.24,.36),(.24,.36),(0,.72))]
    lathe([(0,.10),(.13,.10),(.15,.06),(.10,0),(.14,-.06),(.10,-.12),(r,-.16),(r*.95,-L+.1),(r*1.2,-L+.07),(r*1.2,-L),(0,-L-.02)],m)
    for y,w in bits: box(w,.12,.075,m,r=.012,x=w/2+.02,y=-L+.62+y+.40,seg=2) if False else box(w,.13,.075,m,r=.012,x=w/2+.02,y=y*L/1.0*.95,seg=2)
def screw(x,y,z,r=.045,m=None,a=30): m=m or metal('#8d9096',.35); cyl(r,.025,m,axis='z',x=x,y=y,z=z,seg=32); \
    [None for _ in [0]]; o=at(x,y,z+.013,rz=a); o.__enter__(); box(r*1.5,r*.25,.006,solid('#0c0c0e',.8,dirt=0.),r=.001,seg=1); o.__exit__()
def battery(r,h,c1,c2,lab=None): # stands upright
    cyl(r,h*.70,solid(c1,.3,coat=.7),b=.015,y=-h*.15); cyl(r*1.001,h*.30,solid(c2,.25,metal=.9),b=.015,y=h*.35); cyl(r*.88,.03,metal('#d5d8dc',.25),y=h*.5+.01); cyl(r*.34,.10,metal('#d5d8dc',.25),y=h*.5+.05)
    if lab: a=.80; grid(lambda u,v:((r+.004)*np.sin((u-.5)*2*a),-h*.15+(v-.5)*h*.62,(r+.004)*np.cos((u-.5)*2*a)),24,2,pmat(lab,rough=.35,coat=.6,back=None,bump=0))
def book(m,w=1.5,h=2.05,d=.34,sp=None): # closed, lies in the x-y plane, spine on the left
    pg=solid('#d9ccb0',.85,bump=.5,bs=160.,dirt=.4); box(w-.10,h-.10,d-.10,pg,r=.02,x=.03); [box(w,h,.055,m,r=.03,z=s*(d/2-.02),seg=4) for s in(-1,1)]; lathe([(d/2+.012,-h/2),(d/2+.012,h/2)],sp or m,x=-w/2+.02,seg=48); [torus(d/2+.018,.02,sp or m,x=-w/2+.02,y=y,axis='y') for y in(-.62,-.2,.2,.62)]
def corners(m,w,h,z,s=.26,t=.02): [plate([(0,0),(s*a,0),(0,s*b)],t,m,b=.006,x=-a*w/2,y=-b*h/2,z=z) for a in(1,-1) for b in(1,-1)]
def openbook(iL,iR,cover,w=1.18,h=1.62): # open book, seen from above
    pg=solid('#d9ccb0',.85,bump=.4,bs=140.)
    box(2*w+.16,h+.14,.05,cover,r=.025,z=-.02)
    for s,im in((-1,iL),(1,iR)):
        prof=lambda t:.05+.20*np.exp(-((t-.10)/.16)**2)*1.0+.10*(1-t)**.5+.02 # height above the cover, t from the spine outwards
        grid(lambda u,v:((s*w*(u if s>0 else 1-u)),(v-.5)*h,np.where(1,prof(u if s>0 else 1-u),0)),48,6,pmat(im,rough=.85,back=None)); t=np.linspace(0,1,49)
        for e in(-1,1): V=[(s*w*a,e*h/2,prof(a)) for a in t]+[(s*w*a,e*h/2,.0) for a in t]; F=[(i,i+1,50+i,49+i) if (e*s)<0 else (i+1,i,49+i,50+i) for i in range(48)]; put(raw(V,F),pg,smooth=0)
        V=[(s*w,-h/2,prof(1.)),(s*w,h/2,prof(1.)),(s*w,h/2,0),(s*w,-h/2,0)]; put(raw(V,[(0,1,2,3)]),pg,smooth=0)
def clip(x,y,z,m=None,k=1.,rz=0):
    with at(x,y,z,rz=rz,k=k): tube([(-.09,-.22,.03),(-.09,.20,.03),(-.05,.27,.03),(.03,.27,.03),(.07,.20,.03),(.07,-.26,.03),(.03,-.32,.03),(-.02,-.32,.03),(-.055,-.26,.03),(-.055,.12,.03),(-.02,.17,.03),(.02,.12,.03),(.02,-.18,.03)],.016,m or metal('#c5c9cf',.25),smooth=False)
def syringe(x,y,z,rx=0,ry=0,rz=0,k=1.,red=.4):
    with at(x,y,z,rx,ry,rz,k): cyl(.075,.62,solid('#dfe8ec',.2,coat=.8),seg=32); cyl(.077,.62*red,solid('#8f1420',.25,coat=.8),y=-.31+.31*red,seg=32); cyl(.12,.03,solid('#dfe8ec',.3),y=.32,seg=32); cyl(.03,.26,solid('#eef2f4',.3),y=.44,seg=24); cyl(.09,.03,solid('#eef2f4',.3),y=.57,seg=32); cyl(.03,.09,solid('#3a7fb8',.4),y=-.35,seg=24); cyl(.008,.34,metal('#d8dce2',.2),y=-.55,seg=12,b=.001)
def lens3(r=.72,h=.95,m=None): # magnifying glass: ring in the x-y plane, handle downwards
    m=m or silver(.18); torus(r,.07,m); torus(r-.05,.03,m,z=.05); lathe([(0,-.05),(r*.35,-.045),(r*.7,-.03),(r*.98,0),(r*.7,.03),(r*.35,.045),(0,.05)],clear(.45,.02,dust=.07),axis='z'); lathe([(0,-r-h),(.10,-r-h),(.13,-r-h+.05),(.10,-r-h+.12),(.085,-r-h+.18),(.12,-r-h*.55),(.13,-r-h*.35),(.09,-r-.14),(.12,-r-.10),(.12,-r-.02),(.07,-r+.02)],m,seg=48); [torus(.105+.012*i%2,.014,m,y=-r-h*.3-i*.09,axis='y') for i in range(5)]

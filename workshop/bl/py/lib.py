# The studio: scene, camera, lights, materials, meshes, strands. My space: x right, y up, z to the viewer (1 = 10 cm)
import bpy, numpy as np, math, time, os
def B(v): v=np.asarray(v,float); return np.stack([v[...,0],-v[...,2],v[...,1]],-1)
def rgb(h,k=1.):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return tuple(k*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)
def lin(*a): return rgb(*a)
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return t*t*(3-2*t)
def reset(w=480,h=600,spp=64,view='AgX',look='AgX - Medium High Contrast',exposure=0.,threads=0):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='ACCURATE'
    c.max_bounces=10; c.diffuse_bounces=4; c.glossy_bounces=5; c.transmission_bounces=6; c.transparent_max_bounces=24; c.volume_bounces=0; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6.; c.sample_clamp_direct=0.
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.film_transparent=True; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.render.image_settings.color_depth='16'; s.render.use_persistent_data=False
    if threads: s.render.threads_mode='FIXED'; s.render.threads=threads
    s.view_settings.view_transform=view
    try: s.view_settings.look=look
    except Exception as e: print('look',e)
    s.view_settings.exposure=exposure
    s.render.hair_type='STRIP' if hasattr(s.render,'hair_type') else None
    try: bpy.context.scene.cycles_curves.shape='THICK'
    except Exception: pass
    return s
def look_at(o,p,t):
    from mathutils import Vector
    o.location=B(p); d=Vector(B(t))-Vector(B(p)); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
def camera(target,H,dist=15.,off=(0,0),lens_h=None):
    c=bpy.data.cameras.new('cam'); o=bpy.data.objects.new('cam',c); bpy.context.collection.objects.link(o); c.sensor_fit='VERTICAL'; c.sensor_height=24; c.lens=24*dist/H; look_at(o,(target[0]+off[0],target[1]+off[1],target[2]+dist),target); c.clip_end=200; bpy.context.scene.camera=o; return o
def area(p,t,size,power,color=(1,1,1),size_y=None,spread=None,vis_glossy=True,vis_diffuse=True):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.color=color[:3]; l.shape='RECTANGLE' if size_y else 'DISK'; l.size=size
    if size_y: l.size_y=size_y
    if spread: l.spread=spread
    o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); look_at(o,p,t); o.visible_glossy=vis_glossy; o.visible_diffuse=vis_diffuse; o.visible_camera=False; return o
def world(top=(.02,.025,.04),bot=(.01,.008,.012),hor=(.03,.03,.045),k=1.):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; g=G(tree=w.node_tree); c=g.n('ShaderNodeTexCoord').outputs['Generated']; z=g.n('ShaderNodeSeparateXYZ',Vector=c).outputs['Z']; r=g.ramp(g.map(z,-1,1),[(0,bot),(.5,hor),(1,top)]); b=g.n('ShaderNodeBackground',Color=r,Strength=k); g.link(b.outputs[0],g.n('ShaderNodeOutputWorld').inputs[0])
class G:
    "a small language for node trees"
    def __init__(s,name=None,tree=None):
        if tree is None: s.mat=bpy.data.materials.new(name); s.mat.use_nodes=True; tree=s.mat.node_tree
        s.t=tree; tree.nodes.clear()
    def link(s,a,b): s.t.links.new(a,b)
    def put(s,sock,v):
        if hasattr(v,'is_output'): s.t.links.new(v,sock)
        elif v is not None:
            if hasattr(v,'__len__') and not isinstance(v,str):
                n=len(sock.default_value); v=tuple(v)[:n]; v=v+(1.,)*(n-len(v))
            elif hasattr(sock,'default_value') and hasattr(sock.default_value,'__len__') and not isinstance(sock.default_value,str): n=len(sock.default_value); v=(v,)*3+(1.,)*(n-3)
            sock.default_value=v
    def n(s,typ,props=None,**inp):
        nd=s.t.nodes.new(typ)
        for k,v in (props or {}).items(): setattr(nd,k,v)
        for k,v in inp.items():
            if v is None: continue
            s.put(nd.inputs[int(k[1:])] if k[0]=='i' and k[1:].isdigit() else nd.inputs[k.replace('_',' ')],v)
        return nd
    def pos(s): return s.n('ShaderNodeTexCoord').outputs['Object']
    def attr(s,name,out='Color'): return s.n('ShaderNodeAttribute',{'attribute_name':name}).outputs[out]
    def noise(s,v=None,scale=5.,detail=4.,rough=.55,dist=0.,out='Fac'): return s.n('ShaderNodeTexNoise',Vector=v or s.pos(),Scale=scale,Detail=detail,Roughness=rough,Distortion=dist).outputs[0 if out=='Fac' else 1]
    def voro(s,v=None,scale=5.,feature='F1',rand=1.,out='Distance',metric='EUCLIDEAN',smooth=None):
        nd=s.n('ShaderNodeTexVoronoi',{'feature':feature,'distance':metric} if feature not in('DISTANCE_TO_EDGE','N_SPHERE_RADIUS') else {'feature':feature},Vector=v or s.pos(),Scale=scale,Randomness=rand)
        if smooth is not None: s.put(nd.inputs['Smoothness'],smooth)
        return nd.outputs[out]
    def wave(s,v,scale,dist=0.,detail=2.,typ='BANDS',direction='X',prof='SIN'): return s.n('ShaderNodeTexWave',{'wave_type':typ,'bands_direction':direction,'wave_profile':prof},Vector=v,Scale=scale,Distortion=dist,Detail=detail).outputs[1]
    def m(s,op,a,b=None,c=None,clamp=False):
        nd=s.n('ShaderNodeMath',{'operation':op,'use_clamp':clamp}); s.put(nd.inputs[0],a)
        if b is not None: s.put(nd.inputs[1],b)
        if c is not None: s.put(nd.inputs[2],c)
        return nd.outputs[0]
    def add(s,a,b): return s.m('ADD',a,b)
    def mul(s,a,b): return s.m('MULTIPLY',a,b)
    def map(s,x,a,b,c=0.,d=1.,smooth=False):
        nd=s.n('ShaderNodeMapRange',{'interpolation_type':'SMOOTHSTEP' if smooth else 'LINEAR','clamp':True}); 
        for i,v in enumerate((x,a,b,c,d)): s.put(nd.inputs[i],v)
        return nd.outputs[0]
    def ss(s,a,b,x): 
        if a<=b: return s.map(x,a,b,0.,1.,True)
        return s.map(x,b,a,1.,0.,True)
    def ramp(s,f,stops,mode='LINEAR'):
        nd=s.n('ShaderNodeValToRGB'); r=nd.color_ramp; r.interpolation=mode
        while len(r.elements)<len(stops): r.elements.new(.5)
        for e,(p,c) in zip(r.elements,stops): e.position=p; c=(c,)*3 if not hasattr(c,'__len__') else tuple(c); e.color=c[:3]+(1,)
        s.put(nd.inputs[0],f); return nd.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        nd=s.n('ShaderNodeMix',{'data_type':'RGBA','blend_type':mode}); s.put(nd.inputs[0],f); s.put(nd.inputs[6],a); s.put(nd.inputs[7],b); return nd.outputs[2]
    def vscale(s,v,k,off=(0,0,0),rot=(0,0,0)): return s.n('ShaderNodeMapping',Vector=v,Scale=k if hasattr(k,'__len__') else (k,)*3,Location=off,Rotation=rot).outputs[0]
    def warp(s,v,amt,scale): 
        c=s.n('ShaderNodeTexNoise',Vector=v,Scale=scale,Detail=3.).outputs[1]; d=s.n('ShaderNodeVectorMath',{'operation':'SUBTRACT'},i0=c,i1=(.5,.5,.5)).outputs[0]; e=s.n('ShaderNodeVectorMath',{'operation':'SCALE'},i0=d); s.put(e.inputs['Scale'],amt); return s.n('ShaderNodeVectorMath',{'operation':'ADD'},i0=v,i1=e.outputs[0]).outputs[0]
    def bump(s,h,strength=.5,dist=.01,normal=None): return s.n('ShaderNodeBump',Height=h,Strength=strength,Distance=dist,Normal=normal).outputs[0]
    def hsv(s,c,h=.5,sat=1.,v=1.): return s.n('ShaderNodeHueSaturation',Color=c,Hue=h,Saturation=sat,Value=v).outputs[0]
    def pbr(s,**k): 
        names={'base':'Base Color','rough':'Roughness','metal':'Metallic','normal':'Normal','sss':'Subsurface Weight','radius':'Subsurface Radius','sssscale':'Subsurface Scale','spec':'Specular IOR Level','coat':'Coat Weight','coatrough':'Coat Roughness','coatnormal':'Coat Normal','coattint':'Coat Tint','sheen':'Sheen Weight','sheenrough':'Sheen Roughness','sheentint':'Sheen Tint','emit':'Emission Color','emits':'Emission Strength','film':'Thin Film Thickness','filmior':'Thin Film IOR','trans':'Transmission Weight','ior':'IOR','alpha':'Alpha','aniso':'Anisotropic','tint':'Specular Tint'}
        nd=s.n('ShaderNodeBsdfPrincipled')
        for a,v in k.items(): s.put(nd.inputs[names[a]],v)
        return nd.outputs[0]
    def out(s,sh,disp=None): 
        o=s.n('ShaderNodeOutputMaterial'); s.link(sh,o.inputs['Surface'])
        if disp is not None: s.link(disp,o.inputs['Displacement'])
        return s.mat
def mesh(name,V,F,mat=None,smooth=True,sub=0,attrs=None,uv=None):
    V=B(V).astype(np.float32); F=np.asarray(F,np.int32); me=bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); k=F.shape[1]; me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,k,dtype=np.int32)); 
    try: me.polygons.foreach_set('loop_total',np.full(len(F),k,np.int32))
    except Exception: pass
    if k==4 and False: pass
    for n,a in (attrs or {}).items():
        a=np.asarray(a,np.float32)
        if a.ndim==1: at=me.attributes.new(n,'FLOAT','POINT'); at.data.foreach_set('value',a)
        elif n in('P0','PQ'): at=me.attributes.new(n,'FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',a.ravel())
        else:
            if a.shape[1]==3: a=np.concatenate([a,np.ones((len(a),1),np.float32)],1)
            at=me.attributes.new(n,'FLOAT_COLOR','POINT'); at.data.foreach_set('color',a.ravel())
    if uv is not None: u=me.uv_layers.new(name='uv'); u.data.foreach_set('uv',np.asarray(uv,np.float32).reshape(-1))
    me.update(calc_edges=True); me.validate(); 
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    if mat: me.materials.append(mat)
    if sub: md=o.modifiers.new('s','SUBSURF'); md.levels=sub; md.render_levels=sub
    return o
def strands(name,P,r0,r1,mat,col=None,taper=.6,rand=None):
    "P: strands x points x 3"
    P=np.asarray(P,np.float32); n,k=P.shape[:2]; c=bpy.data.hair_curves.new(name); c.add_curves([k]*n); c.attributes['position'].data.foreach_set('vector',B(P).astype(np.float32).ravel()) if 'position' in c.attributes else c.points.foreach_set('position',B(P).astype(np.float32).ravel())
    t=np.linspace(0,1,k); w=np.where(t<taper,1.,1-(t-taper)/(1-taper)*1.)[None]; r0=np.broadcast_to(np.asarray(r0,float).reshape(-1,1),(n,1)); rad=(r1+(r0-r1)*w).astype(np.float32); a=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT'); a.data.foreach_set('value',np.broadcast_to(rad,(n,k)).ravel().astype(np.float32))
    tt=c.attributes.new('t','FLOAT','POINT'); tt.data.foreach_set('value',np.broadcast_to(t[None],(n,k)).ravel().astype(np.float32))
    if col is not None: a=c.attributes.new('Col','FLOAT_COLOR','CURVE'); q=np.concatenate([np.asarray(col,np.float32),np.ones((n,1),np.float32)],1); a.data.foreach_set('color',q.ravel())
    if rand is not None: a=c.attributes.new('rnd','FLOAT','CURVE'); a.data.foreach_set('value',np.asarray(rand,np.float32))
    o=bpy.data.objects.new(name,c); bpy.context.collection.objects.link(o); c.materials.append(mat); return o
def render(path,bloom=0.):
    s=bpy.context.scene; s.render.filepath=path; t=time.time()
    if os.environ.get('BORDER'): # only a part of the picture: left, bottom, right, top as fractions
        q=[float(v) for v in os.environ['BORDER'].split(',')]; s.render.use_border=True; s.render.use_crop_to_border=False; s.render.border_min_x,s.render.border_min_y,s.render.border_max_x,s.render.border_max_y=q
    bpy.ops.render.render(write_still=True)
    if bloom:
        # a second picture of only what shines, blurred, on top
        from PIL import Image; from scipy.ndimage import gaussian_filter
        k=G('black'); bk=k.out(k.n('ShaderNodeEmission',Color=(0,0,0),Strength=0.).outputs[0]); keep=('glow','eyeball','gem')
        for o in s.objects:
            if o.type=='LIGHT': o.hide_render=True
            elif hasattr(o.data,'materials') and len(o.data.materials) and not o.data.materials[0].name.startswith(keep):
                if o.data.materials[0].name.startswith('cornea'): o.hide_render=True
                else: o.data.materials[0]=bk
        w=s.world.node_tree
        for n in w.nodes:
            if n.type=='BACKGROUND': n.inputs[1].default_value=0.
        W,H=s.render.resolution_x,s.render.resolution_y; f=2; s.render.resolution_x=W//f; s.render.resolution_y=H//f; s.cycles.samples=12; s.cycles.use_denoising=False; q=path[:-4]+'_b.png'; s.render.filepath=q; s.render.film_transparent=False; bpy.ops.render.render(write_still=True)
        g=np.asarray(Image.open(q).convert('RGB'),float)/255; g=g**2.2; u=H/600/f; B=sum(np.stack([gaussian_filter(g[...,i],r*u) for i in range(3)],-1)*m for r,m in ((2.5,.55),(7,.55),(20,.65)))*bloom
        im=np.asarray(Image.open(path).convert('RGBA').resize((W,H)),float)/255; al=im[...,3:]; c=(im[...,:3]**2.2)*al; B=np.asarray(np.stack([np.asarray(Image.fromarray(B[...,i].astype(np.float32)).resize((W,H),Image.BICUBIC)) for i in range(3)],-1)); B=np.clip(B,0,1); o=1-(1-np.clip(c,0,1))*(1-B); A=np.clip(1-(1-al)*(1-B.max(-1,keepdims=True)**(1/2.2)),0,1); r=np.clip(o/np.maximum(A,1e-4),0,1)**(1/2.2); Image.fromarray((np.concatenate([r,A],-1)*255+.5).astype(np.uint8)).save(path); os.remove(q)
    print('render %.1fs'%(time.time()-t),path,flush=True)
# ------------------------------------------------ eyes
def vnoise(x,seed=0):
    x=np.asarray(x,float); i=np.floor(x).astype(int); f=x-i; f=f*f*(3-2*f); r=lambda k:np.modf(np.abs(np.sin((k+seed*131.7)*127.1)*43758.5453))[0]; return r(i)*(1-f)+r(i+1)*f
def eye(c,R,gaze,iris,mat_gloss=None,iris_r=.50,pupil=.36,slit=None,sclera=(.80,.74,.70),limbal=.75,glow=0.,vein=.6,seed=1,inner=None,dark=None,shape=None,galaxy=False):
    """an eyeball: white with fine veins, a recessed iris with fibres, a clear bulging cornea. gaze: point it looks at"""
    c=np.asarray(c,float); nt,na=150,(420 if galaxy else 220); th=np.concatenate([np.linspace(0,iris_r*1.25,100)**1,np.linspace(iris_r*1.25,math.pi*.62,nt-100+1)[1:]]); a=np.linspace(0,2*math.pi,na,endpoint=False); T,A=np.meshgrid(th,a,indexing='ij'); T=T[:nt]; rr=np.sin(T)/math.sin(iris_r)
    d=np.where(T<iris_r,math.cos(iris_r)-.055*np.sqrt(np.clip(1-rr*rr,0,1))*1.,np.cos(T)); edge=ss(iris_r-.03,iris_r+.02,T); z=np.cos(T)*edge+(math.cos(iris_r)-.10+.05*rr*rr)*(1-edge); X=np.stack([np.sin(T)*np.cos(A),np.sin(T)*np.sin(A),z],-1)*R
    f1=vnoise(A*18/math.pi*3+vnoise(rr*5,3)*1.5,seed)*.6+vnoise(A*40/math.pi*3+rr*3,seed+5)*.4; f2=vnoise(A*9/math.pi*3,seed+9)
    iris=np.array(iris); inn=np.array(inner if inner is not None else iris*np.array([1.5,1.3,1.1])); dk=np.array(dark if dark is not None else iris*.12)
    k=(.35+1.05*f1**1.6)[...,None]; col=iris*k; col=col*(1-ss(.62,.38,rr)[...,None]*.75)+inn*(.6+.8*f1[...,None])*(ss(.62,.38,rr)[...,None]*.75); col=col*(1-ss(limbal,1.0,rr)[...,None]*.93)+dk*(ss(limbal,1.0,rr)[...,None]*.93); col=col*(.8+.4*f2[...,None])
    if slit: 
        px=np.sin(T)*np.cos(A)/math.sin(iris_r); py=np.sin(T)*np.sin(A)/math.sin(iris_r); w=slit*np.sqrt(np.clip(1-(py/.93)**2,0,1)); pu=ss(.03,-.03,np.abs(px)-w)*ss(.99,.9,np.abs(py))
    else: pu=ss(pupil+.03,pupil-.03,rr+.03*(f1-.5))
    col=col*(1-pu[...,None])
    ve=np.zeros_like(T); rng=np.random.RandomState(seed)
    for i in range(46):
        a0=rng.rand()*2*math.pi; am=rng.uniform(.05,.16); wv=a0+am*np.sin((T-iris_r)*rng.uniform(5,9)+rng.rand()*6)+.05*np.sin((T-iris_r)*rng.uniform(18,30)); dd=np.abs((A-wv+math.pi)%(2*math.pi)-math.pi)*np.sin(T); L=rng.uniform(.10,.6); ve=np.maximum(ve,ss(.013,.002,dd)*ss(iris_r+L*.4,iris_r+L*.4+.7,T)*rng.uniform(.4,1))
    sc=np.array(sclera)*np.ones(T.shape+(1,)); sc=sc*(1-.35*ss(iris_r+.2,iris_r+1.0,T)[...,None]*np.array([.1,.75,.85])); sc=sc*(1-ve[...,None]*vein*np.array([.25,.85,.85])); e2=ss(iris_r-.015,iris_r+.03,T)[...,None]; C=col*(1-e2)+sc*e2
    g=glow*(1-e2[...,0])*(1-pu)*(.35+1.1*f1)*(1-ss(limbal,1.,rr)*.9)
    if galaxy: # two arms of stars around the pupil
        rg=np.random.RandomState(seed+77); lr=np.log(rr+.10); w1=(.5+.5*np.cos(2*A-4.2*lr+.6))**2.2; w2=(.5+.5*np.cos(4*A-6.*lr+2.))**3; fall=ss(1.02,.45,rr)*ss(pupil-.02,pupil+.10,rr); n_=vnoise(A*30/math.pi*3+rr*9,seed+21); lum=(w1*.95+w2*.25)*fall*(.55+.8*n_)+.34*np.exp(-((rr-pupil-.045)/.050)**2)+.16*np.exp(-((rr-.90)/.050)**2); st=np.zeros_like(T)
        for i in range(74):
            r0=pupil+.08+(.97-pupil-.08)*rg.rand()**.8; a0=rg.rand()*2*math.pi; sz=rg.choice([.020,.027,.040],p=[.6,.3,.1]); st=np.maximum(st,ss(sz,sz*.25,np.hypot(rr*np.cos(A)-r0*np.cos(a0),rr*np.sin(A)-r0*np.sin(a0)))*rg.uniform(.55,1.))
        st=st*(rr<.985); hu=ss(.5,.9,vnoise(A*6/math.pi*3+rr*2,seed+31))[...,None]; arm=iris*(1-hu)+np.array([.42,.16,.95])*hu; base=dk*(.75+.5*n_[...,None])+arm*lum[...,None]*1.15+inn*(np.exp(-((rr-pupil-.045)/.045)**2)[...,None]*.22); base=base*(1-pu[...,None])+np.array([.004,.006,.02])*pu[...,None]; base=base*(1-st[...,None])+np.array([.95,.98,1.])*st[...,None]; C=base*(1-e2)+sc*e2; g=(1-e2[...,0])*(glow*(.30+1.1*lum)*(1-pu)+1.7*st)
    # orient
    f=np.asarray(gaze,float)-c; f/=np.linalg.norm(f); u=np.array([0,1.,0]); r=np.cross(u,f); r/=np.linalg.norm(r); u=np.cross(f,r); M=np.stack([r,u,f],0); V=(X.reshape(-1,3)@M)
    if shape is not None: V=V*np.array(shape)
    V=V+c; idx=np.arange(nt*na).reshape(nt,na); F=np.stack([idx[:-1,:],np.roll(idx,-1,1)[:-1,:],np.roll(idx,-1,1)[1:,:],idx[1:,:]],-1).reshape(-1,4)
    g1=G('eyeball'); col_=g1.attr('Col'); gl=g1.attr('glow','Fac'); sh=g1.pbr(base=col_,rough=.35,sss=.0,spec=.2,emit=g1.mix(0. if galaxy else .25,col_,iris*3),emits=g1.mul(gl,1.)); g1.out(sh); mesh('eyeball',V,F,g1.mat,attrs={'Col':C.reshape(-1,3),'glow':g.reshape(-1)})
    # cornea and wet film
    b=1.012+.085*np.where(T<iris_r*1.30,(np.cos(np.clip(T/(iris_r*1.30),0,1)*math.pi/2))**1.8,0); X2=np.stack([np.sin(T)*np.cos(A),np.sin(T)*np.sin(A),np.cos(T)],-1)*R*b[...,None]; V2=X2.reshape(-1,3)@M
    if shape is not None: V2=V2*np.array(shape)
    V2=V2+c; m=bpy.data.materials.get('cornea')
    if m is None:
        g2=G('cornea'); fr=g2.n('ShaderNodeFresnel',IOR=1.42).outputs[0]; bp=g2.bump(g2.noise(scale=9.,detail=2.),.05,.02); gb=g2.n('ShaderNodeBsdfAnisotropic',Color=(1,1,1),Roughness=.045,Normal=bp).outputs[0]; tr=g2.n('ShaderNodeBsdfTransparent').outputs[0]; mx=g2.n('ShaderNodeMixShader',i0=g2.m('MINIMUM',g2.mul(fr,1.15),.26),i1=tr,i2=gb); g2.out(mx.outputs[0]); m=g2.mat
    mesh('cornea',V2,F,m); return c,R

# Renders the walls, windows, doors and shops of the city: colour, surface direction and a glass/light mask.
import bpy,sys,math,random,os
from mathutils import Vector
C='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/city/'; TX=C+'osm/textures/cc0textures/'
RES=int(sys.argv[1]); names=sys.argv[2].split(','); os.makedirs(C+'cells',exist_ok=True)
W,H=3.0,3.2
def lin(h,k=1): 
    h=h.lstrip('#'); return tuple(min(1,((int(h[i:i+2],16)/255)**2.2)*k) for i in (0,2,4))+(1,)
def reset():
    global S; bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
    S.render.engine='CYCLES'; S.cycles.samples=48; S.cycles.use_denoising=True; S.cycles.max_bounces=4; S.render.resolution_x=S.render.resolution_y=RES; S.render.pixel_aspect_x=1; S.view_settings.view_transform='Standard'; S.render.threads_mode='FIXED'; S.render.threads=2
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.93,.96,1,1); b.inputs[1].default_value=.72
    l=bpy.data.lights.new('sun','SUN'); l.energy=1.7; l.angle=.6; lo=bpy.data.objects.new('sun',l); S.collection.objects.link(lo); lo.rotation_euler=Vector((-.25,.62,-.85)).to_track_quat('-Z','Y').to_euler() # from above, a bit from the left, towards the wall
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=W; co=bpy.data.objects.new('c',c); S.collection.objects.link(co); co.location=(W/2,-8,W/2); co.rotation_euler=(math.pi/2,0,0); S.camera=co
MATS={}
def mat(name,color=None,tex=None,rep=1,tint=(1,1,1,1),rough=.8,bump=1,emit=0,mask=0,glass=False,dirt=.5,sat=1,val=1,axis='xz',gamma=1):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=rough; m['mask']=mask
    tc=N.new('ShaderNodeNewGeometry'); 
    if tex:
        mp=N.new('ShaderNodeMapping'); sep=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Position'],sep.inputs[0]); cb=N.new('ShaderNodeCombineXYZ'); 
        ad=N.new('ShaderNodeMath'); ad.operation='ADD'; L.new(sep.outputs[0],ad.inputs[0]); L.new(sep.outputs[1],ad.inputs[1])
        if axis=='xz': L.new(ad.outputs[0],cb.inputs[0]); L.new(sep.outputs[2],cb.inputs[1])
        else: L.new(sep.outputs[2],cb.inputs[0]); L.new(ad.outputs[0],cb.inputs[1])
        r=rep if isinstance(rep,tuple) else (rep,rep); mp.inputs['Scale'].default_value=(r[0]/3,r[1]/3,1); L.new(cb.outputs[0],mp.inputs[0])
        t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(TX+f'{tex}/{tex}_Color.jpg'); L.new(mp.outputs[0],t.inputs[0])
        hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=sat; hs.inputs['Value'].default_value=val; L.new(t.outputs[0],hs.inputs['Color']); gm=N.new('ShaderNodeGamma'); gm.inputs[1].default_value=gamma; L.new(hs.outputs[0],gm.inputs[0])
        mx=N.new('ShaderNodeMixRGB'); mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[2].default_value=tint; L.new(gm.outputs[0],mx.inputs[1]); col=mx.outputs[0]
        if bump and tex!='CorrugatedSteel005':
            tn=N.new('ShaderNodeTexImage'); tn.image=bpy.data.images.load(TX+f'{tex}/{tex}_Normal.jpg'); tn.image.colorspace_settings.name='Non-Color'; L.new(mp.outputs[0],tn.inputs[0])
            # the pictures' own normals, turned towards the wall (x right, z up, y in)
            sp=N.new('ShaderNodeSeparateColor'); L.new(tn.outputs[0],sp.inputs[0]); v=N.new('ShaderNodeCombineXYZ')
            def mm(o,a,bb): q=N.new('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; L.new(o,q.inputs[0]); q.inputs[1].default_value=a; q.inputs[2].default_value=bb; return q.outputs[0]
            L.new(mm(sp.outputs[0],2*bump,-bump),v.inputs[0]); L.new(mm(sp.outputs[1],2*bump,-bump),v.inputs[2]); va=N.new('ShaderNodeVectorMath'); va.operation='ADD'; L.new(v.outputs[0],va.inputs[0]); L.new(tc.outputs['Normal'],va.inputs[1]); nn=N.new('ShaderNodeVectorMath'); nn.operation='NORMALIZE'; L.new(va.outputs[0],nn.inputs[0]); L.new(nn.outputs[0],b.inputs['Normal'])
    else:
        rg=N.new('ShaderNodeRGB'); rg.outputs[0].default_value=color; col=rg.outputs[0]
    if dirt: # streaks of soot and rain that repeat with the cell
        sep2=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Position'],sep2.inputs[0])
        def ring(o,p,out):
            q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=2*math.pi/p; L.new(o,q.inputs[0]); r=[]
            for f in ('COSINE','SINE'): z=N.new('ShaderNodeMath'); z.operation=f; L.new(q.outputs[0],z.inputs[0]); r.append(z.outputs[0])
            return r
        cx,sx=ring(sep2.outputs[0],3,0)
        def noise(kx,kz,det):
            v=N.new('ShaderNodeCombineXYZ'); 
            for i,(o,k) in enumerate(((cx,kx),(sx,kx),(sep2.outputs[2],kz))): q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=k; L.new(o,q.inputs[0]); L.new(q.outputs[0],v.inputs[i])
            n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=det; L.new(v.outputs[0],n.inputs['Vector']); return n.outputs[0]
        rp=N.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.36; rp.color_ramp.elements[1].position=.66; d=1-.5*dirt; rp.color_ramp.elements[0].color=(d*.95,d*.93,d*.9,1); L.new(noise(2.3,.3,9),rp.inputs[0])
        m2=N.new('ShaderNodeMixRGB'); m2.blend_type='MULTIPLY'; m2.inputs[0].default_value=1; L.new(col,m2.inputs[1]); L.new(rp.outputs[0],m2.inputs[2]); col=m2.outputs[0]
        rp=N.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.35; rp.color_ramp.elements[1].position=.6; d=1-.4*dirt; rp.color_ramp.elements[0].color=(d,d,d*.97,1); L.new(noise(1.3,1.1,8),rp.inputs[0])
        m2=N.new('ShaderNodeMixRGB'); m2.blend_type='MULTIPLY'; m2.inputs[0].default_value=1; L.new(col,m2.inputs[1]); L.new(rp.outputs[0],m2.inputs[2]); col=m2.outputs[0]
    L.new(col,b.inputs['Base Color'])
    if emit: L.new(col,b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    if glass: # thin, dusty and dark: the night outside is added by the game
        N.remove(b); tr=N.new('ShaderNodeBsdfTransparent'); df=N.new('ShaderNodeBsdfDiffuse'); df.inputs[0].default_value=(.16,.18,.21,1); mxs=N.new('ShaderNodeMixShader'); mxs.inputs[0].default_value=glass; L.new(tr.outputs[0],mxs.inputs[1]); L.new(df.outputs[0],mxs.inputs[2]); L.new(mxs.outputs[0],N['Material Output'].inputs[0])
    return m
def mesh(name,V,F,m):
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); me.materials.append(m); o=bpy.data.objects.new(name,me); S.collection.objects.link(o); return o
def box(x0,x1,z0,z1,y0,y1,m,bev=.006,rot=0): # y towards the street is negative
    V=[(x,y,z) for x in (x0,x1) for y in (y0,y1) for z in (z0,z1)]; o=mesh('b',V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m)
    if rot: c=Vector(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)); 
    if rot:
        for v in o.data.vertices: v.co=v.co-c
        o.location=c; o.rotation_euler=(0,rot,0)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2; b.limit_method='NONE'
    return o
def wall(m,holes): # a wall of three cells with openings, so that shadows fit at the seams
    xs=sorted({-1.,4.}|{h[i] for h in holes for i in (0,1)}); zs=sorted({-1.,4.4}|{h[i] for h in holes for i in (2,3)})
    for i in range(len(xs)-1):
        for j in range(len(zs)-1):
            x,z=(xs[i]+xs[i+1])/2,(zs[j]+zs[j+1])/2
            if any(h[0]<x<h[1] and h[2]<z<h[3] for h in holes): continue
            box(xs[i],xs[i+1],zs[j],zs[j+1],0,.32,m,0)
def shard(x0,x1,z0,z1,y,m,rs): # what is left of a broken pane
    cx,cz=(x0+x1)/2+rs.uniform(-.05,.05)*(x1-x0),(z0+z1)/2; n=26; O=[];I=[]
    for k in range(n):
        a=k/n*2*math.pi; c,s=math.cos(a),math.sin(a); t=min((x1-cx)/c if c>1e-6 else (x0-cx)/c if c<-1e-6 else 9,(z1-cz)/s if s>1e-6 else (z0-cz)/s if s<-1e-6 else 9); r=t*(rs.uniform(.55,.78) if k%2 else rs.uniform(.8,.98)); O.append((cx+c*t,y,cz+s*t)); I.append((cx+c*r,y,cz+s*r))
    mesh('s',O+I,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)],m)
def room(x0,x1,z0,z1,d,m,lit=None):
    box(x0,x1,z0,z1,d,d+.02,m,0)
    for a in ((x0-.02,x0,z0,z1),(x1,x1+.02,z0,z1),(x0,x1,z0-.02,z0),(x0,x1,z1,z1+.02)): box(*a,.2,d,m,0)
def curtain(x0,x1,z0,z1,y,m,open_=0,rs=random):
    n=60; V=[];F=[]; ph=rs.uniform(0,6)
    for k in range(n+1):
        t=k/n; x=x0+(x1-x0)*t; f=math.sin(t*31+ph)*.022+math.sin(t*13+ph)*.018
        V+= [(x,y+f,z1),(x0+(x1-x0)*t*(1-open_),y+f*1.6,z0)]
    F=[(2*k,2*k+1,2*k+3,2*k+2) for k in range(n)]; o=mesh('c',V,F,m); [setattr(p,'use_smooth',True) for p in o.data.polygons]
def text(s,x,z,size,m,y=-.1,font=None,ext=.012):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ext; c.bevel_depth=.002; f=font or '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
    if os.path.exists(f): c.font=bpy.data.fonts.load(f)
    o=bpy.data.objects.new('t',c); o.location=(x,y,z); o.rotation_euler=(math.pi/2,0,0); c.materials.append(m); S.collection.objects.link(o)
    bpy.context.view_layer.update(); 
    if o.dimensions.x>2.5: o.scale=(2.5/o.dimensions.x,)*3
def style(i):
    if i==0: return dict(wall=mat('w',tex='Bricks029',rep=2,tint=lin('#dc9a88'),sat=.8,val=.95,gamma=1.45),trim=mat('t',tex='Concrete034',rep=(2,3),tint=lin('#d9cdb8')),frame=mat('f',lin('#d8d2c4'),rough=.5,dirt=.8))
    if i==1: return dict(wall=mat('w',tex='Bricks008',rep=2,tint=lin('#f4e6cf'),val=1.15),trim=mat('t',tex='Concrete034',rep=(2,3),tint=lin('#cfc2a8')),frame=mat('f',lin('#3c4a42'),rough=.45))
    if i==2: return dict(wall=mat('w',tex='Plaster002',rep=1,tint=lin('#cf9f63'),bump=1.6,dirt=.95),trim=mat('t',tex='Plaster002',rep=2,tint=lin('#ddd2ba'),dirt=.8),frame=mat('f',lin('#6b4a34'),rough=.6,dirt=.8))
    return dict(wall=mat('w',tex='Bricks029',rep=2,tint=lin('#c0a594'),sat=.4,val=.78,gamma=1.5),trim=mat('t',tex='CorrugatedSteel005',rep=1,tint=lin('#b8b0a4')),frame=mat('f',lin('#20262b'),rough=.4))
def window(i,kind,rs):
    st=style(i); w,t,f=st['wall'],st['trim'],st['frame']
    if kind=='wall': wall(w,[]); box(-1,4,-.09,.0,-.035,.1,t) if i in (1,2) else None; box(-1,4,3.11,3.2,-.035,.1,t) if i in (1,2) else None; return
    x0,x1,z0,z1=[(.86,2.14,.72,2.62),(.8,2.2,.62,2.6),(.92,2.08,.66,2.6),(.45,2.55,.75,2.55)][i]
    H0=[(x0+d,x1+d,z0,z1) for d in (0,)]; wall(w,H0)
    if i in (1,2): box(-1,4,-.09,.0,-.035,.1,t); box(-1,4,3.11,3.2,-.035,.1,t)
    # stone around the window
    if i==0:
        box(x0-.12,x1+.12,z0-.13,z0,-.09,.2,t,.012); n=5
        for k in range(n): a=x0-.16+(x1-x0+.32)*k/n; b=x0-.16+(x1-x0+.32)*(k+1)/n; box(a+.004,b-.004,z1,z1+.24+(.07 if k==2 else 0),-.045-(.025 if k==2 else 0),.2,t,.01)
    elif i in (1,2):
        box(x0-.17,x0,z0,z1+.17,-.06,.2,t,.012); box(x1,x1+.17,z0,z1+.17,-.06,.2,t,.012); box(x0,x1,z1,z1+.17,-.06,.2,t,.012); box(x0-.24,x1+.24,z0-.13,z0,-.13,.2,t,.014)
        if i==1: box(x0-.27,x1+.27,z1+.17,z1+.25,-.17,.2,t,.014); [box(x0-.17+k*(x1-x0+.24),x0-.07+k*(x1-x0+.24),z0-.3,z0-.13,-.09,.1,t,.02) for k in (0,1)]
        else: mesh('g',[(x0-.24,-.13,z1+.19),(x1+.24,-.13,z1+.19),((x0+x1)/2,-.13,z1+.44),(x0-.24,0,z1+.19),(x1+.24,0,z1+.19),((x0+x1)/2,0,z1+.44)],[(0,1,2),(0,2,5,3),(1,4,5,2),(0,3,4,1)],t)
    else: box(x0-.06,x1+.06,z0-.1,z0,-.06,.2,t,.01); box(x0-.1,x1+.1,z1,z1+.2,-.012,.2,t,.008)
    lit=kind=='lit'; dk=mat('r',lin('#33343a' if not lit else '#c99a62'),dirt=0,emit=0 if not lit else 1.0,mask=1 if lit else 0); room(x0-.0,x1+.0,z0,z1,1.1 if not lit else .8,dk)
    y=.17; fw=.055
    if kind!='board' or True:
        for a in ((x0,x0+fw,z0,z1),(x1-fw,x1,z0,z1),(x0,x1,z0,z0+fw),(x0,x1,z1-fw,z1)): box(*a,y-.04,y+.04,f)
        if i==3: vs=[x0+(x1-x0)*k/5 for k in range(1,5)]; hs=[z0+(z1-z0)*k/4 for k in range(1,4)]; bw=.016
        elif i==0: vs=[(x0+x1)/2]; hs=[(z0+z1)/2]; bw=.024
        else: vs=[(x0+x1)/2]; hs=[z0+(z1-z0)*.68]; bw=.032
        for v in vs: box(v-bw,v+bw,z0,z1,y-.03,y+.03,f)
        for h in hs: box(x0,x1,h-bw,h+bw,y-.034,y+.03,f)
        X=[x0]+vs+[x1]; Z=[z0]+hs+[z1]; g=mat('gl',(0,0,0,1),glass=.32 if not lit else .06,mask=.5 if not lit else 1); hole=set(rs.sample([(a,b) for a in range(len(X)-1) for b in range(len(Z)-1)],{0:3,1:3,2:3,3:9}[i])) if kind=='broken' else set()
        for a in range(len(X)-1):
            for b in range(len(Z)-1):
                if (a,b) in hole:
                    if rs.random()<.8: shard(X[a]+bw,X[a+1]-bw,Z[b]+bw,Z[b+1]-bw,y,mat('gs',lin('#4d5a66'),dirt=0,mask=.5,rough=.3),rs)
                else: mesh('p',[(X[a],y,Z[b]),(X[a+1],y,Z[b]),(X[a+1],y,Z[b+1]),(X[a],y,Z[b+1])],[(0,1,2,3)],g)
    if kind in ('dark','dark2','lit','broken'):
        cu=mat('cu',lin({'lit':'#b9482e','dark':'#b3aa98','dark2':'#d6cfbd','broken':'#8d8478'}[kind]),dirt=.8 if not lit else 0,emit=.75 if lit else 0,mask=1 if lit else 0,rough=.9)
        if kind=='dark2': 
            bl=mat('bl',lin('#cfc6b0'),dirt=.9); q=z0+(z1-z0)*rs.uniform(.35,.6)
            for k in range(int((z1-q)/.045)): zz=z1-k*.045; box(x0,x1,zz-.036,zz,.26,.285,bl,0)
        elif kind=='broken': curtain(x0,x0+(x1-x0)*.34,z0,z1,.33,cu,.5,rs)
        else: k=.3 if kind=='dark' else .27; curtain(x0,x0+(x1-x0)*k,z0,z1,.33,cu,.25,rs); curtain(x1,x1-(x1-x0)*k,z0,z1,.33,cu,.25,rs)
        if lit: # somebody left the light on
            box(x0+.2*(x1-x0),x1-.2*(x1-x0),z0,z0+.5,.6,.7,mat('fu',lin('#4a2c1c'),dirt=0,emit=.25,mask=.8),.02); lm=mat('la',lin('#ffe9b8'),emit=3,dirt=0,mask=1); bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=.17,radius2=.1,depth=.22,location=((x0+x1)/2+.12,.62,z0+.86)); bpy.context.object.data.materials.append(lm)
    if kind=='board':
        n=5
        for k in range(n):
            z=z0+(z1-z0)*(k+.5)/n+rs.uniform(-.04,.04); pl=mat('pl',tex='Wood026',rep=(1,2.2),tint=lin('#b9a68e',1.0),sat=.5,val=rs.uniform(.9,1.6),dirt=.8); box(x0-rs.uniform(.08,.2),x1+rs.uniform(.08,.2),z-.13,z+.13,-.1-.03*(k%2),-.06-.03*(k%2),pl,.006,rs.uniform(-.09,.09))
def shop(kind,rs):
    idx={'shop':0,'shopB':1,'shopC':2,'shopD':3,'shoplit':4}[kind]; name,colr,ink=[('BAKERY','#5a2f22','#e6cf9c'),('BOOKS','#1f4436','#e2c98f'),('PHARMACY','#27405e','#e8e4d6'),('FLOWERS','#5d2944','#eed9c4'),('CAFÉ','#40281c','#f1d9a0')][idx]; lit=kind=='shoplit'
    wd=mat('wd',lin(colr),rough=.45,dirt=.7); wall(mat('w',tex='CorrugatedSteel005',rep=1,tint=lin('#b5aa9c')),[(.12,2.88,.0,2.95)]); 
    box(.02,2.98,2.42,2.95,-.1,.2,wd,.012); box(-.0,3.0,2.95,3.05,-.2,.2,wd,.015); box(.02,2.98,2.36,2.42,-.13,.2,wd,.01); text(name,1.5,2.68,.36,mat('ink',lin(ink),rough=.4,dirt=.3,emit=.0),-.115)
    for x in (.06,2.76): box(x,x+.18,0,2.4,-.09,.2,wd,.012); box(x+.04,x+.14,.7,2.25,-.105,-.05,wd,.012)
    box(.24,2.76,0,.55,-.03,.2,wd,.01); [box(a,a+.72,.1,.45,-.05,0,wd,.014) for a in (.32,1.14,1.96)]; box(.24,2.76,.55,.61,-.07,.2,wd,.01)
    room(.24,2.76,.55,2.36,1.5,mat('r',lin('#4a4640' if not lit else '#d39a58'),dirt=.3 if not lit else 0,emit=0 if not lit else .8,mask=1 if lit else 0)); 
    for v in (1.08,1.92): box(v-.025,v+.025,.61,2.36,.04,.12,wd)
    box(.24,2.76,1.95,2.0,.04,.12,wd); g=mat('g',(0,0,0,1),glass=.22 if not lit else .05,mask=.5 if not lit else 1); X=[.24,1.08,1.92,2.76]; br=rs.randrange(3)
    for a in range(3):
        if a==br and not lit: shard(X[a]+.03,X[a+1]-.03,.62,1.95,.08,mat('gs',lin('#56636e'),dirt=0,mask=.5,rough=.3),rs)
        else: mesh('p',[(X[a],.08,.61),(X[a+1],.08,.61),(X[a+1],.08,1.95),(X[a],.08,1.95)],[(0,1,2,3)],g)
        mesh('p',[(X[a],.08,2),(X[a+1],.08,2),(X[a+1],.08,2.36),(X[a],.08,2.36)],[(0,1,2,3)],g)
    e=.5 if lit else 0; sh=mat('sh',tex='Wood026',rep=1,tint=lin('#c8a888'),dirt=.4,emit=e*.6,mask=.9 if lit else 0)
    for z in (.95,1.4,1.82):
        box(.3,2.7,z-.03,z,.7,1.05,sh,.004); x=.36
        while x<2.6:
            if rs.random()<(.78 if lit else .5): h=rs.uniform(.12,.3); ww=rs.uniform(.05,.16); box(x,x+ww,z,z+h,.76,.9,mat('it',lin(rs.choice(['#a33b2c','#c98f3a','#3f6b5a','#d9cfb8','#43566e','#7a4a63','#c46a35'])),dirt=.3,emit=e,mask=.9 if lit else 0),.008)
            x+=rs.uniform(.1,.24)
def shutter(k,rs):
    w=style([3,0,1][k])['wall']; wall(w,[(.2,2.8,-1,2.62)]); t=mat('t',tex='CorrugatedSteel005',rep=1,tint=lin('#a8a29a')); m=mat('m',lin(['#8b949b','#6f7f7a','#8a7f70'][k]),rough=.45,dirt=1.1); bpy.data.materials
    box(.12,2.88,2.62,2.95,-.16,.2,t,.02); [box(a,a+.1,-.2,2.62,-.03,.2,t,.01) for a in (.15,2.75)]; n=30; V=[];F=[]
    for j in range(n*6+1): z=2.62*j/(n*6); y=.1-.028*abs(math.sin(j/6*math.pi))**.6; V+=[(.2,y,z),(2.8,y,z)]
    F=[(2*j,2*j+1,2*j+3,2*j+2) for j in range(n*6)]; mesh('sh',V,F,m); box(.25,2.75,-.1,.12,.03,.12,t,.01); box(1.38,1.62,.16,.2,.0,.1,mat('h',lin('#222222'),dirt=0),.01)
def door(rs):
    st=style(1); wall(st['wall'],[(.88,2.12,-1,2.75)]); t=st['trim']; box(.68,.88,0,2.95,-.08,.2,t,.012); box(2.12,2.32,0,2.95,-.08,.2,t,.012); box(.68,2.32,2.75,2.95,-.08,.2,t,.012); box(.58,2.42,2.95,3.05,-.18,.2,t,.014); box(.7,2.3,-.02,.1,-.12,.3,t,.012)
    wd=mat('wd',tex='Wood026',rep=1.5,tint=lin('#c98f72'),axis='zx',sat=.9,val=.9,dirt=.8); box(.88,2.12,.1,2.2,.17,.24,wd,0); room(.88,2.12,2.28,2.75,.8,mat('r',lin('#26262c'),dirt=0)); box(.88,2.12,2.2,2.28,.1,.24,wd,.008); mesh('p',[(.88,.18,2.28),(2.12,.18,2.28),(2.12,.18,2.75),(.88,.18,2.75)],[(0,1,2,3)],mat('g',(0,0,0,1),glass=.3,mask=.5)); box(1.485,1.515,2.28,2.75,.14,.2,wd,.005)
    for a in (.9,1.52):
        box(a,a+.58,.12,2.18,.12,.2,wd,.006)
        for z0,z1 in ((.25,.8),(.92,1.98)): box(a+.08,a+.5,z0,z1,.105,.13,wd,.02); box(a+.13,a+.45,z0+.05,z1-.05,.085,.12,wd,.03)
    br=mat('br',lin('#c79a45'),rough=.3,dirt=.2)
    for x in (1.44,1.58): bpy.ops.mesh.primitive_uv_sphere_add(radius=.034,location=(x,.05,1.05)); bpy.context.object.data.materials.append(br)
def glassw(kind,rs):
    fr=mat('fr',lin('#59626b'),rough=.35,dirt=.6); sp=mat('sp',tex='Facade005',rep=1,tint=lin('#cfd6dc'),dirt=.5); lit=kind=='glasslit'
    box(-1,4,-.1,.42,.05,.2,sp,0); box(-1,4,3.18,3.4,.05,.2,sp,0); 
    for z in (0.0,.42,3.17): box(-1,4,z-.03,z+.03,-.03,.1,fr,.006)
    for x in (0,1.5,3): box(x-.035,x+.035,-1,4,-.09,.1,fr,.008)
    room(-.02,3.02,.42,3.2,1.6,mat('r',lin('#3b3e45'),dirt=0)); box(-1,4,3.0,3.03,.4,1.6,mat('ce',lin('#7a7d82'),dirt=0),0)
    if lit: room(.03,1.47,.42,3.2,1.4,mat('rl',lin('#d9a862'),dirt=0,emit=.9,mask=1)); box(.3,1.2,.42,1.1,.7,1,mat('de',lin('#54321f'),dirt=0,emit=.2,mask=.8),.02); box(.2,1.3,2.9,2.94,.5,.7,mat('tu',lin('#fff0cc'),dirt=0,emit=3,mask=1),0)
    for a in (0,1):
        x0,x1=.035+a*1.5,1.465+a*1.5
        if kind=='glassbroken' and a==0: shard(x0,x1,.45,3.14,.05,mat('gs',lin('#4d5c69'),dirt=0,mask=.5,rough=.3),rs)
        else: mesh('p',[(x0,.05,.45),(x1,.05,.45),(x1,.05,3.14),(x0,.05,3.14)],[(0,1,2,3)],mat('g',(0,0,0,1),glass=.38 if not(lit and a==0) else .05,mask=.5 if not(lit and a==0) else 1))
    if not lit: 
        bl=mat('bl',lin('#aeb2b4'),dirt=.5); [box(1.55,2.95,3.1-k*.06,3.145-k*.06,.18,.2,bl,0) for k in range(rs.randrange(8,26))]
def flat_mats(fn): # replaces every material by one that shows only fn(material)
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        fn(m)
def render(p): S.render.filepath=p; bpy.ops.render.render(write_still=True)
for nm in names:
    reset(); rs=random.Random(nm); 
    if nm[0]=='w' and nm[1].isdigit(): window(int(nm[1]),nm[2:],rs)
    elif nm.startswith('shop'): shop(nm,rs)
    elif nm.startswith('shutter'): shutter({'shutter':0,'shutterB':1,'shutterC':2}[nm],rs)
    elif nm=='door': door(rs)
    else: glassw(nm,rs)
    # squeeze 3.2 m of height into a square picture
    root=bpy.data.objects.new('root',None); S.collection.objects.link(root)
    S.camera.scale=(1,1,1); S.render.pixel_aspect_x=W/H if False else 1
    S.camera.data.ortho_scale=H; S.camera.location.z=H/2; S.render.resolution_x=int(RES*W/H)
    render(C+f'cells/{nm}.png')
    # second picture: which way each spot faces, and what is glass or light
    S.cycles.samples=16; S.view_settings.view_transform='Raw'
    for o in S.objects:
        if o.type=='LIGHT': o.hide_render=True
    S.world.node_tree.nodes['Background'].inputs[1].default_value=0
    for m in bpy.data.materials:
        N=m.node_tree.nodes; L=m.node_tree.links; out=N['Material Output']; em=N.new('ShaderNodeEmission'); cb=N.new('ShaderNodeCombineColor'); b=N.get('Principled BSDF'); src=None
        if b and b.inputs['Normal'].is_linked: src=b.inputs['Normal'].links[0].from_socket
        else: src=N.new('ShaderNodeNewGeometry').outputs['Normal']
        s=N.new('ShaderNodeSeparateXYZ'); L.new(src,s.inputs[0])
        for o,i in ((0,0),(2,1)): q=N.new('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; q.inputs[1].default_value=.5; q.inputs[2].default_value=.5; L.new(s.outputs[o],q.inputs[0]); L.new(q.outputs[0],cb.inputs[i])
        cb.inputs[2].default_value=m['mask']; L.new(cb.outputs[0],em.inputs[0]); L.new(em.outputs[0],out.inputs[0])
    S.cycles.use_denoising=False; render(C+f'cells/{nm}_x.png'); print('done',nm,flush=True)

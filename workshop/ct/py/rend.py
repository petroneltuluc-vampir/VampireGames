# renders parts of the kit from the front: colour, direction of the surface, gloss, shade, glass, depth.   rend.py cell [cell ...]   env: PX (pixels per metre) SPP LOOK=1 (picture with light, from the side)
import sys,os,time; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; sys.path[:0]=[S+'ct/py',S+'bl/py']
from lib import *
import importlib, numpy as np, tempfile
from kit import *
OUT=S+'ct/cells/'; TEX=S+'ct/tex/'; PHOTO=S+'city/osm/textures/cc0textures/'; PXM=float(os.environ.get('PX',341.333)); SPP=int(os.environ.get('SPP',20)); LOOK=os.environ.get('LOOK')
def hexl(h,k=1.): return tuple(rgb(h,k))
MATS={}
def img(name,arr=None,file=None,data=True):
    if name in bpy.data.images: return bpy.data.images[name]
    if file: im=bpy.data.images.load(file); im.name=name; im.colorspace_settings.name='Non-Color' if data else 'sRGB'; return im
    a=np.asarray(arr,np.float32); a=a[...,None].repeat(3,-1) if a.ndim==2 else a; h,w=a.shape[:2]; im=bpy.data.images.new(name,w,h,alpha=False,float_buffer=True,is_data=True); im.pixels.foreach_set(np.concatenate([a,np.ones((h,w,1),np.float32)],-1)[::-1].ravel()); im.update(); im.pack(); return im
def finish(g,base,rough,normal=None,metal=0.,ao=1.,glass=0.,emit=None,dist=.45):
    "the same surface for a picture with light and for the plain values"
    geo=g.n('ShaderNodeNewGeometry'); N=normal if normal is not None else geo.outputs['Normal']; a=g.n('ShaderNodeAmbientOcclusion',Distance=dist); a.samples=12; g.link(N,a.inputs['Normal']); A=g.mul(a.outputs['AO'],ao)
    def aov(name,v): o=g.n('ShaderNodeOutputAOV'); o.aov_name=name; g.put(o.inputs['Color'],v)
    aov('alb',base); s=g.n('ShaderNodeSeparateXYZ',Vector=N); c=g.n('ShaderNodeCombineXYZ'); g.link(s.outputs['X'],c.inputs[0]); g.link(s.outputs['Z'],c.inputs[1]); g.link(g.mul(s.outputs['Y'],-1.),c.inputs[2]); aov('nor',c.outputs[0])
    c=g.n('ShaderNodeCombineXYZ'); g.put(c.inputs[0],rough); g.put(c.inputs[1],A); g.put(c.inputs[2],glass); aov('msc',c.outputs[0]); p=g.n('ShaderNodeSeparateXYZ',Vector=geo.outputs['Position']); c=g.n('ShaderNodeCombineXYZ'); g.link(g.mul(p.outputs['Y'],-1.),c.inputs[0]); g.put(c.inputs[1],metal); g.put(c.inputs[2],g.attr('idd','Fac')); aov('dep',c.outputs[0])
    k=dict(base=base,rough=rough,metal=metal,normal=N); 
    if emit is not None: k.update(emit=emit[0],emits=emit[1])
    return g.out(g.pbr(**k))
def soft(g,r=.010,normal=None): b=g.n('ShaderNodeBevel',Radius=r,Normal=normal); b.samples=6; return b.outputs[0]
def edge(g,bn): d=g.n('ShaderNodeVectorMath',{'operation':'DOT_PRODUCT'},i0=bn,i1=g.n('ShaderNodeNewGeometry').outputs['Normal']).outputs['Value']; return g.ss(.995,.90,d)
def boxmap(g,size,off=0.): # any upright or lying face, in metres
    p=g.n('ShaderNodeSeparateXYZ',Vector=g.pos()); z=g.mul(p.outputs['Y'],-1.); nz=g.m('ABSOLUTE',g.n('ShaderNodeSeparateXYZ',Vector=g.n('ShaderNodeNewGeometry').outputs['Normal']).outputs['Z']); up=g.m('GREATER_THAN',nz,.7); u=g.add(p.outputs['X'],g.mul(z,g.add(1.,g.mul(up,-1.)))); v=g.add(p.outputs['Z'],g.mul(z,up)); c=g.n('ShaderNodeCombineXYZ'); g.link(g.add(g.mul(u,1/size[0]),off),c.inputs[0]); g.link(g.add(g.mul(v,1/size[1]),off),c.inputs[1]); return c.outputs[0]
def m_wall(t):
    g=G('wall_'+t); d=np.load(TEX+t+'.npz'); v=boxmap(g,(3.,3.2)); T=lambda n,a: g.n('ShaderNodeTexImage',{'image':img(t+n,a)},Vector=v).outputs[0]
    col=T('c',d['col']); nm=T('n',d['nor']*.5+.5); ra=g.n('ShaderNodeSeparateColor',Color=T('r',np.stack([d['rough'],d['ao'],d['ao']],-1)))
    geo=g.n('ShaderNodeNewGeometry').outputs['Normal']; s=g.n('ShaderNodeSeparateColor',Color=nm); q=g.n('ShaderNodeCombineXYZ'); g.link(g.map(s.outputs[0],0,1,-1,1),q.inputs[0]); g.link(g.map(s.outputs[1],0,1,-1,1),q.inputs[2]); N=g.n('ShaderNodeVectorMath',{'operation':'NORMALIZE'},i0=g.n('ShaderNodeVectorMath',{'operation':'ADD'},i0=geo,i1=q.outputs[0]).outputs[0]).outputs[0]
    return finish(g,col,ra.outputs[0],N,ao=ra.outputs[1])
def m_stone(name,col,col2,grain='Concrete034',rough=.80,joint=1.,wear=.5,dirt=.75,pits=.5):
    g=G(name); p=g.pos(); at=g.attr('Col'); rn=g.attr('rnd','Fac'); bn=soft(g,.012); e=edge(g,bn); n=g.noise(p,2.2,6.,.62); n2=g.noise(p,16.,6.,.65); n3=g.noise(p,90.,4.,.6); im=g.n('ShaderNodeTexImage',{'image':img(grain,file=PHOTO+f'{grain}/{grain}_Color.jpg',data=False),'projection':'BOX','projection_blend':.2},Vector=g.vscale(p,(.9,.9,.9))).outputs[0]
    c=g.mix(g.ss(.30,.70,n),col,col2); c=g.mix(.65,c,g.mix(1.,c,g.hsv(im,v=1.55,sat=.35),'MULTIPLY')); c=g.mix(g.mul(g.ss(.55,.75,n2),.22),c,g.mix(1.,c,(.62,.58,.52),'MULTIPLY')); 
    q=g.n('ShaderNodeSeparateXYZ',Vector=p); fr=g.m('ABSOLUTE',g.add(g.m('FRACT',g.add(q.outputs['X'],.5)),-.5)); jl=g.mul(g.mul(g.ss(.0045,.0015,fr),g.attr('jnt','Fac')),joint); c=g.mix(g.mul(jl,.75),c,(.05,.045,.04)); fl=g.m('FLOOR',g.add(q.outputs['X'],.5)); 
    c=g.mix(g.mul(e,wear),c,g.mix(1.,c,(1.45,1.42,1.36),'MULTIPLY')); ao=g.n('ShaderNodeAmbientOcclusion',Distance=.09); ao.samples=8; d=g.mul(g.ss(.92,.40,ao.outputs['AO']),dirt); c=g.mix(d,c,g.mix(1.,c,(.22,.19,.16),'MULTIPLY'))
    pt=g.mul(g.ss(.66,.76,g.noise(p,55.,3.,.6)),pits); h=g.add(g.add(g.mul(n2,.5),g.mul(n3,.22)),g.mul(pt,-.8)); h=g.add(h,g.mul(jl,-2.5)); N=g.bump(h,.55,.0035,bn); return finish(g,c,g.add(rough,g.mul(g.add(n2,-.5),.15)),N)
def m_wood(name,col=None,paint=True,rough=.62):
    "u runs along the grain. painted: colour of the part with peeling, else bare old oak"
    g=G(name); uv=g.n('ShaderNodeUVMap').outputs[0]; rn=g.attr('rnd','Fac'); o=g.n('ShaderNodeCombineXYZ'); g.link(g.mul(rn,7.),o.inputs[0]); g.link(g.mul(rn,13.),o.inputs[1]); v=g.n('ShaderNodeVectorMath',{'operation':'ADD'},i0=uv,i1=o.outputs[0]).outputs[0]
    im=g.n('ShaderNodeTexImage',{'image':img('Wood026',file=PHOTO+'Wood026/Wood026_Color.jpg',data=False)},Vector=g.vscale(v,(.9,1.8,1))).outputs[0]; bn=soft(g,.007); e=edge(g,bn); f=g.noise(g.vscale(v,(2.2,55.,1.)),1.,6.,.62); f2=g.noise(g.vscale(v,(1.2,16.,1.)),1.,5.,.6); n=g.noise(g.pos(),5.,6.,.62); n2=g.noise(g.pos(),38.,5.,.62); crack=g.mul(g.ss(.36,.30,f),g.ss(.40,.58,f2))
    bare=g.mix(.8,g.hsv(im,sat=.55,v=1.),(.16,.125,.095)); bare=g.mix(g.mul(f,.6),bare,g.mix(1.,bare,(.45,.42,.40),'MULTIPLY'))
    if paint:
        c=g.attr('Col'); c=g.mix(g.mul(n,.5),c,g.mix(1.,c,(.70,.68,.62),'MULTIPLY')); q=g.add(g.add(g.mul(n2,.75),g.mul(e,.20)),g.mul(g.add(n,-.5),.85)); peel=g.ss(.545,.575,q); c=g.mix(peel,c,g.mix(.5,bare,(.28,.24,.20))); h=g.add(g.mul(peel,-.6),g.mul(f,.25)); r=g.add(g.mul(peel,.25),.52)
    else:
        c=g.mix(g.ss(.25,.75,f2),g.mix(1.,bare,(.62,.52,.44),'MULTIPLY'),g.mix(1.,bare,(1.25,1.12,1.0),'MULTIPLY')); c=g.mix(g.mul(g.ss(.45,.8,n),.4),c,(.16,.145,.13)); c=g.mix(g.mul(crack,.8),c,(.012,.009,.007)); c=g.mix(g.mul(e,.35),c,g.mix(1.,c,(1.7,1.6,1.5),'MULTIPLY')); h=g.add(g.mul(f,.7),g.mul(crack,-1.8)); r=.72
    ao=g.n('ShaderNodeAmbientOcclusion',Distance=.06); ao.samples=8; c=g.mix(g.mul(g.ss(.9,.35,ao.outputs['AO']),.7),c,g.mix(1.,c,(.18,.15,.12),'MULTIPLY')); return finish(g,c,r,g.bump(h,.6,.003,bn))
def m_metal(name,col=None,rough=.55,metal=.4,rust=.5):
    g=G(name); p=g.pos(); c=g.attr('Col') if col is None else g.mix(0.,col,col); bn=soft(g,.004); e=edge(g,bn); n=g.noise(p,4.,6.,.65); n2=g.noise(p,30.,6.,.65); q=g.add(g.add(g.mul(n2,.6),g.mul(n,.6)),g.mul(e,.12)); r=g.ss(.63,.74,q); rc=g.mix(n2,(.10,.035,.014),(.26,.10,.035)); c=g.mix(g.mul(r,rust),c,rc); c=g.mix(g.mul(g.mul(e,.5),g.add(1.,g.mul(r,-1.))),c,(.30,.29,.28)); ao=g.n('ShaderNodeAmbientOcclusion',Distance=.05); ao.samples=8; c=g.mix(g.mul(g.ss(.9,.35,ao.outputs['AO']),.6),c,(.01,.008,.007)); return finish(g,c,g.add(rough,g.mul(r,.3)),g.bump(g.add(g.mul(n2,.4),g.mul(r,.4)),.4,.002,bn),metal=g.mul(metal,g.add(1.,g.mul(r,-1.))))
def m_brickr(name,pal):
    g=G(name); p=g.pos(); rn=g.attr('rnd','Fac'); c=g.ramp(rn,[(i/(len(pal)-1),hexl(q)) for i,q in enumerate(pal)]); bn=soft(g,.006); n=g.noise(p,20.,6.,.62); n3=g.noise(p,110.,3.,.6); c=g.mix(g.mul(n,.5),c,g.mix(1.,c,(.62,.60,.58),'MULTIPLY')); ao=g.n('ShaderNodeAmbientOcclusion',Distance=.05); ao.samples=8; c=g.mix(g.mul(g.ss(.9,.4,ao.outputs['AO']),.6),c,(.05,.035,.03)); return finish(g,c,.86,g.bump(g.add(n,g.mul(n3,.3)),.5,.003,bn))
def m_glass(name):
    g=G(name); p=g.pos(); n=g.noise(p,3.5,6.,.62); n2=g.noise(p,26.,5.,.6); c=g.mix(g.ss(.35,.75,n),(.030,.032,.036),(.12,.115,.105)); return finish(g,c,.12,None,glass=g.add(1.,g.mul(g.ss(.45,.85,g.add(g.mul(n,.6),g.mul(n2,.4))),-.0)))
def m_flat(name,col,rough=.5,metal=0.): g=G(name); return finish(g,hexl(col),rough,soft(g,.006),metal=metal)
def material(m):
    if m in MATS: return MATS[m]
    B0=('#46231f','#6a352c','#804436','#91513e','#a3664e'); B3=('#2c2023','#46302e','#5a3a33','#6a4437','#7a5644')
    f={'stone':lambda:m_stone('stone',hexl('#9a917f'),hexl('#b8ae9a')),'stoneG':lambda:m_stone('stoneG',hexl('#9b9587'),hexl('#bab3a3')),'stoneD':lambda:m_stone('stoneD',hexl('#5e554b'),hexl('#84776666'[:7]),dirt=.85),'stucco':lambda:m_stone('stucco',hexl('#b3a994'),hexl('#cfc6b2'),grain='Plaster002',joint=0.,pits=.2,rough=.88),'concrete':lambda:m_stone('concrete',hexl('#77746e'),hexl('#96928a'),joint=0.,pits=.9),
       'woodp':lambda:m_wood('woodp'),'oak':lambda:m_wood('oak',paint=False),'iron':lambda:m_metal('iron',hexl('#25242a')),'steelp':lambda:m_metal('steelp',None,rust=.8,metal=.1),'lead':lambda:m_metal('lead',hexl('#3c3e42'),rust=0.),'b0':lambda:m_brickr('b0',B0),'b3':lambda:m_brickr('b3',B3),'brickr':lambda:m_brickr('brickr',B0),'b0r':lambda:m_wall('b0'),'b3r':lambda:m_wall('b3'),'glass':lambda:m_glass('glass')}
    f.update(EXTRA); MATS[m]=f[m]() if m in f else m_wall(m[5:]); return MATS[m]
EXTRA={}
def put(k,copies=((0,0),)):
    L=[]
    for p in k.P:
        V,F=p['V'],p['F']; me=bpy.data.meshes.new(p['mat']); me.from_pydata(B(V).tolist(),[],F); e=V.max(0)-V.min(0); ax=int(np.argmax(e)); ot=[i for i in range(3) if i!=ax]; uv=me.uv_layers.new(name='uv'); idx=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',idx); q=np.c_[V[idx][:,ax],V[idx][:,ot[0]]+V[idx][:,ot[1]]*.7]; uv.data.foreach_set('uv',q.astype(np.float32).ravel())
        c=p['col']; r=(p['id']*.61803399)%1; r=(c*.61803399+.13)%1 if isinstance(c,(int,float)) else r; col=hexl(c) if isinstance(c,str) else (.5,.5,.5)
        for n,v in(('rnd',r),('jnt',1. if e[0]>1.4 and ax==0 else 0.),('idd',p['id']/255.)): a=me.attributes.new(n,'FLOAT','POINT'); a.data.foreach_set('value',np.full(len(V),v,np.float32))
        a=me.attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.tile(np.array([*col,1],np.float32),(len(V),1)).ravel())
        if p['smooth']: me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
        me.materials.append(material(p['mat'])); me.update()
        for dx,dy in copies: o=bpy.data.objects.new(p['mat'],me); o.location=(dx,0,dy); bpy.context.collection.objects.link(o); L.append(o)
    return L
def scene(w,h):
    s=reset(w,h,SPP); s.cycles.use_denoising=False; s.cycles.use_adaptive_sampling=False; s.cycles.max_bounces=0; s.cycles.diffuse_bounces=0; s.cycles.pixel_filter_type='BLACKMAN_HARRIS'; s.cycles.filter_width=1.5; vl=s.view_layers[0]
    for n in('alb','nor','msc','dep'): a=vl.aovs.add(); a.name=n; a.type='COLOR'
    MATS.clear(); return s
def shoot(path,x0,x1,y0,y1):
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); c.type='ORTHO'; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); c.ortho_scale=max(x1-x0,y1-y0); look_at(o,((x0+x1)/2,(y0+y1)/2,9.),((x0+x1)/2,(y0+y1)/2,0.)); s.camera=o; c.clip_end=30
    im=s.render.image_settings
    if hasattr(im,'media_type'): im.media_type='MULTI_LAYER_IMAGE'
    im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='16'; im.exr_codec='ZIP'; s.render.filepath=path; bpy.ops.render.render(write_still=True)
def read(path):
    import OpenEXR
    f=OpenEXR.File(path); ch={}
    for p in f.parts:
        for n,c in p.channels.items(): ch[n]=np.asarray(c.pixels)
    out={}
    for n in('alb','nor','msc','dep'):
        k=[c for c in ch if ('.'+n) in c or c.startswith(n)]; one=[c for c in k if ch[c].ndim==3]
        out[n]=ch[one[0]][...,:3].astype(np.float32) if one else np.stack([ch[[c for c in k if c.endswith('.'+q)][0]] for q in 'RGB'],-1).astype(np.float32)
    return out
def cell(name,k,x0,x1,y0,y1,copies):
    t=time.time(); w,h=int(round((x1-x0)*PXM)),int(round((y1-y0)*PXM)); scene(w,h); put(k,copies); f=OUT+name+'.exr'; shoot(f,x0,x1,y0,y1); d=read(f); os.remove(f); np.savez(OUT+name+'.npz',box=np.array([x0,x1,y0,y1]),**{a:b.astype(np.float16) for a,b in d.items()}); print('CELL',name,w,h,'%.1fs'%(time.time()-t),flush=True)
def look(name,k,copies,cam=((-1.6,2.6,5.6),(1.7,1.7,0)),w=900,h=720,fov=42):
    s=scene(w,h); s.cycles.use_denoising=True; s.cycles.max_bounces=5; s.cycles.diffuse_bounces=3; s.cycles.samples=40; put(k,copies); world((.30,.36,.50),(.10,.09,.08),(.42,.42,.46),1.); l=bpy.data.lights.new('sun','SUN'); l.energy=3.2; l.angle=.05; l.color=(1.,.93,.82); o=bpy.data.objects.new('sun',l); bpy.context.collection.objects.link(o); look_at(o,(-3,5,4),(0,0,0))
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); c.lens=18/math.tan(math.radians(fov)/2); look_at(o,*cam); s.camera=o; im=s.render.image_settings; im.file_format='PNG'; s.render.film_transparent=False; s.render.filepath=OUT+name+'-look.png'; bpy.ops.render.render(write_still=True); print('LOOK',name,flush=True)
if __name__=='__main__':
    for a in sys.argv[1:]:
        n=int(a[3:]) if a[:3]=='win' else int(a[4:]); k=K(True); STY[n](k,a[:3]=='win')
        if LOOK: look(a,k,[(i*3,j*3.2) for i in(-1,0,1) for j in(-1,0,1)])
        else: cell(a,k,0,3,0,3.2,[(i*3,j*3.2) for i in(-1,0,1) for j in(-1,0,1)])

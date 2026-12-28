# the storey in Blender: pictures, lamps, moon. used by prev.py (look round) and bake.py (light map)
import sys,os,math,pickle,numpy as np,bpy; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'
from mathutils import Vector,Matrix
LAY=['papA','papB','papC','papD','plast','ceil','socle','oil','tilew','parq','plank','cement','tilef','runner','rug','wood','fabric','button','metal','stone','brickh','doors','night','pics1','pics2','bits','bits2']
B=lambda p:Vector((p[0],-p[2],p[1])) # game (x right, y up, z to the viewer) -> Blender (z up)
def lin(h): h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return [v/12.92 if v<.04045 else ((v+.055)/1.055)**2.4 for v in c]
MOONC='#ff8f9c'; SKYC='#6a68c8'
def image(name,a): # float array h,w,c (row 0 = top)
    h,w=a.shape[:2]; q=np.ones((h,w,4),np.float32); q[...,:a.shape[2]]=a; im=bpy.data.images.new(name,w,h,alpha=False,float_buffer=True); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(q[::-1].ravel()); im.pack() if False else None; return im
def half(a): h,w=a.shape[:2]; return a.reshape(h//2,2,w//2,2,-1).mean((1,3))
class House:
    def __init__(s,no,sub=1,relief=True,only=None):
        bpy.ops.wm.read_factory_settings(use_empty=True); s.no=no; Z=np.load(S+f'ho/d/h{no}.npz'); s.I=pickle.load(open(S+f'ho/d/h{no}.pkl','rb')); P,N,U,C,M,I,L=[Z[k] for k in('P','N','U','C','M','I','L')]; I=I.astype(np.int32)
        if only: ids=[s.I['names'].index(r) for r in only]; I=I[np.isin(M[I[:,0],2],ids)]
        me=bpy.data.meshes.new('h'); V=np.stack([P[:,0],-P[:,2],P[:,1]],1).astype(np.float32); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); nt=len(I); me.loops.add(nt*3); me.loops.foreach_set('vertex_index',I.ravel()); me.polygons.add(nt); me.polygons.foreach_set('loop_start',np.arange(nt,dtype=np.int32)*3); me.polygons.foreach_set('loop_total',np.full(nt,3,np.int32)); me.update(calc_edges=True)
        for n,uv in(('pic',U),('lm',np.stack([L[:,0],1-L[:,1]],1))): y=me.uv_layers.new(name=n); y.data.foreach_set('uv',uv[I.ravel()].astype(np.float32).ravel())
        a=me.color_attributes.new('tint','FLOAT_COLOR','POINT'); a.data.foreach_set('color',C.astype(np.float32).ravel())
        me.normals_split_custom_set_from_vertices(np.stack([N[:,0],-N[:,2],N[:,1]],1).tolist())
        key=M[I[:,0],0]+32*(M[I[:,0],1]&7); ks=np.unique(key); s.tex={}
        for k in ks: me.materials.append(s.mat(int(k%32),int(k//32),relief))
        me.polygons.foreach_set('material_index',np.searchsorted(ks,key).astype(np.int32)); o=bpy.data.objects.new('h',me); bpy.context.scene.collection.objects.link(o); s.o=o; s.lights()
    def pic(s,l):
        if l not in s.tex:
            z=np.load(S+f'ho/tex/{LAY[l]}.npz'); f=half; c=f(z['col'].astype(np.float32)); 
            g=f(z['gloss'].astype(np.float32)[...,None]) if 'gloss' in z else np.full(c.shape[:2]+(1,),.2,np.float32); n=np.concatenate([f(z['nx'].astype(np.float32)[...,None]),f(z['ny'].astype(np.float32)[...,None])],2) if 'nx' in z else None
            gl=f(z['glow'].astype(np.float32).reshape(*z['glow'].shape[:2],-1)) if 'glow' in z else None
            s.tex[l]=(image(LAY[l]+'c',c),image(LAY[l]+'g',np.concatenate([g,g,g],2)),image(LAY[l]+'n',np.concatenate([n*.5+.5,np.sqrt(np.clip(1-(n**2).sum(2,keepdims=True),.01,1))*.5+.5],2)) if n is not None else None,gl)
        return s.tex[l]
    def mat(s,l,b,relief):
        m=bpy.data.materials.new(f'{LAY[l]}{b}'); m.use_nodes=True; t=m.node_tree; p=t.nodes.get('Principled BSDF'); N=lambda k,**q:(lambda n:([setattr(n,a,v) for a,v in q.items()],n)[1])(t.nodes.new(k)); at=N('ShaderNodeVertexColor',layer_name='tint'); p.inputs['Specular IOR Level'].default_value=.5
        if b&1: t.links.new(at.outputs['Color'],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.22 if b&4 else .7
        else:
            c,g,n,_=s.pic(l); uv=N('ShaderNodeUVMap',uv_map='pic'); i=N('ShaderNodeTexImage',image=c); t.links.new(uv.outputs[0],i.inputs[0]); x=N('ShaderNodeVectorMath',operation='MULTIPLY'); t.links.new(i.outputs[0],x.inputs[0]); t.links.new(at.outputs['Color'],x.inputs[1]); t.links.new(x.outputs[0],p.inputs['Base Color'])
            j=N('ShaderNodeTexImage',image=g); t.links.new(uv.outputs[0],j.inputs[0]); r=N('ShaderNodeMapRange'); r.inputs[1].default_value=0; r.inputs[2].default_value=1; r.inputs[3].default_value=.85 if not b&4 else .45; r.inputs[4].default_value=.22 if not b&4 else .12; t.links.new(j.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],p.inputs['Roughness'])
            if n and relief: k=N('ShaderNodeTexImage',image=n); t.links.new(uv.outputs[0],k.inputs[0]); q=N('ShaderNodeNormalMap',uv_map='pic'); q.inputs[0].default_value=.8; t.links.new(k.outputs[0],q.inputs[1]); t.links.new(q.outputs[0],p.inputs['Normal'])
        if b&2: t.links.new(at.outputs['Color'],p.inputs['Emission Color']); t.links.new(at.outputs['Alpha'],p.inputs['Emission Strength']); 
        m.use_backface_culling=False; return m
    def lights(s,k=1.):
        sc=bpy.context.scene; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(*lin(SKYC),1); bg.inputs[1].default_value=2.4*k
        d=bpy.data.lights.new('moon','SUN'); d.color=lin(MOONC); d.energy=16*k; d.angle=math.radians(1.4); o=bpy.data.objects.new('moon',d); v=B(s.I['moon']); o.rotation_euler=v.to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(o)
        for i,L in enumerate(s.I['lights']):
            if L['k']=='tube': d=bpy.data.lights.new(f'l{i}','AREA'); d.shape='RECTANGLE'; d.size=L['L']; d.size_y=.05; d.energy=L['w']*2.
            else: d=bpy.data.lights.new(f'l{i}','POINT'); d.shadow_soft_size=L['r']; d.energy=L['w']*1.8
            c=np.array(L['c']); d.color=(c/max(c.max(),1e-6)).tolist(); o=bpy.data.objects.new(f'l{i}',d); o.location=B(L['p']); sc.collection.objects.link(o)
        for i,W in enumerate(s.I['wins']): # portals make the light of the sky quiet
            d=bpy.data.lights.new(f'p{i}','AREA'); d.shape='RECTANGLE'; d.size=W['u1']-W['u0']; d.size_y=W['y1']-W['y0']; d.cycles.is_portal=True; c=((W['u0']+W['u1'])/2,(W['y0']+W['y1'])/2); p=W['p']; o=bpy.data.objects.new(f'p{i}',d); g=(p,c[1],c[0]) if W['ax']=='x' else (c[0],c[1],p); n=(-W['out'],0,0) if W['ax']=='x' else (0,0,-W['out']); o.location=B(g); o.rotation_euler=(-B(n)).to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(o)
    def cycles(s,spp,threads=0,bounces=6):
        c=bpy.context.scene; c.render.engine='CYCLES'; c.cycles.device='CPU'; c.cycles.samples=spp; c.cycles.use_adaptive_sampling=False; c.cycles.max_bounces=bounces; c.cycles.diffuse_bounces=bounces; c.cycles.glossy_bounces=2; c.cycles.sample_clamp_indirect=4; c.cycles.use_light_tree=True; c.cycles.caustics_reflective=False; c.cycles.caustics_refractive=False
        if threads: c.render.threads_mode='FIXED'; c.render.threads=threads
        return c

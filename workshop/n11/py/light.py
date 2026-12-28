# light of the sky and of the lantern on every surface: light.py model size samples -> d/<model>-light.npz
import sys,time,importlib,numpy as np,bpy,math; from mathutils import Vector; from pk import *
mod,SZ,SPP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); m=importlib.import_module(mod); s=getattr(m,mod)(); s.layout(SZ); t0=time.time(); B=lambda p:(p[0],-p[2],p[1])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def obj(name,ps):
    V=[];F=[];U=[]; b=0
    for p in ps:
        X,_,u,v=s.grid(p,p['N'],True); n,k=p['N']; V.append(X.reshape(-1,3)); i=np.arange(k)[:,None]*(n+1)+np.arange(n)[None]; q=np.stack([i,i+1,i+n+2,i+n+1],-1).reshape(-1,4); F.append(q+b); U.append(s.uv(p,u,v).reshape(-1,2)[q]); b+=X.reshape(-1,3).shape[0]
    V=np.concatenate(V); F=np.concatenate(F); U=np.concatenate(U).reshape(-1,2); me=bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co',np.stack([V[:,0],-V[:,2],V[:,1]],1).astype(np.float32).ravel()); me.loops.add(len(F)*4); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); y=me.uv_layers.new(name='a'); y.data.foreach_set('uv',np.stack([U[:,0],1-U[:,1]],1).astype(np.float32).ravel()); me.update(calc_edges=True); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
mt=bpy.data.materials.new('w'); mt.use_nodes=True; pr=mt.node_tree.nodes.get('Principled BSDF'); pr.inputs['Base Color'].default_value=(.42,.40,.38,1); pr.inputs['Specular IOR Level'].default_value=0; pr.inputs['Roughness'].default_value=1
o=obj('o',[p for p in s.P if not p['glow'] and not p['grp']]); o.data.materials.append(mt)
g=[]; 
for (a,b,c,d) in m.WALLS if hasattr(m,'WALLS') else []: g.append((a,b,c,d))
me=bpy.data.meshes.new('g'); me.from_pydata([B(q) for w in g for q in w],[],[[i*4,i*4+1,i*4+2,i*4+3] for i in range(len(g))]); gm=bpy.data.materials.new('g'); gm.use_nodes=True; gm.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(.10,.09,.09,1); me.materials.append(gm); go=bpy.data.objects.new('g',me); sc.collection.objects.link(go)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(1,1,1,1)
c=sc.cycles; sc.render.engine='CYCLES'; c.device='CPU'; c.samples=SPP; c.use_adaptive_sampling=False; c.max_bounces=5; c.diffuse_bounces=5; c.use_denoising=False; c.sample_clamp_indirect=4; b=sc.render.bake; b.use_pass_direct=True; b.use_pass_indirect=True; b.use_pass_color=False; b.margin=0; b.use_clear=True
im=bpy.data.images.new('i',SZ,SZ,alpha=True,float_buffer=True); im.colorspace_settings.name='Non-Color'; n=mt.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; mt.node_tree.nodes.active=n
bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
def bake(): bpy.ops.object.bake(type='DIFFUSE'); a=np.empty(SZ*SZ*4,np.float32); im.pixels.foreach_get(a); return a.reshape(SZ,SZ,4)[::-1,:,:3].mean(-1).copy()
bg.inputs[1].default_value=1.; sky=bake(); print('sky %.0f s'%(time.time()-t0),float(sky.max()),flush=True); bg.inputs[1].default_value=0.
for p,wt,r in m.LAMPS: d=bpy.data.lights.new('l','POINT'); d.energy=wt; d.shadow_soft_size=r; q=bpy.data.objects.new('l',d); q.location=B(p); sc.collection.objects.link(q)
lamp=bake() if m.LAMPS else np.zeros_like(sky); print('lamp %.0f s'%(time.time()-t0),float(np.percentile(lamp,99.5)),flush=True)
np.savez(S+'n11/d/%s-light.npz'%mod,sky=sky.astype(np.float16),lamp=lamp.astype(np.float16))

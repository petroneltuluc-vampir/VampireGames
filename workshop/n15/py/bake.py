# light on all surfaces of the canyon: bake.py NAME pass[,pass...] factor samples      pass: sun (does the sun reach it), sky (sky and crystals), sand (sunlight thrown back)
import sys,json,time,numpy as np,bpy,math; from mathutils import Vector
S='/tmp/claude-0/s/419743353919/scratchpad/n15/'; name,passes,FX,SPP=sys.argv[1],sys.argv[2].split(','),float(sys.argv[3]),int(sys.argv[4]); T0=time.time()
J=json.load(open(S+'bake/%s.json'%name)); raw=open(S+'bake/%s.bin'%name,'rb').read(); arr=lambda r,t:np.frombuffer(raw,t,r[1],r[0]); AW,AH=J.get('atlas',[4096,512]); W,H=int(AW*FX),int(AH*FX)
from PIL import Image
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); mean=lambda f:lin(np.asarray(Image.open(S+f).convert('RGB').resize((64,64),Image.BOX),np.float32)/255).mean((0,1)); G='/home/user/vampiregames/racing/'; mean=lambda f:lin(np.asarray(Image.open(G+f).convert('RGB').resize((64,64),Image.BOX),np.float32)/255).mean((0,1)); BASE={'rock':mean('canyon-rock.webp'),'road':mean('canyon-road.webp')/np.array([.80,.785,.765])}; print(BASE)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sun=Vector((J['sun'][0],-J['sun'][2],J['sun'][1]))
def mesh(n,V,F,uv=None,col=None):
    me=bpy.data.meshes.new(n); me.vertices.add(len(V)); me.vertices.foreach_set('co',np.stack([V[:,0],-V[:,2],V[:,1]],1).astype(np.float32).ravel()); me.loops.add(len(F)*3); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,len(F)*3,3,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    if uv is not None: me.uv_layers.new(name='a').data.foreach_set('uv',uv[F.ravel()].astype(np.float32).ravel())
    if col is not None: a=me.color_attributes.new('c','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([col,np.ones((len(col),1))],1).astype(np.float32).ravel())
    me.update(); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); return o
im=bpy.data.images.new('i',W,H,alpha=True,float_buffer=True); im.colorspace_settings.name='Non-Color'
def surface(name,flat):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); out=nt.nodes.new('ShaderNodeOutputMaterial'); d=nt.nodes.new('ShaderNodeBsdfDiffuse'); nt.links.new(d.outputs[0],out.inputs[0]); a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='c'; nt.links.new(a.outputs[0],d.inputs[0])
    if flat: c=nt.nodes.new('ShaderNodeCombineXYZ'); [setattr(c.inputs[i],'default_value',sun[i]) for i in range(3)]; nt.links.new(c.outputs[0],d.inputs['Normal'])
    t=nt.nodes.new('ShaderNodeTexImage'); t.image=im; nt.nodes.active=t; return m
VV=[];FF=[];UU=[];CC=[];b=0
for q in J['sheets']:
    P=arr(q['P'],np.float32).reshape(-1,3); C=arr(q['C'],np.float32).reshape(-1,3); F=arr(q['I'],np.int32).reshape(-1,3); VV.append(P); FF.append(F+b); UU.append(arr(q['L'],np.float32).reshape(-1,2)); c_=(C/170)**2.2*BASE[q['kind']]; g_=c_.mean(1,keepdims=True); CC.append(np.clip((g_+(c_-g_)*.62)*(1.5 if q['kind']=='rock' else 1.12),0,.8)); b+=len(P)
o=mesh('all',np.concatenate(VV),np.concatenate(FF),np.concatenate(UU),np.concatenate(CC)); mt=surface('m',False); mf=surface('f',True); o.data.materials.append(mt)
o.cycles.shadow_terminator_geometry_offset=.12
# crystals: they give a little light of their own
cv=[];cf=[];k=0; rng=np.random.default_rng(3); hue=[]
for x,y,z,s,yaw,tilt,h in J['crystals']:
    for c in range(5):
        a=yaw+c*1.3; t=tilt+(.45 if c else 0); d=np.array([math.sin(a)*math.sin(t),math.cos(t),math.cos(a)*math.sin(t)]); u=np.cross(d,[.3,.2,.9]); u/=np.linalg.norm(u); w=np.cross(d,u); r=.17*s; L=s*(1 if not c else .65); p=np.array([x,y,z]); cv+=[p+u*r,p-u*r*.5+w*r*.87,p-u*r*.5-w*r*.87,p+d*L]; cf+=[[k,k+1,k+3],[k+1,k+2,k+3],[k+2,k,k+3]]; hue+=[h]*4; k+=4
hc=np.array([[.42,.10,1.],[.05,.25,1.],[1.,.36,.05]])[np.array(hue,int)]; co=mesh('crystals',np.array(cv),np.array(cf),None,hc)
cm=bpy.data.materials.new('c'); cm.use_nodes=True; nt=cm.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='c'; nt.links.new(a.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],nt.nodes.new('ShaderNodeOutputMaterial').inputs[0]); e.inputs[1].default_value=2.2; co.data.materials.append(cm)
# sky: deeper blue above, pale at the horizon
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0]); cr=rp.color_ramp; cr.elements[0].position=.0; cr.elements[0].color=(.78,.88,.98,1); cr.elements[1].position=.75; cr.elements[1].color=(.36,.62,.98,1)
sl=bpy.data.lights.new('sun','SUN'); sl.color=(1,.90,.72); so=bpy.data.objects.new('sun',sl); so.rotation_euler=sun.to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(so)
c=sc.cycles; sc.render.engine='CYCLES'; c.device='CPU'; c.samples=SPP; c.use_adaptive_sampling=False; c.use_denoising=False; c.sample_clamp_indirect=3; c.pixel_filter_type='BOX'; bk=sc.render.bake; bk.use_pass_color=False; bk.margin=3; bk.use_clear=True
bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
def bake(direct,indirect): bk.use_pass_direct=direct; bk.use_pass_indirect=indirect; bpy.ops.object.bake(type='DIFFUSE'); a=np.empty(W*H*4,np.float32); im.pixels.foreach_get(a); return a.reshape(H,W,4)[:,:,:3].copy()
for p in passes:
    if p=='sun': o.data.materials[0]=mf; sl.angle=0; sl.energy=math.pi; bg.inputs[1].default_value=0; e.inputs[1].default_value=0; co.hide_render=True; c.max_bounces=0; r=bake(True,False)[:,:,0:1]; o.data.materials[0]=mt; co.hide_render=False
    if p=='sky': sl.energy=0; bg.inputs[1].default_value=1.; e.inputs[1].default_value=2.2; c.max_bounces=5; c.diffuse_bounces=5; r=bake(True,True)
    if p=='sand': sl.angle=.0093; sl.energy=math.pi; bg.inputs[1].default_value=0; e.inputs[1].default_value=0; c.max_bounces=5; c.diffuse_bounces=5; r=bake(False,True)
    if p=='normal': bpy.ops.object.bake(type='NORMAL',normal_space='OBJECT'); a=np.empty(W*H*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(H,W,4)[:,:,:3]*2-1; r=(a@np.array(sun,np.float32))[:,:,None]
    np.save(S+'bake/%s-%s.npy'%(name,p),r.astype(np.float16)); print(p,r.shape,'mean',r.mean((0,1)).round(3),'max',r.max().round(2),'%.0f s'%(time.time()-T0),flush=True)

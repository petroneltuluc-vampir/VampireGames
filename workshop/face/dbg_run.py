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
for s,k in (('L',1),('R',-1)): move(f'Bip01 {s}InnerEyebrow',(-.0012*k,-.0006,-.0042)); move(f'Bip01 {s}OuterEyebrow',(0,0,.0022)); move(f'Bip01 {s}EyeBlinkTop',(0,0,-.0012))
move('Bip01 MMiddleEyebrow',(0,0,-.002))
dg=bpy.context.evaluated_depsgraph_get(); ev=ob.evaluated_get(dg).to_mesh(); pos=np.array([ob.matrix_world@v.co for v in ev.vertices])
uvl=np.array([d.uv for d in me.uv_layers.active.data]); me.calc_loop_triangles()
tri=np.array([t.vertices for t in me.loop_triangles]); tl=np.array([t.loops for t in me.loop_triangles]); tm=np.array([t.material_index for t in me.loop_triangles]); names=[m.name for m in me.materials]; iH=[i for i,n in enumerate(names) if 'head' in n][0]; iO=[i for i,n in enumerate(names) if 'opacity' in n][0]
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
    H*=1-blob(.5+k*.066,.284,.036,.021,.9)*np.array([.30,.50,.46]); H*=1-blob(.5+k*.055,.302,.03,.014,1)*np.array([.10,.22,.16]); H*=1-blob(.5+k*.125,.385,.032,.06,1)*np.array([.24,.28,.22])
lip=blob(.5,.403,.046,.0145,.35); H=H*(1-lip*.6)+lum*np.array([.95,.46,.46])*lip*.6

print('H',H.shape,np.isnan(H).sum(),H[int(.33*n),n//2],raw[int(.33*n),n//2],isskin[int(.33*n),n//2],H.dtype)
a=np.clip(H,0,1); im=bpy.data.images.new('x',n,n); q=np.ones((n,n,4),np.float32); q[...,:3]=a; im.pixels.foreach_set(q[::-1].ravel()); im.filepath_raw=OUT; im.file_format='PNG'; im.save()
gi={g.index:g.name for g in ob.vertex_groups}
for nm in ('Bip01 LEye','Bip01 REye'):
    ix=ob.vertex_groups[nm].index; vs=[v.index for v in me.vertices if any(g.group==ix and g.weight>.9 for g in v.groups)]; print(nm,len(vs),rest[vs].min(0).round(4),rest[vs].max(0).round(4))

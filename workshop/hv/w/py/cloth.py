# clothes: the skin of the body, a little further out and a little too big, falls into folds by itself (simulation of Blender)
from fit import *
from lib import *
def subdivide(V,F,A=None,n=1):
    "Catmull-Clark by Blender; A: values per point that go along (columns)"
    me=bpy.data.meshes.new('t'); F=np.asarray(F,np.int32); me.vertices.add(len(V)); me.vertices.foreach_set('co',np.asarray(V,np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,F.shape[1],dtype=np.int32)); me.update(calc_edges=True)
    if A is not None:
        A=np.asarray(A,float); A=A[:,None] if A.ndim==1 else A
        for i in range(A.shape[1]): a=me.attributes.new('a%d'%i,'FLOAT','POINT'); a.data.foreach_set('value',A[:,i].astype(np.float32))
    o=bpy.data.objects.new('t',me); bpy.context.collection.objects.link(o); m=o.modifiers.new('s','SUBSURF'); m.levels=n; m.render_levels=n; dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); r=e.to_mesh(); P=np.empty(len(r.vertices)*3,np.float32); r.vertices.foreach_get('co',P); G_=np.empty(len(r.loops),np.int32); r.loops.foreach_get('vertex_index',G_); out=[P.reshape(-1,3).astype(float),G_.reshape(-1,4).astype(int)]
    if A is not None:
        B_=np.empty((len(P)//3,A.shape[1]),np.float32)
        for i in range(A.shape[1]): t=np.empty(len(P)//3,np.float32); r.attributes['a%d'%i].data.foreach_get('value',t); B_[:,i]=t
        out.append(B_)
    e.to_mesh_clear(); bpy.data.objects.remove(o); bpy.data.meshes.remove(me); return out
def vnormals(V,F):
    n=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,-1]]-V[F[:,1]]); N=np.zeros_like(V)
    for i in range(F.shape[1]): np.add.at(N,F[:,i],n)
    return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
class Areas:
    "where a point is on the body: along the arm (0 shoulder, 1 elbow, 2 wrist, 3 finger tips), arm or trunk, height"
    def __init__(s,b): s.J=b.J; s.tip=b.J['L_Hand']+b.RR['L_Hand'][:,0]*1.9
    def arm(s,P):
        q=np.array(P,float); q[:,0]=np.abs(q[:,0]); a,b,c,d=s.J['L_UpperArm'],s.J['L_Forearm'],s.J['L_Hand'],s.tip; f=lambda p0,p1:((q-p0)@(p1-p0))/((p1-p0)@(p1-p0)); t1,t2,t3=f(a,b),f(b,c),f(c,d); return np.where(t1<1,t1,np.where(t2<1,1+np.maximum(t2,0),2+np.maximum(t3,0)))
    def armness(s,P): q=np.abs(P[:,0]); return q-(s.J['L_UpperArm'][0]-.25+np.maximum(0,s.J['L_UpperArm'][1]-1.3-P[:,1])*.55)
def region(V,F,A,keep):
    "faces whose value is above 0 at every corner; the border is moved onto the line where the value is 0"
    k=keep>0; fk=k[F].sum(1)>=3 if F.shape[1]==4 else k[F].all(1); F=F[fk]; u=np.unique(F); r=np.full(len(V),-1); r[u]=np.arange(len(u)); return u,r[F]
def snap(V,F,val,it=3):
    "border points slide to val = 0"
    e=np.concatenate([F[:,[i,(i+1)%F.shape[1]]] for i in range(F.shape[1])]); q=np.sort(e,1); u,c=np.unique(q,axis=0,return_counts=True); b=np.unique(u[c==1]); V=V.copy(); N=vnormals(V,F)
    for _ in range(it):
        x=val(V[b]); h=.02; g=np.stack([(val(V[b]+np.eye(3)[i]*h)-x)/h for i in range(3)],1); g-=N[b]*(g*N[b]).sum(1,keepdims=True); st=x[:,None]*g/((g*g).sum(1,keepdims=True)+1e-3); l=np.linalg.norm(st,axis=1,keepdims=True); st*=np.minimum(1,.12/(l+1e-9)); V[b]-=st
    return V,b
def simulate(V,F,colliders,pin=None,grow=.06,growmap=None,frames=45,quality=5,mass=.25,bend=.4,tension=12.,comp=12.,shear=8.,gap=.004,fric=8.,grav=1.,selfc=False,air=1.,pressure=0.,goal=1.,vis=None):
    "V,F in workshop units; back come the points after the fall"
    s=bpy.context.scene; s.gravity=(0,0,-9.81*grav); k=.1
    def mk(n,V,F): V=B(np.asarray(V))*k; me=bpy.data.meshes.new(n); F=np.asarray(F,np.int32); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,F.shape[1],dtype=np.int32)); me.update(calc_edges=True); o=bpy.data.objects.new(n,me); bpy.context.collection.objects.link(o); return o
    C=[]
    for i,(cv,cf) in enumerate(colliders): c=mk('col%d'%i,cv,cf); c.modifiers.new('c','COLLISION'); c.collision.thickness_outer=gap; c.collision.thickness_inner=.02; c.collision.cloth_friction=fric; c.collision.use_culling=True; C.append(c)
    o=mk('cloth',V,F); m=o.modifiers.new('c','CLOTH'); q=m.settings; q.quality=quality; q.mass=mass; q.air_damping=air; q.tension_stiffness=tension; q.compression_stiffness=comp; q.shear_stiffness=shear; q.bending_stiffness=bend; q.tension_damping=q.compression_damping=6.; q.shear_damping=5.; q.bending_damping=.5; q.time_scale=1.; m.collision_settings.use_collision=True; m.collision_settings.distance_min=gap; m.collision_settings.collision_quality=3; m.collision_settings.use_self_collision=selfc; m.collision_settings.self_distance_min=.004; m.collision_settings.impulse_clamp=0.
    if growmap is None: q.shrink_min=-grow
    else: g=o.vertex_groups.new(name='grow'); [g.add([int(i)],float(w),'REPLACE') for i,w in enumerate(growmap) if w>1e-3]; q.vertex_group_shrink='grow'; q.shrink_min=0.; q.shrink_max=-grow
    if pin is not None:
        g=o.vertex_groups.new(name='pin'); [g.add([int(i)],float(w),'REPLACE') for i,w in enumerate(pin) if w>1e-3]; q.vertex_group_mass='pin'; q.pin_stiffness=goal
    m.point_cache.frame_start=1; m.point_cache.frame_end=frames; s.frame_start=1; s.frame_end=frames
    for f in range(1,frames+1): s.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); r=e.to_mesh(); P=np.empty(len(r.vertices)*3,np.float32); r.vertices.foreach_get('co',P); P=P.reshape(-1,3)/k; P=np.stack([P[:,0],P[:,2],-P[:,1]],1).astype(float); e.to_mesh_clear()
    for x in [o]+C: d=x.data; bpy.data.objects.remove(x); bpy.data.meshes.remove(d)
    s.frame_set(1); return P

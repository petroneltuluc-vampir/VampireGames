# the cape falls and swings by itself while he walks, stops and turns (cloth of Blender, in metres) -> film/d/cape.npy (frame, point, xyz) in the room of the film
import sys,os,time,math; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; sys.path[0:0]=[S+'film/py']
import bpy,numpy as np; from actor import *; import motion as mo; from scipy.spatial import cKDTree; from scipy.ndimage import gaussian_filter1d
PRE=int(os.environ.get('PRE','44')); END=int(os.environ.get('N',mo.N)); Q=int(os.environ.get('QU','7')); k=.1; t0=time.time()
class Num(Actor): # only the numbers of the figure
    def __init__(s):
        X=pickle.load(open(S+'film/d/rig.pkl','rb')); s.X=X; s.BN=X['BN']; s.BI={n:i for i,n in enumerate(s.BN)}; s.par=X['parent']; s.J={**X['RB'],**X['J']}
A=Num(); X=A.X; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.fps=24; sc.gravity=(0,0,-9.81); fr=np.arange(-PRE,END+1); T=[mo.body(A,f/mo.FPS) for f in fr]; C=X['cape']; parts=[('cape',C['V'],C['F'],C['W']),('low',X['low'][0],X['low'][1],X['low'][2]),('skl',X['skl']['V'],X['skl']['F'],X['skl']['W']),('skr',X['skr']['V'],X['skr']['F'],X['skr']['W'])]; ob={}; TR={}
for n,V,F,W in parts:
    P=np.array([B(A.skin(V,W,t)) for t in T],np.float32)*k; TR[n]=P; f=S+'film/d/%s.pc2'%n
    with open(f,'wb') as h: h.write(b'POINTCACHE2\0'); np.array([1,len(V)],np.int32).tofile(h); np.array([0,1],np.float32).tofile(h); np.array([len(T)],np.int32).tofile(h); P.tofile(h)
    me=bpy.data.meshes.new(n); F=np.asarray(F,np.int32); me.vertices.add(len(V)); me.vertices.foreach_set('co',P[0].ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,F.shape[1],dtype=np.int32)); me.update(calc_edges=True); o=bpy.data.objects.new(n,me); bpy.context.collection.objects.link(o); m=o.modifiers.new('mc','MESH_CACHE'); m.cache_format='PC2'; m.filepath=f; m.frame_start=1; m.interpolation='LINEAR'; m.deform_mode='OVERWRITE'; ob[n]=o
    if n!='cape': o.modifiers.new('c','COLLISION'); q=o.collision; q.thickness_outer=.006; q.thickness_inner=.03; q.cloth_friction=float(os.environ.get('FR','0')); q.use_culling=True
print('baked %.1f'%(time.time()-t0),flush=True)
o=ob['cape']; t=C['t']; u=C['u']; pin=np.clip(1-ss(.0,.10,t),0,1); g=o.vertex_groups.new(name='pin'); [g.add([int(i)],float(w),'REPLACE') for i,w in enumerate(pin) if w>1e-3]
m=o.modifiers.new('c','CLOTH'); q=m.settings; q.quality=Q; q.mass=float(os.environ.get('MASS','.32')); q.air_damping=float(os.environ.get('AIR','1.1')); q.tension_stiffness=18.; q.compression_stiffness=14.; q.shear_stiffness=7.; q.bending_stiffness=.55; q.tension_damping=q.compression_damping=7.; q.shear_damping=5.; q.bending_damping=.6; q.vertex_group_mass='pin'; q.pin_stiffness=6.; q.use_dynamic_mesh=False; c=m.collision_settings; c.use_collision=True; c.distance_min=.006; c.collision_quality=4; c.use_self_collision=False; c.friction=float(os.environ.get('FR2','0')); c.damping=0.
n=len(T); m.point_cache.frame_start=1; m.point_cache.frame_end=n; sc.frame_start=1; sc.frame_end=n; R=np.zeros((n,len(C['V']),3),np.float32)
for f in range(1,n+1):
    sc.frame_set(f); e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); r=e.to_mesh(); P=np.empty(len(r.vertices)*3,np.float32); r.vertices.foreach_get('co',P); R[f-1]=P.reshape(-1,3)/k; e.to_mesh_clear()
    if f%60==0: print('frame',f,'%.1f'%(time.time()-t0),flush=True)
R=np.stack([R[...,0],R[...,2],-R[...,1]],-1); z=np.array([mo.Z0-float(mo.dist(a/mo.FPS)) for a in fr]); Rl=R.copy(); Rl[...,2]-=z[:,None]; Rl=gaussian_filter1d(Rl,.8,axis=0,mode='nearest')
# never inside the coat
F=C['F']; low=TR['low']; Fl=X['low'][1]; fix=0; i_=np.arange(C['nu']*C['nv']).reshape(C['nv'],C['nu'])
for j in range(PRE,n):
    P=Rl[j].astype(float); V=low[j]/k; V=np.stack([V[:,0],V[:,2],-V[:,1]],-1).astype(float); V[:,2]-=z[j]; N=vnormals(V,np.asarray(Fl)); K=cKDTree(V)
    for _ in range(3): d,i=K.query(P); h=((P-V[i])*N[i]).sum(1); p=np.where((d<1.0)&(h>-.9),np.clip(.09-h,0,.3),0)*(t>.03); P+=N[i]*p[:,None]; fix=max(fix,p.max())
    q=P.reshape(C['nv'],C['nu'],3); s_=q.copy(); s_[1:-1,1:-1]=(q[1:-1,1:-1]*4+q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:])/8; Rl[j]=s_.reshape(-1,3)
Rl[...,2]+=z[:,None]; np.save(S+'film/d/cape.npy',Rl[PRE:].astype(np.float32)); a=Rl[PRE:]; print('done %.1f s'%(time.time()-t0),a.shape,'pushed out at most %.2f'%fix); 
v=np.linalg.norm(np.diff(a-np.array([0,0,1.])*z[PRE:,None,None],axis=0),axis=-1).max(1); print('fastest point per frame',v[::20].round(2))

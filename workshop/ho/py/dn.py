# dn.py no : makes the light map quiet (Open Image Denoise of Blender, guided by the direction of the surfaces) and fills the gaps -> d/ld<no>.npy (float16, h,w,3)
import sys,os,numpy as np,bpy,time; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; no=int(sys.argv[1]); D=S+'ho/d/'; t0=time.time()
from scipy.ndimage import distance_transform_edt
a=np.load(D+f'lm{no}.npy'); H,W=a.shape[:2]; Z=np.load(D+f'h{no}.npz'); L=Z['L'].astype(np.float64)*W; N=Z['N']; I=Z['I']
# direction of the surface at every point of the map (drawn triangle by triangle)
import cv2
nm=np.zeros((H,W,3),np.float32); fn=N[I].mean(1); fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-9; T=np.round((L[I]-.5)*16).astype(np.int32)
for t,n in zip(T,fn): cv2.fillConvexPoly(nm,t.reshape(-1,1,2),n.tolist(),lineType=cv2.LINE_8,shift=4)
ok=a[...,3]>.5; _,(iy,ix)=distance_transform_edt(~ok,return_indices=True); c=a[iy,ix,:3]; n=nm[iy,ix]
c=np.minimum(c,60.)
def img(name,x): q=np.ones((H,W,4),np.float32); q[...,:3]=x; i=bpy.data.images.new(name,W,H,alpha=False,float_buffer=True); i.colorspace_settings.name='Non-Color'; i.pixels.foreach_set(q[::-1].ravel()); i.update(); return i
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=1; s.render.resolution_x=W; s.render.resolution_y=H; s.render.resolution_percentage=100; s.render.use_compositing=True; s.render.compositor_device='CPU'
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(cam); s.camera=cam
g=bpy.data.node_groups.new('q','CompositorNodeTree'); s.compositing_node_group=g; g.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); o=g.nodes.new('NodeGroupOutput'); d=g.nodes.new('CompositorNodeDenoise'); i=g.nodes.new('CompositorNodeImage'); i.image=img('c',c); j=g.nodes.new('CompositorNodeImage'); j.image=img('n',n); k=g.nodes.new('CompositorNodeImage'); k.image=img('a',np.ones_like(c)*.8)
g.links.new(i.outputs[0],d.inputs['Image']); g.links.new(j.outputs[0],d.inputs['Normal']); g.links.new(k.outputs[0],d.inputs['Albedo']); g.links.new(d.outputs[0],o.inputs[0])
f=D+f'_dn{no}'; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='32'; s.render.image_settings.color_mode='RGB'; s.render.filepath=f; bpy.ops.render.render(write_still=True); e=bpy.data.images.load(f+'.exr'); q=np.empty(W*H*4,np.float32); e.pixels.foreach_get(q); q=q.reshape(H,W,4)[::-1,:,:3]; os.remove(f+'.exr')
print('before/after',c.mean(),q.mean(),'%.0fs'%(time.time()-t0)); np.save(D+f'ld{no}.npy',np.maximum(q,0).astype(np.float16))
from PIL import Image; v=lambda x:(np.clip((x*1.2)/(1+x*1.2),0,1)**(1/2.2)*255).astype(np.uint8); Image.fromarray(np.concatenate([v(c),v(q)],1)).resize((2048,1024)).save(S+f'ho/s/lm{no}.png')

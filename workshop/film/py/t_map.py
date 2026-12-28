# the bare head from the front and the side with a grid, to place folds and lines
import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py'); sys.path.append('/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/py')
import bpy,numpy as np; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; bpy.ops.wm.open_mainfile(filepath=S+'film/d/rig.blend'); from lib import area,world,look_at,B
sk=[o for o in bpy.data.objects if o.name.startswith('skin')][0]; n=len(sk.data.vertices); P=np.zeros(n*3,np.float32); sk.data.attributes['P0'].data.foreach_get('vector',P); P=P.reshape(-1,3); print('verts',n,'quads',len(sk.data.polygons),P.min(0),P.max(0),[a.name for a in sk.data.attributes],[m.type for m in sk.modifiers],[u.name for u in sk.data.uv_layers])
for o in list(bpy.data.objects):
    if o is not sk: bpy.data.objects.remove(o)
sk.data.vertices.foreach_set('co',B(P).astype(np.float32).ravel()); sk.data.update(); s=bpy.context.scene; s.render.resolution_x=s.render.resolution_y=700; s.cycles.samples=12; s.render.threads_mode='FIXED'; s.render.threads=2; s.render.film_transparent=False
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); s.camera=o; c.type='ORTHO'; c.ortho_scale=2.6; world(k=3.); area((-4,11,6),(0,8,.5),3.,260); area((4,9,6),(0,8,.5),3.,90)
from PIL import Image,ImageDraw; im=[]
for k,(p,t) in enumerate((((0,8.1,20),(0,8.1,0)),((20,8.1,.5),(0,8.1,.5)))):
    look_at(o,np.array(p,float),np.array(t,float)); f=S+'film/f/_m%d.png'%k; s.render.filepath=f; bpy.ops.render.render(write_still=True); a=Image.open(f).convert('RGB').resize((1000,1000)); d=ImageDraw.Draw(a)
    for i in range(-13,14):
        x=500+i*.1/2.6*1000; d.line([(x,0),(x,1000)],fill=(0,160,255) if i%5==0 else (90,90,90)); y=500-(i*.1)/2.6*1000; d.line([(0,y),(1000,y)],fill=(0,160,255) if (round((8.1+i*.1)*10))%5==0 else (90,90,90)); d.text((2,y-10),'%.1f'%(8.1+i*.1),fill=(255,255,0)); d.text((x+2,2),'%.1f'%(i*.1 if k==0 else .5-i*.1),fill=(255,255,0))
    im.append(a)
w=Image.new('RGB',(2000,1000)); w.paste(im[0],(0,0)); w.paste(im[1],(1000,0)); w.save(S+'film/s/map.png')

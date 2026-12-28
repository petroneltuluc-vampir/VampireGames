# looks at the faces: t_face.py out.png size samples yawHead yawCam 'dict' 'dict' ...
import sys,time; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py'); sys.path.insert(1,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/py')
import bpy; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; bpy.ops.wm.open_mainfile(filepath=S+'film/d/rig.blend')
from actor import *; from lib import area,world,look_at; import lib
t=time.time(); A=Actor(); print('actor %.1f'%(time.time()-t)); s=bpy.context.scene; sz=int(sys.argv[2]); s.render.resolution_x=sz; s.render.resolution_y=sz; s.cycles.samples=int(sys.argv[3]); s.render.film_transparent=False; s.render.use_persistent_data=True; s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('TH','4'))
yh,yc=math.radians(float(sys.argv[4])),math.radians(float(sys.argv[5])); im=[]
for o in list(bpy.data.objects):
    if o.type in('LIGHT','CAMERA'): bpy.data.objects.remove(o)
from PIL import Image
c=np.array([0,16.45,.6]); H=float(os.environ.get('H','3.9')); cd=np.array([math.sin(yc),0,math.cos(yc)]); rt=np.array([math.cos(yc),0,-math.sin(yc)]); up=np.array([0,1.,0]); P=lambda x,y,z:c+rt*x+up*y+cd*z
cam=bpy.data.cameras.new('cam'); co=bpy.data.objects.new('cam',cam); bpy.context.collection.objects.link(co); cam.sensor_fit='VERTICAL'; cam.sensor_height=24; cam.lens=24*22/H; look_at(co,P(0,.1,22),c+up*.1); cam.clip_end=900; s.camera=co
area(P(-4.5,2.2,5.),c,2.2,560,(1.,.72,.42)); area(P(5.4,1.8,-4.6),c,1.8,1500,(1.,.16,.10),size_y=6.); area(P(-5.2,2.6,-4.8),c,1.8,700,(.30,.45,1.),size_y=5.); area(P(3.5,-3.5,6.),c,4.,90,(1.,.5,.25)); world(k=1.)
for i,q in enumerate(sys.argv[6:]):
    f=eval('dict(%s)'%q); t=time.time(); hy=f.pop('hy',yh); hp=f.pop('hp',0.); T=A.fk({'Spine1':ry(hy*.08),'Spine2':ry(hy*.12),'Neck':ry(hy*.34)@rx(hp*.4),'Head':ry(hy*.46)@rx(hp*.6)}); g=f.pop('gaze',1); out=A.pose(T,f,gaze=P(0,.0,22) if g else None); t1=time.time(); A.apply(out); t2=time.time(); s.render.filepath=S+'film/f/_t%d.png'%i; s.render.image_settings.color_depth='8'; bpy.ops.render.render(write_still=True); print('pose %.2f apply %.2f render %.1f'%(t1-t,t2-t1,time.time()-t2),flush=True); im.append(Image.open(s.render.filepath).convert('RGB'))
n=len(im); k=min(n,4); o=Image.new('RGB',(sz*k,sz*((n+k-1)//k))); [o.paste(a,((i%k)*sz,(i//k)*sz)) for i,a in enumerate(im)]; o.save(sys.argv[1])

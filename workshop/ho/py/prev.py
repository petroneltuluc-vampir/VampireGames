# prev.py no out.png "x,z,look x,look z[,eye,look y]" ...   -> one picture with all views
import sys; from bl import *; from PIL import Image; no=int(sys.argv[1]); out=sys.argv[2]; V=[[float(q) for q in a.split(',')] for a in sys.argv[3:]]; W,H=int(os.environ.get('W',720)),int(os.environ.get('HH',405)); h=House(no); c=h.cycles(int(os.environ.get('N',24)),int(os.environ.get('T',2)),5); c.cycles.use_denoising=True; c.view_settings.view_transform='AgX'; c.view_settings.exposure=float(os.environ.get('EX',.6)); c.render.resolution_x=W; c.render.resolution_y=H; c.render.image_settings.file_format='PNG'; cam=bpy.data.cameras.new('c'); cam.angle=math.radians(74); o=bpy.data.objects.new('c',cam); c.collection.objects.link(o); c.camera=o; T=[]
for i,v in enumerate(V):
    e=v[4] if len(v)>4 else 2.05; ly=v[5] if len(v)>5 else 1.25; a=B((v[0],e,v[1])); b=B((v[2],ly,v[3])); o.location=a; o.rotation_euler=(a-b).to_track_quat('Z','Y').to_euler(); cam.clip_start=.05; c.render.filepath=S+f'ho/s/_{os.getpid()}.png'; bpy.ops.render.render(write_still=True); T.append(Image.open(c.render.filepath).convert('RGB').copy()); os.remove(c.render.filepath)
n=2 if len(T)>1 else 1; im=Image.new('RGB',(W*n,H*((len(T)+n-1)//n)))
for i,t in enumerate(T): im.paste(t,(W*(i%n),H*(i//n)))
im.save(out)

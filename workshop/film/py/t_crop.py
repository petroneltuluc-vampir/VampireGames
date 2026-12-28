# t_crop.py out.png size samples x0 x1 y0 y1 frame...: only a part of the picture (shares from the lower left), enlarged
import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py')
from scene import *
from PIL import Image
s=Scene(threads=4); s.fast(); n=int(sys.argv[2]); s.size(n,None,int(sys.argv[3])); r=s.sc.render; bx=[float(x) for x in sys.argv[4:8]]; im=[]
for i,f in enumerate(sys.argv[8:]):
    t=int(f)/mo.FPS; s.at(t); r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=bx; g=S+'film/f/_c%d.png'%i; s.png(g); a=Image.open(g).convert('RGB'); k=700/a.size[0]; im.append(a.resize((700,int(a.size[1]*k)),Image.LANCZOS))
c=3; h=im[0].size[1]; o=Image.new('RGB',(700*min(c,len(im)),h*((len(im)+c-1)//c))); [o.paste(a,(i%c*700,i//c*h)) for i,a in enumerate(im)]; o.save(sys.argv[1])

import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py')
from scene import *
s=Scene(threads=4); s.size(int(sys.argv[2]),None,int(sys.argv[3])); from PIL import Image; im=[]
for i,t in enumerate(sys.argv[4:]): s.at(float(t)); f=S+'film/f/_b%d.png'%i; s.png(f,float(os.environ.get('EXP','0'))); im.append(Image.open(f).convert('RGB'))
z=im[0].width; o=Image.new('RGB',(z*len(im),z)); [o.paste(a,(i*z,0)) for i,a in enumerate(im)]; o.save(sys.argv[1])

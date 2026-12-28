import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py')
from scene import *
from PIL import Image
s=Scene(threads=4); s.fast(); n=int(sys.argv[2]); s.size(n,None,int(sys.argv[3])); im=[]
for i,t in enumerate(sys.argv[4:]): s.at(float(t)); f=S+'film/f/_a%d.png'%i; s.png(f); im.append(Image.open(f).convert('RGB'))
c=int(os.environ.get('COLS','4')); o=Image.new('RGB',(n*min(c,len(im)),n*((len(im)+c-1)//c))); [o.paste(a,(i%c*n,i//c*n)) for i,a in enumerate(im)]; o.save(sys.argv[1])

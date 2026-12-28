import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py')
from scene import *
fig=int(sys.argv[2]); s=Scene(fig=bool(fig),threads=int(os.environ.get('TH','2'))); s.size(int(sys.argv[3]),None,int(sys.argv[4])); from PIL import Image; im=[]
for i,t in enumerate(sys.argv[5:]): t0=time.time(); s.at(float(t)); print('set %.1f'%(time.time()-t0)); f=S+'film/f/_s%d.png'%i; s.png(f,float(os.environ.get('EXP','0'))); im.append(Image.open(f).convert('RGB'))
n=len(im); k=min(n,4); z=im[0].width; o=Image.new('RGB',(z*k,z*((n+k-1)//k))); [o.paste(a,((i%k)*z,(i//k)*z)) for i,a in enumerate(im)]; o.save(sys.argv[1])

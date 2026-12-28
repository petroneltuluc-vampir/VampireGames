import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py')
from scene import *
s=Scene(fig=True,threads=4); t=6.8; s.at(t); s.size(560,None,16)
from PIL import Image; im=[]
def shot(n,**k):
    p,g,f=mo.cam(t); h=s.pts['skin'][s.A.sk['V'][:,1]>16].mean(0) if 'skin' in s.pts else None; look_at(s.cam,p,h+np.array([0,.3,0])); s.cam.data.angle=math.radians(15); f=S+'film/f/_d%s.png'%n; s.png(f); im.append(Image.open(f).convert('RGB'))
shot('a')
for n,o in s.A.ob.items():
    if s.A.R[n]['name'] in('hair','beard','silver2'): o.hide_render=True
shot('b')
for n,o in s.A.ob.items():
    if s.A.R[n]['name'] in('hair','beard','silver2'): o.hide_render=False
shot('c')
w=Image.new('RGB',(560*3,560)); [w.paste(a,(560*i,0)) for i,a in enumerate(im)]; w.save(S+'film/s/dbg2.png')

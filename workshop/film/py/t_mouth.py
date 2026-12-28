import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py')
from scene import *
from PIL import Image
print('wall'); s=Scene(threads=4); print('wall points',len(s.A.wall)); s.size(720,None,10); c=s.sc.cycles; c.max_bounces=4; c.diffuse_bounces=1; c.glossy_bounces=2; c.transmission_bounces=3; c.transparent_max_bounces=8; c.use_fast_gi=True; c.fast_gi_method='REPLACE'; c.ao_bounces_render=1; s.sc.world.light_settings.distance=30; r=s.sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x=.18; r.border_max_x=.78; r.border_min_y=.18; r.border_max_y=.78
s.fast(); T=[float(a) for a in sys.argv[2:]]; im=[]
for nude in(1,0):
    for o in s.fig:
        if o.name.startswith(('beard','silver2')): o.hide_render=bool(nude)
    for i,t in enumerate(T): s.at(t); print(t,'push %.3f'%s.A.push); f=S+'film/f/_m%d%d.png'%(nude,i); s.png(f); im.append(Image.open(f).convert('RGB'))
w,h=im[0].size; n=len(T); o=Image.new('RGB',(w*n,h*2)); [o.paste(a,(i%n*w,i//n*h)) for i,a in enumerate(im)]; o.save(sys.argv[1])

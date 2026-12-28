import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py')
from scene import *
s=Scene(threads=4); s.size(720,None,10); c=s.sc.cycles
c.max_bounces=4; c.diffuse_bounces=1; c.glossy_bounces=2; c.transmission_bounces=3; c.transparent_max_bounces=8; c.use_fast_gi=True; c.fast_gi_method='REPLACE'; c.ao_bounces_render=1; s.sc.world.light_settings.distance=30
def run(n): f=S+'film/f/_w_%s.png'%n; s.png(f)
s.at(10.2); run('warm'); run('base')
s.sc.cycles_curves.shape='RIBBONS'; run('ribbon')
c.use_light_tree=False; run('notree'); c.use_light_tree=True
c.sample_clamp_indirect=2.
for o in s.lamps:
    if (abs(-o.location[1]-mo.ZS)>70): o.hide_render=True
run('fewlamps')
for o in s.fig: o.hide_render=True
run('church')

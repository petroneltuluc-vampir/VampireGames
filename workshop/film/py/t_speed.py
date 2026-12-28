import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py')
from scene import *
s=Scene(threads=4); s.size(720,None,16); c=s.sc.cycles; print('curves',s.sc.cycles_curves.shape,s.sc.cycles_curves.subdivisions,'denoiser',c.denoiser,c.denoising_input_passes,c.denoising_prefilter,'step',c.adaptive_min_samples)
def st(mb,d,g,t,tr): c.max_bounces=mb; c.diffuse_bounces=d; c.glossy_bounces=g; c.transmission_bounces=t; c.transparent_max_bounces=tr
def run(n): f=S+'film/f/_v_%s.png'%n; s.png(f)
s.at(10.2); run('warm'); 
A_=s.A
run('a'); st(4,1,2,3,8); run('b'); st(3,1,1,2,6); run('c'); c.samples=10; run('d'); st(4,1,2,3,8); c.use_fast_gi=True; c.fast_gi_method='REPLACE'; c.ao_bounces_render=1; s.sc.world.light_settings.distance=30; run('e'); c.use_fast_gi=False
# naked face: which part is the red patch at the corner of the mouth
for o in s.fig:
    if o.name.startswith(('beard','silver2')): o.hide_render=True
c.samples=12; run('nude')

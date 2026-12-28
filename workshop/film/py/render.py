# render.py out_dir size samples first last step [threads] [passes 0/1]: pictures of the film, those already there are left alone
import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py')
from scene import *
out,size,spp,a,b,st=sys.argv[1],*[int(x) for x in sys.argv[2:7]]; th=int(sys.argv[7]) if len(sys.argv)>7 else 2; PS=int(sys.argv[8]) if len(sys.argv)>8 else 0; os.makedirs(out,exist_ok=True); s=Scene(threads=th); s.fast(); s.size(size,None,spp)
if PS: s.passes()
for f in range(a,b,st):
    p=out+'/%04d.png'%f
    if os.path.exists(p): continue
    s.at(f/mo.FPS); s.full(p,all_=f%2==0) if PS else s.png(p)

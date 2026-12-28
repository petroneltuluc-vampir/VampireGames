import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py')
from scene import *
s=Scene(threads=2); s.fast(); s.size(1400,None,6); r=s.sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x=.30; r.border_max_x=.72; r.border_min_y=0; r.border_max_y=.34; s.at(7.58); s.png(S+'film/s/spot.png')
# which object is it: one ray through the middle of the spot
import mathutils
dg=bpy.context.evaluated_depsgraph_get(); M=s.cam.matrix_world; k=math.tan(s.cam.data.angle/2)
for u,v in((.4375,.066),(.44,.05),(.432,.075),(.45,.06),(.50,.05)):
    d=M.to_3x3()@mathutils.Vector(((u*2-1)*k,(v*2-1)*k,-1)); ok,p,n,i,o,_=s.sc.ray_cast(dg,M.translation,d.normalized()); print((u,v),o.name if ok else None,[round(x,2) for x in p])

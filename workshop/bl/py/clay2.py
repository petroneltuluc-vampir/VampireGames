import sys; sys.path.insert(0,'.')
from human import *; import faces
out=sys.argv[1]; names=sys.argv[2:]
for n in names:
    f,k=n.split(':'); reset(250,312,14,threads=2); b=faces.capra_body(int(k)) if f=='capra' else Body(getattr(faces,f)(int(k))); b.grid(); s=Portrait(b,make_pose(yaw=-.25 if f not in('nyx','capra') else .25))
    g=G('clay'); m=g.out(g.pbr(base=g.attr('Col'),rough=.45,sss=.3,radius=(1,.35,.2),sssscale=.08)); s.skin(m,rgb('6e4636') if f!='capra' else rgb('5c2f70'),socket=.2); s.eyes(rgb('b86a28') if f!='capra' else rgb('e08a10')); lights(np.array([0,8.,.5]),flip=f in('nyx','capra')); camera([0,8.05,.6],3.3); render(out+'_%s%s.png'%(f,k))

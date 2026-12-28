# clay pictures of base heads: cl3.py OUT who:k[:yaw] ...
import sys; sys.path.insert(0,'.')
from human import *; import faces
from PIL import Image
out=sys.argv[1]; ims=[]
for n in sys.argv[2:]:
    q=n.split(':'); f,k=q[0],int(q[1]); yw=float(q[2]) if len(q)>2 else -.25; reset(270,360,14,threads=int(os.environ.get('TH','2'))); b=faces.moon_body(f,k) if f in('falx','marea') else faces.star_body(f,k) if f in('rigel','vega') else Body(getattr(faces,f)(k)); up=getattr(b,'up',0); b.grid(hi=(3.4,10.6,2.8)); s=Portrait(b,make_pose(yaw=yw,y0=6.0,y1=7.5+up))
    g=G('clay'); m=g.out(g.pbr(base=g.attr('Col'),rough=.42,sss=.25,radius=(1,.5,.4),sssscale=.07)); s.skin(m,rgb('a8a4b0') if f in('falx','marea') else rgb('c4c8d2'),socket=.3,socketcol=(.12,.14,.3),flush=0.); s.eyes(rgb('3a7cff'),glow=.6); lights(np.array([0,8.+up,.5]),flip=yw>0); camera([0,8.0+up*.75,.6],3.6); render(out+'_t.png')
    im=Image.open(out+'_t.png').convert('RGBA'); bg=Image.new('RGBA',im.size,'#241a30'); bg.alpha_composite(im); ims.append(bg.convert('RGB'))
o=Image.new('RGB',(270*len(ims),360))
for i,m in enumerate(ims): o.paste(m,(270*i,0))
o.save(out)

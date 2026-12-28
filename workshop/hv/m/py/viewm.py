# looks at a light copy of a machine: viewm.py who [views az,el,dist..] -> ../tmp/<who>-low.png
import sys; sys.path.insert(0,'.')
from vscene import *
import importlib
from PIL import Image
who=sys.argv[1]; mod=importlib.import_module('v_'+who); L=dict(sym=True); L.update(mod.LOW); VW=sys.argv[2:] or ['38,12','90,6','152,20','10,45']; ims=[]
z=np.load(B0+'out/%s.low.npz'%who); GR=list(z['groups'])
for k,v in enumerate(VW):
    a=[float(x) for x in v.split(',')]; start(560,10,ar=1.3); g=G('t'); t=g.n('ShaderNodeTexImage',Vector=g.n('ShaderNodeUVMap',{'uv_map':'uv'}).outputs[0]); t.image=bpy.data.images.load(B0+'out/%s-c.png'%who); ms=g.n('ShaderNodeTexImage',Vector=g.n('ShaderNodeUVMap',{'uv_map':'uv'}).outputs[0]); ms.image=bpy.data.images.load(B0+'out/%s-m.png'%who); ms.image.colorspace_settings.name='Non-Color'; r=g.n('ShaderNodeSeparateColor',Color=ms.outputs[0]).outputs[0]
    m=g.out(g.n('ShaderNodeAddShader',i0=g.n('ShaderNodeEmission',Color=t.outputs[0],Strength=.35).outputs[0],i1=g.pbr(base=t.outputs[0],rough=g.add(.6,g.mul(r,-.35)),metal=r)).outputs[0]); m.use_backface_culling=True
    for q in GR:
        P=z['P'+q][z['V'+q]]; F=z['F'+q]; U=z['U'+q]
        for sx,dz in (getattr(mod,'COPIES',{}).get(q) or [(1,0),(-1,0)]): Q=P*np.array([sx,1,1])+np.array([0,0,dz]); f=F if sx>0 else F[:,::-1]; o=mesh('p',Q,f,m,uv=U[f.ravel()]); o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool))
    env(refl=.7); c=mod.CAM; lights(c=c['target'],az=a[0]); cam(az=a[0],el=a[1],dist=c['dist']*(a[2] if len(a)>2 else 1.),fov=c['fov'],target=tuple(a[3:6]) if len(a)>5 else c['target']); fl=B0+'tmp/_v%d.png'%k; render(fl,bloom=0.); im=Image.open(fl).convert('RGBA'); b=Image.new('RGBA',im.size,(46,40,96,255)); b.alpha_composite(im); ims.append(b.convert('RGB'))
w,h=ims[0].size; o=Image.new('RGB',(w*2,h*((len(ims)+1)//2)))
for i,m in enumerate(ims): o.paste(m,(i%2*w,i//2*h))
o.save(B0+'tmp/%s-low.png'%who)

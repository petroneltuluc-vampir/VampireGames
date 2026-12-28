from vscene import *
CAM=dict(az=38,el=24,dist=9.4,fov=30,target=(0,.10,.45))
def mats(): return vmats.standard(bone=vmats.shell,skin2=lambda:vmats.web('skin2'),gem=vmats.blackglass,horn=lambda:vmats.horn(rough=.22),glow=lambda:vmats.glow('glow',5.,.25),hot=lambda:vmats.glow('glowhot',9.,.45))
def plight(p,e,col,r=.05): l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); bpy.context.collection.objects.link(o); o.location=B(p); return o
def build(view='main'):
    P=parts('needle',M=mats()); az={'back':152,'rear':155,'left':-90,'jet':60}.get(view,float(view[1:].split(',')[0]) if view[0]=='c' else CAM['az']); env(refl=.8); lights(az=az)
    L=[l for l in bpy.context.scene.objects if l.type=='LIGHT']; noglare(P['gem'],keep=[l.name for l in L[-3:]])
    for p,e in(((0,.10,-1.95),7),((.47,.26,-.82),1.6),((-.47,.26,-.82),1.6)): plight(p,e,(.72,1.,.18))
    return dict(bloom=.6)
VIEWS=dict(back=dict(az=180-30,el=24,target=(0,.1,-.4),dist=11,fov=24),nose=dict(az=40,el=26,fov=13,target=(.05,.12,.9)),mid=dict(az=52,el=34,fov=13,target=(.15,.2,-.35)),rear=dict(az=160,el=18,fov=12,target=(0,.15,-1.4)),top=dict(az=0.01,el=89,fov=36,target=(0,0,.6)))
LOW=dict(tris=5200,groups=['0','1'],share=[.72,.28],hard=58,mir=dict(gem=.75))

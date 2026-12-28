from vscene import *
CAM=dict(az=34,el=31,dist=8.6,fov=30,target=(0,.10,-.2))
def mats(): return vmats.standard(paint=lambda:vmats.paint('paint',wear=.85,flake=0.,coat=.45,rough=.42,metalfl=.0,under=(.13,.085,.050),dirt=1.),trim=vmats.bronze,glow=lambda:vmats.glow('glow',3.2,.12),hot=lambda:vmats.glow('glowhot',6.,.55))
def plight(p,e,col,r=.05): l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); bpy.context.collection.objects.link(o); o.location=B(p); return o
def build(view='main'):
    parts('shoe',M=mats()); az={'back':152,'rear':155,'left':-90,'jet':60}.get(view,float(view[1:].split(',')[0]) if view[0]=='c' else CAM['az']); env(refl=.95); lights(az=az)
    for p,e in(((0,.02,1.02),2.2),((.60,.05,.62),1.6),((-.60,.05,.62),1.6),((0,-.35,.42),5.)): plight(p,e,(1.,.62,.22),.08)
    return dict(bloom=.6)
VIEWS=dict(back=dict(az=180-30,el=26,target=(0,.1,-.4),dist=11,fov=24),nose=dict(az=36,el=24,fov=12,target=(.35,.05,1.35)),mid=dict(az=40,el=42,fov=12,target=(0,.2,.45)),rear=dict(az=155,el=22,fov=13,target=(.3,.0,-1.0)),top=dict(az=0.01,el=89,fov=30,target=(0,0,-.3)))
LOW=dict(tris=5400,groups=['0','1'],share=[.80,.20],hard=48,tint=('trim',),mir=dict(trim=.42,steel=.55,brass=.8))

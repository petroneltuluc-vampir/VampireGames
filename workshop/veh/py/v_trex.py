from vscene import *
CAM=dict(az=42,el=12,dist=7.6,fov=30,target=(0,.2,.3))
def plight(p,e,col,r=.05): l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); bpy.context.collection.objects.link(o); o.location=B(p); return o
def build(view='main'):
    parts('trex'); az={'back':152,'rear':155,'left':-90,'jet':60}.get(view,42); env(refl=.7); lights(az=az); 
    for p,e in(((0,.50,.55),14),((0,.45,1.1),7),((0,-.02,1.98),5),((.28,.45,.1),5),((-.28,.45,.1),5)): plight(p,e,(.12,1.,.30))
    return dict(bloom=.7)
LOW=dict(tris=5000,groups=['0','1'],share=[.78,.22],hard=55)

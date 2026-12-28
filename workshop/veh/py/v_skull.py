from vscene import *
CAM=dict(az=30,el=9,dist=6.5,fov=30,target=(0,.3,.2))
def plight(p,e,col,r=.05): l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); bpy.context.collection.objects.link(o); o.location=B(p); return o
def build(view='main'):
    M=vmats.standard(hot=lambda:vmats.glow('glowhot',1.8,.0),horn=lambda:vmats.horn(rough=.46)); parts('skull',M=M); az={'back':150,'rear':155,'left':-90,'jet':60}.get(view,float(view[1:].split(',')[0]) if view[0]=='c' else 30); el=CAM['el']
    flame('mouth',[(0,.16,1.05),(0,.02,1.55),(0,-.14,2.05),(0,-.13,2.70)],[.07,.13,.20,.16],az,el,seed=2,sheets=4,k=6.)
    for sd in(1,-1): flame('eye%d'%sd,[(sd*.31,.48,.55),(sd*.38,.58,.46),(sd*.44,.72,.30),(sd*.47,.80,.05)],[.050,.066,.050,.03],az,el,seed=4+sd,sheets=2,k=6.)
    env(refl=.7); lights(az=az)
    for p,e in(((0,.34,.72),16),((0,.26,1.25),12),((0,.10,1.62),9),((.20,.48,.42),5),((-.20,.48,.42),5)): plight(p,e,(1.,.33,.05))
    return dict(bloom=.75)
VIEWS=dict(nose=dict(az=40,el=12,fov=12,target=(.05,.3,1.2)),mid=dict(az=60,el=28,fov=13,target=(.15,.4,-.2)))
LOW=dict(tris=5800,groups=['0','1'],share=[.80,.20],hard=55)

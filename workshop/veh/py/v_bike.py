from vscene import *
CAM=dict(az=40,el=17,dist=8.2,fov=30,target=(.02,.16,.20))
def build(view='main'):
    parts('bike',skip=('glass',)); pane('glass',(0,.300,.60),(.262,.500,.715),lambda P:(P[:,2]>.965-.10*(P[:,1]-.4))&(P[:,1]<.800)&(P[:,1]>.30),vmats.glass(alpha=.16,tint=(.72,.88,1.)))
    az={'back':152,'rear':155,'left':-90,'jet':60}.get(view,40); env(refl=.8); lights(az=az); return dict(bloom=.5)
LOW=dict(tris=4200)

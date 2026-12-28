from vscene import *
CAM=dict(az=38,el=20,dist=7.8,fov=30,target=(0,.15,.1))
def mats(): return vmats.standard(paint=lambda:vmats.chitin(),eye=lambda:vmats.gemeye())
def wings():
    from vwing import wing
    for sd in(1,-1): wing('w1%d'%sd,sd,(.26,.30,-.46),(1.95,.74,-1.02),lead=.20,trail=.52,bend=.10,seed=3)
def build(view='main'):
    parts('insect',M=mats()); wings(); az={'back':152,'rear':155,'left':-90,'jet':60}.get(view,38); env(refl=.9); lights(az=az); return dict(bloom=.6)
LOW=dict(tris=5200)
VIEWS=dict(nose=dict(az=35,el=16,fov=10,target=(.12,.12,1.75)),mid=dict(az=60,el=30,fov=13,target=(.15,.3,-.2)))

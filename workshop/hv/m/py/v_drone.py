from vscene import *
CAM=dict(az=36,el=20,dist=5.6,fov=27,target=(0,-.04,.02))
def mats(): return vmats.standard(paint=lambda:vmats.paint(wear=.8,rough=.36,metalfl=.15,coat=.6,dirt=.6),trim=lambda:vmats.paint('trim',wear=.7,rough=.34,metalfl=.1,coat=.6,dirt=.6,flake=0.),gem=vmats.wet,glow=lambda:vmats.glow('glow',5.,.1))
def build(view='main'):
    M=mats(); parts('drone',M=M); az={'back':152,'rear':155,'below':36}.get(view,36); env(refl=.8); lights(c=(0,.1,0),az=az); return dict(bloom=.5)
VIEWS=dict(back=dict(az=150,el=26),below=dict(az=30,el=-16),nose=dict(az=26,el=4,fov=13,target=(0,-.06,.2)),top=dict(az=0,el=80))
LOW=dict(tris=2300,groups=['0','1'],share=[.86,.14],hard=50,close=.012,least=.04,cage=.03,reach=.16)
COPIES={'1':[(-1,-1.44),(1,-1.44),(-1,0),(1,0)]}

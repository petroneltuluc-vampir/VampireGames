from vscene import *
CAM=dict(az=38,el=12,dist=7.2,fov=30,target=(0,1.15,.2))
def mats(): return vmats.standard(paint=lambda:vmats.paint(wear=.8,rough=.38,metalfl=.15),trim=lambda:vmats.paint('trim',wear=.6,rough=.30,metalfl=.1),gem=lambda:vmats.glow('gem',.6),glow=lambda:vmats.glow('glow',5.,.1))
def build(view='main'):
    M=mats(); parts('dog',M=M); az={'back':152,'rear':155,'left':-90}.get(view,38); env(refl=.7); lights(c=(0,1.1,0),az=az); return dict(bloom=.6)
VIEWS=dict(back=dict(az=152,el=20,target=(0,1.15,0),dist=9,fov=26),side=dict(az=90,el=5,fov=27),front=dict(az=0,el=6,fov=22),nose=dict(az=38,el=10,fov=13,target=(.02,1.95,1.25)),leg=dict(az=62,el=6,fov=13,target=(.4,.62,.55)),top=dict(az=20,el=62,fov=24))
LOW=dict(tris=2300,groups=['0','1','2','3'],share=[.34,.28,.20,.18],hard=50,close=.016,least=.05,cage=.045,reach=.25)
COPIES={'2':[(1,0),(-1,0),(1,-1.32),(-1,-1.32)],'3':[(1,0),(-1,0),(1,-1.32),(-1,-1.32)]}

from vscene import *
CAM=dict(az=38,el=9,dist=7.8,fov=30,target=(0,1.12,.25))
def mats(): return vmats.standard(paint=lambda:vmats.paint(wear=1.35,rough=.46,metalfl=.30,coat=.35,dirt=1.),trim=lambda:vmats.paint('trim',wear=1.1,rough=.45,metalfl=.0,coat=.3,dirt=1.,flake=0.),glow=lambda:vmats.glow('glow',5.,.1),hot=lambda:vmats.glow('glowhot',5.,.2))
def build(view='main'):
    M=mats(); parts('watch',M=M); az={'back':152,'rear':155,'left':-90}.get(view,38); env(refl=.7); lights(c=(0,1.1,0),az=az); return dict(bloom=.6)
VIEWS=dict(back=dict(az=152,el=24,target=(0,1.15,0),dist=9,fov=27),side=dict(az=90,el=5,fov=30),front=dict(az=0,el=6,fov=22),nose=dict(az=38,el=8,fov=17,target=(.02,1.72,1.2)),leg=dict(az=62,el=6,fov=13,target=(.4,.62,.55)),top=dict(az=20,el=62,fov=24))
LOW=dict(tris=2900,groups=['0','1','2','3'],share=[.36,.28,.18,.18],hard=50,close=.022,least=.08,cage=.05,reach=.28)
COPIES={'2':[(1,0),(-1,0),(1,-1.32),(-1,-1.32)],'3':[(1,0),(-1,0),(1,-1.32),(-1,-1.32)]}

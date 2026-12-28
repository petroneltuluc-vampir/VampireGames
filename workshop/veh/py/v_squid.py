from vscene import *
CAM=dict(roll=0,az=46,el=30,dist=5.6,fov=30,target=(0,.2,-.25))
def mats(): return vmats.standard(skin=vmats.squidskin,skin2=lambda:vmats.wet('skin2',.24),gem=vmats.bottle)
def build(view='main'):
    parts('squid',M=mats(),skip=('eye',))
    for sd in(1,-1): eye((sd*.262,.130,-.935),.182,(sd*(.262+.93*4),.130+.10*4,-.935+.36*4),(1.,.50,.03),iris_r=.88,pupil=.36,sclera=(.85,.78,.66),limbal=.84,glow=.8,vein=.25,seed=5+sd,inner=(1.3,.95,.25),dark=(.20,.05,.01))
    az={'back':150,'rear':155,'left':-90,'jet':60}.get(view,float(view[1:].split(',')[0]) if view[0]=='c' else 46); env(refl=.9); lights(az=az); return dict(bloom=.5)
VIEWS=dict(nose=dict(az=75,el=12,fov=11,target=(.15,.1,-1.0)),mid=dict(az=60,el=30,fov=13,target=(.15,.3,.1)))
LOW=dict(tris=6000,groups=['0','1','2','3'],share=[.52,.10,.17,.21],hard=60)

def lowmats(): M=mats(); M['eye']=lambda:vmats.painteye('eye',(.262,.130,-.935),(.93,.10,.36),ir=.86,pupil=(.36,.36),iris=(1.,.42,.03),inner=(1.,.80,.22),white=(.80,.72,.60)); return M

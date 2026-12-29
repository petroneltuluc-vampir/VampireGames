from vscene import *
CAM=dict(az=44,el=32,dist=15.,roll=-8,fov=24,target=(0,.05,.7))
def mats(): return vmats.standard(paint=lambda:vmats.paint('paint',wear=1.1,flake=.0,coat=.10,rough=.56,metalfl=.0,dirt=1.15),skin=lambda:vmats.paint('skin',wear=.45,flake=.05,coat=.10,rough=.48,metalfl=.35),glass=lambda:vmats.glass(alpha=.22,tint=(.50,.86,.66)),glow=lambda:vmats.glow('glow',6.,.25),hot=lambda:vmats.glow('glowhot',12.,.40))
W1,W2,W3,W4=(.108,.292,1.430),(.148,.585,.985),(.216,.562,.715),(.262,.356,.775)
def sheet(name,Q,mat,n=9):
    "a flat pane between four corners"
    a,b=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,n),indexing='ij'); Q=np.array(Q,float); P=(Q[0]*((1-a)*(1-b))[...,None]+Q[1]*((1-a)*b)[...,None]+Q[2]*(a*b)[...,None]+Q[3]*(a*(1-b))[...,None]).reshape(-1,3); i=np.arange(n*n).reshape(n,n); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); return mesh(name,P,F,mat)
def build(view='main'):
    parts('heavy',M=mats()); gl=mats()['glass'](); r=lambda q:(-q[0],q[1],q[2]); [sheet('pane%d'%i,Q,gl) for i,Q in enumerate(((W1,W2,r(W2),r(W1)),(W1,W2,W3,W4),(r(W1),r(W2),r(W3),r(W4))))]; az={'back':152,'rear':155,'left':-90,'jet':60}.get(view,float(view[1:].split(',')[0]) if view[0]=='c' else CAM['az']); env(refl=.8); lights(az=az,c=(0,.2,.7),s=1.25); return dict(bloom=.55)
VIEWS=dict(back=dict(az=180-30,el=26,target=(0,.0,.4),dist=15,fov=24),nose=dict(az=46,el=22,fov=10,target=(.3,.05,2.6)),mid=dict(az=46,el=34,fov=9,target=(.15,.20,.6)),rear=dict(az=150,el=24,fov=10,target=(.1,.0,-1.7)),top=dict(az=90.01,el=89,fov=30,target=(0,0,.7)),flat=dict(az=90,el=3,fov=30,target=(0,.1,.7)))
LOW=dict(tris=5600,groups=[''],hard=38,mir=dict(steel=.5))

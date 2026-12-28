from vscene import *
CAM=dict(az=42,el=25,dist=9.0,fov=30,target=(0,.05,.1))
def mats(): return vmats.standard(paint=lambda:vmats.paint('paint',wear=1.35,flake=.0,coat=.10,rough=.56,metalfl=.0,dirt=1.15),skin=lambda:vmats.paint('skin',wear=1.2,flake=.05,coat=.10,rough=.48,metalfl=.35),glass=lambda:vmats.glass(alpha=.22,tint=(.50,.86,.66)),glow=lambda:vmats.glow('glow',6.,.25),hot=lambda:vmats.glow('glowhot',12.,.40))
W1,W2,W3,W4=(.130,.355,1.205),(.158,.655,.905),(.222,.625,.690),(.262,.375,.760)
def sheet(name,Q,mat,n=9):
    "a flat pane between four corners"
    a,b=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,n),indexing='ij'); Q=np.array(Q,float); P=(Q[0]*((1-a)*(1-b))[...,None]+Q[1]*((1-a)*b)[...,None]+Q[2]*(a*b)[...,None]+Q[3]*(a*(1-b))[...,None]).reshape(-1,3); i=np.arange(n*n).reshape(n,n); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); return mesh(name,P,F,mat)
def build(view='main'):
    parts('heavy',M=mats()); gl=mats()['glass'](); r=lambda q:(-q[0],q[1],q[2]); [sheet('pane%d'%i,Q,gl) for i,Q in enumerate(((W1,W2,r(W2),r(W1)),(W1,W2,W3,W4),(r(W1),r(W2),r(W3),r(W4))))]; az={'back':152,'rear':155,'left':-90,'jet':60}.get(view,float(view[1:].split(',')[0]) if view[0]=='c' else CAM['az']); env(refl=.8); lights(az=az); return dict(bloom=.55)
VIEWS=dict(back=dict(az=180-30,el=26,target=(0,.0,-.4),dist=11,fov=24),nose=dict(az=38,el=20,fov=12,target=(.3,.05,1.2)),mid=dict(az=46,el=34,fov=12,target=(.15,.25,.35)),rear=dict(az=155,el=22,fov=13,target=(.2,.0,-1.1)),top=dict(az=0.01,el=89,fov=32,target=(0,0,.1)))
LOW=dict(tris=5600,groups=[''],hard=38,mir=dict(steel=.5))

from vscene import *
CAM=dict(az=62,el=12,dist=7.5,fov=30,target=(0,.36,0),roll=-7)
def shape(n=(360,720)):
    "a perfect egg on its side, the round end behind"
    t=np.linspace(0,math.pi,n[0]); y=-np.cos(t); r=np.sin(t)*np.where(y>0,1-.16*y*y,1.)*.92; z=y*np.where(y>0,1.56,1.18); a=np.linspace(0,2*math.pi,n[1],endpoint=False); P=np.stack([r[:,None]*np.cos(a),r[:,None]*np.sin(a)+.36,np.repeat(z[:,None]-.10,n[1],1)],-1); i=np.arange(n[0]*n[1]).reshape(n); j=np.roll(i,-1,1); F=np.stack([i[:-1],i[1:],j[1:],j[:-1]],-1).reshape(-1,4); return P.reshape(-1,3),F
def build(view='main'):
    P,F=shape(); mesh('egg',P,F,vmats.mirror('mirror')); az={'back':150,'rear':155,'left':-90}.get(view,float(view[1:].split(',')[0]) if view[0]=='c' else CAM['az']); env(refl=1.,pano='silver.npy'); return dict(bloom=.35)

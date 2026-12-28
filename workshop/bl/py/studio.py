from lib import *
def lights(c,k=1.,key=(1.,.93,.84),rimL=(.25,.55,1.),rimR=(1.,.22,.25),flip=False,fill=(.55,.65,1.),kf=1.,kr=1.,ks=1.,kred=1.):
    "c: middle of the head. The same light for all characters: warm key, cool fill, blue and red from behind"
    s=-1 if flip else 1; c=np.asarray(c,float); P=lambda x,y,z:c+np.array([x*s,y,z])
    area(P(-6.4,4.8,5.6),c+np.array([0,-.3,0]),2.6,1150*k*ks,key)
    area(P(6.5,.5,6.5),c+np.array([0,-.6,0]),6.,85*k*kf,fill)
    area(P(-5.5,2.2,-4.8),c+np.array([0,-.6,0]),1.8,1500*k*kr,rimL,size_y=5.)
    area(P(5.6,2.0,-4.6),c+np.array([0,-.6,0]),1.8,1900*k*kr*kred,rimR,size_y=5.)
    area(P(.6,7.5,-2.4),c,2.6,420*k*kr,(.85,.9,1.))
    area(P(.8,-6.5,5.),c+np.array([0,-.5,0]),5.,70*k*kf,(1.,.62,.5))
    area(P(-2.5,-1.5,9.),c+np.array([0,-1.5,0]),2.2,70*k,(1.,.95,.9),size_y=6.,vis_diffuse=False); area(P(5.5,2.5,8.),c+np.array([0,-1.5,0]),1.2,70*k,(.8,.88,1.),size_y=6.,vis_diffuse=False)
    area(P(-1.7,1.9,10.),c,.8,55*k,(1.,1.,1.),vis_diffuse=False)
    world(k=1.3)

# the surroundings of the silver egg: a photo studio, only greys. silver3.py turn [variant]
import numpy as np,sys; from PIL import Image; from scipy.ndimage import gaussian_filter
B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/out/'; H,W=1024,2048
v,u=np.meshgrid((np.arange(H)+.5)/H,(np.arange(W)+.5)/W,indexing='ij'); el=((.5-v)*180).astype(np.float32); az=((u-.5)*360).astype(np.float32); ss=lambda p,q,t:(lambda x:x*x*(3-2*x))(np.clip((t-p)/(q-p),0,1))
t=float(sys.argv[1]) if len(sys.argv)>1 else 0.; var=sys.argv[2] if len(sys.argv)>2 else 'a'
P=dict(d=([-90,-62,-38,-18,-7,-1.5,2,8,18,32,50,70,90],[.26,.60,.62,.30,.10,.035,.06,.20,.44,.82,1.45,2.0,1.7]),
       e=([-90,-62,-40,-22,-10,-3,3,10,20,32,48,68,90],[.20,.52,.70,.44,.17,.07,.09,.26,.55,1.0,1.7,2.3,1.9]),
       a=([-90,-62,-38,-18,-7,-1.5,2,8,18,32,50,70,90],[.34,.50,.46,.27,.13,.07,.10,.24,.42,.62,.86,1.05,1.10]),
       b=([-90,-62,-38,-18,-7,-1.5,2,8,18,32,50,70,90],[.22,.42,.52,.36,.16,.05,.55,.62,.56,.60,.82,1.05,1.10]),
       c=([-90,-62,-38,-18,-7,-1.5,2,8,18,32,50,70,90],[.30,.46,.50,.40,.28,.20,.24,.36,.50,.66,.84,1.0,1.05]))[var]
o=np.interp(el,*P).astype(np.float32); o=o*(1+.10*np.cos(np.radians(az-t+30))*np.cos(np.radians(el)))
def lamp(az0,el0,w,h,e,soft=.08,tilt=0.,hole=0.):
    d=((az-az0+180)%360-180)*np.cos(np.radians(np.clip(el,-80,80))); y=el-el0; c,s=np.cos(np.radians(tilt)),np.sin(np.radians(tilt)); X,Y=np.abs(d*c+y*s)/w,np.abs(-d*s+y*c)/h; q=np.maximum(X,Y); return (ss(1,1-soft,q)*e).astype(np.float32)
def flag(az0,el0,w,h,k,soft=.5,tilt=0.): # a black board, for a dark line on the metal
    global o
    o=o*(1-k*np.minimum(lamp(az0,el0,w,h,1.,soft,tilt),1))
flag(t+96,20,9,46,.45,.9,10); flag(t-96,10,10,60,.60,.8); flag(t+180,12,70,16,.55,.8)
o=o+lamp(t-38,46,24,11,3.4,.10,-8)+lamp(t+58,30,4.2,30,1.9,.25,7)+lamp(t+10,-46,38,7,.55,.7)
k=ss(-20,20,el)[...,None]; o=o[...,None]*(np.array([1.02,1.,.965],np.float32)*(1-k)+np.array([.985,1.,1.045],np.float32)*k)
np.save(B+'silver.npy',np.concatenate([o,np.ones((H,W,1),np.float32)],-1).astype(np.float32)[::-1]); Image.fromarray((np.clip(o,0,1)**(1/2.2)*255).astype(np.uint8)).resize((1024,512)).save(B+'silver-look.png')

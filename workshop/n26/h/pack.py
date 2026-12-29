# six grey pictures in one file for the game: pack.py NAME OUT.webp quality     tiles (half pictures, measured from the middle): sun near | sun far / sky | glow / leather | cover
import sys, numpy as np, bpy, cv2; from PIL import Image; from scipy.ndimage import gaussian_filter, map_coordinates
import os; HERE=os.path.dirname(os.path.abspath(__file__)); N,OUT,Q=sys.argv[1],sys.argv[2],int(sys.argv[3]); AX,AY,MX,MY=2.22,1.14,2.44,1.36; KS,KA,KG=.50,.30,1.0
def rd(n): i=bpy.data.images.load(f'{HERE}/{N}-{n}.exr'); i.colorspace_settings.name='Non-Color'; w,h=i.size; a=np.empty(w*h*4,np.float32); i.pixels.foreach_get(a); return a.reshape(h,w,4)[::-1]
sky,sun,glow,lin=[rd(n) for n in ('sky','sun','glow','lin')]; H,W=sky.shape[:2]; h2=W//2; al=np.clip(sky[...,3],0,1); f=lambda a:a[...,:3].mean(-1)
s0=np.load(f'{HERE}/{N}-s.npy'); y,x=np.meshgrid(np.linspace(AY,-AY,H),np.linspace(-AX,AX,W),indexing='ij'); s=map_coordinates(s0,[(y+MY)/(2*MY)*(s0.shape[0]-1),(x+MX)/(2*MX)*(s0.shape[1]-1)],order=1,mode='nearest')
sym=lambda a:(a+a[:,::-1])/2; sky_=sym(f(sky)); al=sym(al); glow_=sym(f(glow)); lin_=sym(np.clip(f(lin)/np.maximum(lin[...,3],.02),0,1)); sun_=f(sun); ss=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
# ---- the glass: darker at the rim, a light patch in the upper corners, fine scratches and dust that show against the sun
In=(s<.004); op=1-al; ax=np.abs(x); q=np.minimum(s,0); tint=(.30*np.exp(q/.045)*ss(-.1,.5,y)+.30*np.exp(q/.016))*In; cover=al+op*np.clip(tint,0,.55)
patch=gaussian_filter(np.where(s<-.062,np.exp(-(np.maximum(0,-s-.062)/.060)**1.5),0),.8)*ss(.72,1.02,ax)*(1-ss(1.72,1.86,ax))*ss(.12,.34,y)
cutk=ss(.012,.020,np.abs(ax*.8-y*.6-.62)); patch*=cutk # a gap in the patch, like the bar of a window
sky_g=(.085*patch+.020*np.exp(q/.10)*ss(-.3,.4,y))*In
rng=np.random.default_rng(5); z=3; can=np.zeros((H*z,h2*z),np.float32)
def pt(X,Y): return int(X/AX*h2*z),int((AY-Y)/(2*AY)*H*z)
for i in range(120):
    X,Y=rng.uniform(.35,1.9),rng.uniform(-.7,.85); t=rng.uniform(0,np.pi); L=rng.uniform(.03,.20)*rng.uniform(.4,1); b=rng.uniform(-.5,.5); P=[]
    for k in np.linspace(-1,1,9): P.append(pt(X+np.cos(t+b*k)*L*k/2,Y+np.sin(t+b*k)*L*k/2))
    cv2.polylines(can,[np.int32(P)],False,float(rng.uniform(.05,.28)),1,cv2.LINE_8)
for i in range(260): X,Y=rng.uniform(.25,1.92),rng.uniform(-.75,.86); cv2.circle(can,pt(X,Y),int(rng.integers(1,4)),float(rng.uniform(.04,.30)),-1)
can=cv2.resize(can,(h2,H),interpolation=cv2.INTER_AREA); far=ss(.35,1.25,ax[:,h2:]); scr=can*far*In[:,h2:]; haze=.030*np.exp(q[:,h2:]/.12)*In[:,h2:]
sun_near=sun_[:,:h2][:,::-1]; sun_far=sun_[:,h2:]; o2=op[:,h2:]; sun_far=sun_far+(scr*.55+haze)*o2; sun_near=sun_near+(scr*.55+haze)*o2
glow_g=(.20*np.exp(-((s+.052)/.0085)**2)+.055*np.exp(q/.045))*In; core=np.exp(-((s-.0725)/.0034)**2)*(glow_>1.5); glow_=np.minimum(glow_,.70)+.30*core; R=lambda a:a[:,h2:]; A=R(sky_)+R(sky_g)*o2; Gw=R(glow_)+R(glow_g)*o2
enc=lambda v,k:np.sqrt(np.clip(v/k,0,1)); T=[[enc(sun_near,KS),enc(sun_far,KS)],[enc(A,KA),enc(Gw,KG)],[R(lin_),R(cover)]]; T=np.block(T); im=Image.fromarray((T*255+.5).astype(np.uint8)); im.convert('RGB').save(OUT,quality=Q,method=6); im.save(OUT.rsplit('.',1)[0]+'.png')
import os; print('half picture',h2,H,'file',im.size,os.path.getsize(OUT)); [print(n,np.percentile(v,[50,95,99,99.9]).round(3)) for n,v in (('sun',np.concatenate([sun_near,sun_far])[np.concatenate([o2,o2])<.01]),('sky',A[o2<.01]),('glow',Gw[o2<.01]))]

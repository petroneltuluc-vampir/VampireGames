# the floor of the canyon from above: road (44 m along, 32 m across) or plain sand (24 x 24 m). Both repeat without a seam.
import numpy as np, sys, time
from scipy import ndimage as nd
from PIL import Image
kind=sys.argv[1]; out=sys.argv[2]; T0=time.time(); f32=np.float32
LX,LY,W,H=(44.,32.,1536,1120) if kind=='road' else (24.,24.,1024,1024); PX,PY=W/LX,H/LY; rng=np.random.default_rng(7 if kind=='road' else 11)
X,Y=np.meshgrid((np.arange(W)+.5)/PX,(np.arange(H)+.5)/PY); X=X.astype(f32); Y=Y.astype(f32)
def noise(sx,sy,seed,oct=1,gain=.5): # repeats in both directions; sx, sy: size in metres
    r=np.random.default_rng(seed); o=np.zeros((H,W),f32); a=1.; t=0
    for k in range(oct):
        nx=max(2,int(round(LX/sx*2**k))); ny=max(2,int(round(LY/sy*2**k))); g=r.random((ny,nx)).astype(f32); g=np.pad(g,3,mode='wrap')
        cy=(np.arange(H)+.5)/H*ny+2.5; cx=(np.arange(W)+.5)/W*nx+2.5; o+=a*nd.map_coordinates(g,np.meshgrid(cy,cx,indexing='ij'),order=3,mode='nearest',prefilter=True).astype(f32); t+=a; a*=gain
    return o/t
bl=lambda a,m:nd.gaussian_filter(a,(m*PY,m*PX),mode='wrap')
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
road=kind=='road'
w=Y-LY/2 if road else np.full_like(Y,30); wob=(noise(9,40,3)-.5)*1.1 if road else 0; w=w+wob; aw=np.abs(w)
n1=noise(6,6,1,4); n2=noise(1.3,1.3,2,4); n3=noise(.35,.35,4,3); big=noise(12,10,5,2)
on=1-ss(4.6,6.4,aw+(n2-.5)*1.6)          # the road itself
h=.05*(n1-.5)+.035*(n2-.5)+.018*(n3-.5)*(1-.6*on)
# ripples of sand where the wind blows, only beside the road
warp=(noise(4,4,6,3)-.5)*2.2; rip=np.sin(((X if road else X*.8+Y*.6)*1.0*2*np.pi/.55*(1 if road else 0)+(0 if road else 2*np.pi*(round(24*1.2)*X/24+round(24*.9)*Y/24)))+warp*5+w*1.2*road); rp=ss(.5,.66,noise(7,7,8,2))*(1-on); h+=.012*rip*rp
trk=np.zeros_like(h)
if road: # wheel tracks: two pairs that wander, pressed in, with a raised edge and the print of the tyres
    for c,m in ((-1.15,1),(1.15,1),(-2.1,.55),(1.75,.5)):
        dw=w-c-(noise(14,60,20+int(c*10)%7)-.5)*.7*(2-m); p=np.exp(-(dw/.17)**4)*m*(.45+.55*ss(.3,.6,noise(5,30,33,2))); trk=np.maximum(trk,p); h+=-.026*p+.012*m*np.exp(-((np.abs(dw)-.25)/.07)**2); h+=.0034*p*np.sin(X*2*np.pi*round(LX/.21)/LX+np.abs(dw)*11)
# dried mud: cracks between plates, in some places
def cells(size,seed):
    r=np.random.default_rng(seed); nx,ny=int(round(LX/size)),int(round(LY/size)); P=np.stack([(np.arange(nx)[None]+r.random((ny,nx)))*LX/nx,(np.arange(ny)[:,None]+r.random((ny,nx)))*LY/ny],-1).reshape(-1,2)
    from scipy.spatial import cKDTree
    Q=np.concatenate([P+[a*LX,b*LY] for a in(-1,0,1) for b in(-1,0,1)]); d,_=cKDTree(Q).query(np.stack([X.ravel()+(n2.ravel()-.5)*.25,Y.ravel()+(n3.ravel()-.5)*.2],1),k=2,workers=4); return (d[:,1]-d[:,0]).reshape(H,W).astype(f32)
mud=ss(.56,.68,noise(8,8,12,2))*(1-.85*on)*(1-rp); c=cells(.62,13); crack=np.exp(-(c/.035)**2)*mud; h+=-.03*crack+.012*mud*ss(0,.2,c)
# stones: small ones everywhere, thick along the edge of the road, bigger ones further out
sh=np.zeros_like(h); sid=np.zeros((H,W),np.int32); tone=[0.]
def stone(x,y,r):
    a=rng.uniform(0,6.28); e=rng.uniform(.62,1); m=int(r*1.5*max(PX,PY))+2; cx,cy=int(x*PX),int(y*PY); gy,gx=np.mgrid[-m:m+1,-m:m+1]; u=gx/PX; v=gy/PY; ca,sa=np.cos(a),np.sin(a); p=(u*ca+v*sa); q=(-u*sa+v*ca)/e
    k=rng.integers(5,8); d=np.zeros_like(p)
    for i in range(k): t=i/k*6.283+rng.uniform(-.35,.35); d=np.maximum(d,(p*np.cos(t)+q*np.sin(t))/(r*rng.uniform(.78,1)))
    d=.72*d+.28*np.hypot(p,q)/r; top=np.minimum(1-d**3,.78+.2*(p*np.cos(a)+q*np.sin(a))/r); z=np.where(d<1,r*.62*np.clip(top,0,1)**.8,0)
    iy=(cy+gy)%H; ix=(cx+gx)%W; t=len(tone); tone.append(rng.random()); on_=z>sh[iy,ix]; sh[iy,ix]=np.where(on_,z,sh[iy,ix]); sid[iy,ix]=np.where(on_,t,sid[iy,ix])
def put(n,lo,hi,where):
    for _ in range(n):
        for t in range(30):
            x,y=rng.uniform(0,LX),rng.uniform(0,LY); q=abs(y-LY/2) if road else 9
            if rng.random()<where(q): break
        stone(x,y,lo*(hi/lo)**(rng.random()**1.8))
if road:
    put(1900,.022,.06,lambda q:.06 if q<4.3 else 1 if q<7.4 else .6); put(240,.06,.13,lambda q:.01 if q<4.8 else 1 if q<7.8 else .45)
else: put(900,.022,.06,lambda q:1); put(100,.06,.13,lambda q:1)
isst=sh>.004; h=np.where(isst,np.maximum(h,0)+sh,h)
print('height',round(time.time()-T0,1),'s')
# light: open sky from all sides, a soft lamp from one side, deep places dark
gy=(np.roll(h,-1,0)-np.roll(h,1,0))*PY/2; gx=(np.roll(h,-1,1)-np.roll(h,1,1))*PX/2; l=np.sqrt(1+gx**2+gy**2); nx,ny,nz=-gx/l,-gy/l,1/l
occ=np.zeros_like(h)
for m,g in((.04,7),(.12,3.4),(.35,1.5)): occ+=np.clip((bl(h,m)-h)*g/m*.1,-.08,.5)
occ=np.clip(1-occ*1.5,.35,1.1); near=np.clip(bl(isst.astype(f32),.04)*1.6,0,1); occ=occ+(1-occ)*near*.75; key=np.clip(nx*-.35+ny*.45+nz*.82,0,1); lit=.42+.62*key*occ; lit*=.72+.28*occ
hx=lambda s:np.array([int(s[i:i+2],16)/255 for i in(1,3,5)],f32); mixc=lambda a,b,t:a+(b-a)*t[...,None]
sand=mixc(np.broadcast_to(hx('#d2b796'),(H,W,3)),hx('#e8d8bd'),ss(.3,.75,n1*.6+big*.4)); sand=mixc(sand,hx('#bd9c7a'),ss(.52,.75,noise(5,5,31,3))*.5)
if road: sand=mixc(sand,hx('#c79a70'),(1-on)*ss(.35,.65,noise(3,3,41,4))*.55); sand=mixc(sand,hx('#efe3cf'),on*.85); sand=mixc(sand,hx('#ccb497'),trk*.55)
sand=mixc(sand,hx('#ebdfc8'),mud*.45); sand=mixc(sand,hx('#9a7153'),np.clip(crack,0,1)*.6)
T=np.array(tone,f32)[sid]; st=mixc(mixc(np.broadcast_to(hx('#b48e69'),(H,W,3)),hx('#cda981'),ss(.25,.8,T)),hx('#a07a60'),ss(.8,.95,T)); st=mixc(st,hx('#f0d9b2'),np.clip(nx*-.5+ny*.7,0,1)*.5)
col=np.where(isst[...,None],st,sand); low=np.roll(np.roll(isst.astype(f32),-int(.03*PY)-1,0),int(.02*PX)+1,1); shade=bl(low,.018)*(~isst); col=mixc(col,hx('#80553f'),np.clip(shade*.55,0,.36)) # a small shadow on one side only
# soft steps, like the painted walls
q=lit; e=np.floor(q*9)/9; fr=q*9-np.floor(q*9); q=.55*q+.45*(e+ss(.35,.65,fr)/9)
im=col*np.stack([q**.92,q,q**1.1],-1)*1.09; im=np.clip(im*(1+.05*(n3-.5))[...,None],0,1)
Image.fromarray((im*255+.5).astype(np.uint8)).save(out); print(kind,im.mean((0,1)).round(3),round(time.time()-T0,1),'s')

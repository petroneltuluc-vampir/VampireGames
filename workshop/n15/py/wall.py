"""The rock wall of the canyon: a relief 64 m long and 48 m tall that repeats in both directions, made of big rounded blocks.
Writes wall.npz (relief in metres, colour) and wall.png (colour with baked light).   wall.py [seed] [pixels per metre]"""
import sys, numpy as np, time
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
t0=time.time(); seed=int(sys.argv[1]) if len(sys.argv)>1 else 3; Q=int(sys.argv[2]) if len(sys.argv)>2 else 32
LX,LY=64,48; W,H=LX*Q,LY*Q; rg=np.random.default_rng(seed); f32=np.float32
def tile_noise(px,py,sd,oct=3,gain=.5):
    "smooth noise that repeats after 64 m / 48 m; px, py: number of cells along each side"
    out=np.zeros((H,W),f32); a=1.; tot=0
    for o in range(oct):
        nx,ny=px*2**o,py*2**o; g=np.random.default_rng(sd*101+o).random((ny,nx)).astype(f32)
        X=(np.arange(W)+.5)/W*nx; Y=(np.arange(H)+.5)/H*ny; i=np.floor(X).astype(int); j=np.floor(Y).astype(int); u=(X-i).astype(f32); v=(Y-j).astype(f32); u=u*u*(3-2*u); v=v*v*(3-2*v)
        A=g[j%ny][:,i%nx]; B=g[j%ny][:,(i+1)%nx]; C=g[(j+1)%ny][:,i%nx]; D=g[(j+1)%ny][:,(i+1)%nx]
        r=A+(B-A)*u; s=C+(D-C)*u; out+=a*(r+(s-r)*v[:,None]); tot+=a; a*=gain
    return out/tot
X=(np.arange(W,dtype=f32)+.5)/Q; Y=(np.arange(H,dtype=f32)+.5)/Q   # Y = 0 is the foot
X,Y=np.meshgrid(X,Y)
wx=(tile_noise(9,7,1,3)-.5)*3.4+(tile_noise(40,30,2,2)-.5)*.5; wy=(tile_noise(7,6,3,3)-.5)*3.0+(tile_noise(44,30,4,2)-.5)*.4
PX,PY=X+wx,Y+wy
# ---- the rock: tall rounded bodies that stand in front of each other, each with a domed top and an undercut foot
def cuts(total,lo,hi):
    while True:
        L=[]; s=0
        while s<total-lo*.6: w=rg.uniform(lo,hi); L.append(w); s+=w
        k=total/s
        if .86<k<1.16: return np.cumsum([0]+[l*k for l in L])
bodies=[]   # x, top, half width, height, depth, lean
def far(x,y,sc=1.):
    m=99
    for b in bodies: dx=(x-b[0]+LX*1.5)%LX-LX/2; dy=(y-b[1]+LY*1.5)%LY-LY/2; m=min(m,np.hypot(dx/b[2],dy/9.))
    return m
for n,(lo,hi,hl,hh_,dl,dh,need) in enumerate([(8.5,12,30,44,-2.6,-1.0,.95),(5.5,9,16,32,-1.2,1.0,.8),(3.6,6.2,8,20,.4,2.2,.72),(2.4,4,4,11,1.2,2.9,.62)]):
    tries=0; got=0
    while tries<260 and got<(5,9,10,8)[n]:
        tries+=1; x,y=rg.uniform(0,LX),rg.uniform(0,LY)
        if far(x,y)<need: continue
        bodies.append((x,y,rg.uniform(lo,hi),rg.uniform(hl,hh_),rg.uniform(dl,dh),rg.uniform(-.07,.07))); got+=1
D=np.full((H,W),-4.6,f32)+(tile_noise(8,6,31,2)-.5)*2; ID=np.zeros((H,W),np.int16)
for k,(bx,by,hw,hg,d,le) in enumerate(bodies):
    dy=(PY-by+LY*1.02)%LY-LY*1.02+0.; dy=np.where(dy<-LY+1.5,dy+LY,dy)      # 0 at the top, negative below it
    dx=(PX-bx-le*dy+LX*1.5)%LX-LX/2; m=(np.abs(dx)<hw+.2)&(dy>-hg-.2)&(dy<.6); x=np.abs(dx[m]); y=dy[m]
    rt=hw*.92; rb=min(hw*.5,3.2); up_=y>-hg/2; c=np.where(up_,rt,rb); qy=np.where(up_,y+rt,-hg+rb-y); qx=x-hw+c; s=np.where((qx>0)&(qy>0),np.hypot(np.maximum(qx,0),np.maximum(qy,0))-c,np.maximum(qx,qy)-c)
    A=min(4.6,hw*.62); R=hw*.62; t=np.clip(-s/R,0,1); z=d+A*.35-A*(1-np.sqrt(np.maximum(0,1-(1-t)**2.2)))
    z=np.where(s>0,-19,z).astype(f32); o=D[m]; n=z>o; o[n]=z[n]; D[m]=o; q=ID[m]; q[n]=k+1; ID[m]=q
# ---- layers inside the rock: they follow the noise a little, and every body has moved up or down a bit
mv=rg.normal(0,.9,len(bodies)+1).astype(f32)[ID]; sy=PY*.80+Y*.20+(tile_noise(5,4,9,2)-.5)*2.4+mv
lay=cuts(LY,.45,2.9); L=len(lay)-1; tone=rg.random(L); off=rg.normal(0,1,L); idx=np.clip(np.searchsorted(lay,sy%LY,side='right')-1,0,L-1)
hard=rg.random(L+1).astype(f32); near=np.where(np.abs(sy%LY-lay[idx])<np.abs(lay[idx+1]-sy%LY),idx,idx+1); gl=np.minimum(np.abs(sy%LY-lay[idx]),np.abs(lay[idx+1]-sy%LY)); keep=tile_noise(7,18,11,3)
wd=.045+.12*hard[near]**2; groove=np.exp(-(gl/wd)**2)*np.clip((keep-.62+.34*hard[near])*6,0,1)
D+=gaussian_filter(off[idx].astype(f32),(Q*.10,Q*.03),mode='wrap')*.20-groove*(.10+.42*hard[near]**2)
# rough surface, soft pits, a few long cracks
n1=tile_noise(64,48,21,4); n2=tile_noise(26,34,22,3); D+=(n1-.5)*.42+(n2-.5)*.75
fl=tile_noise(74,7,23,2); D-=np.clip(fl-.62,0,1)*1.9*np.clip((tile_noise(8,6,24,2)-.5)*5,0,1)   # water has run down here
crack=np.zeros((H,W),f32)
for k in range(20):
    x,y=rg.uniform(0,LX),rg.uniform(0,LY); a=rg.choice([-1,1])*rg.uniform(.9,1.6) if rg.random()<.7 else rg.uniform(-.25,.25); n=int(rg.uniform(60,240)); wd=rg.uniform(.05,.10)
    for i in range(n):
        a+=rg.normal(0,.10); x+=np.cos(a)*.045; y+=np.sin(a)*.045; q=wd*(1-abs(2*i/n-1)**2)+.02; R=int(.35*Q); ix,iy=int(x*Q),int(y*Q); jx=np.arange(ix-R,ix+R); jy=np.arange(iy-R,iy+R); g=np.exp(-(((jx/Q-x)[None]**2+(jy/Q-y)[:,None]**2)/q**2)).astype(f32); s=np.ix_(jy%H,jx%W); crack[s]=np.maximum(crack[s],g)
D-=crack*.5
# ---- light: how much of the sky each point sees (more from above), and the light that comes from above and in front
q=2; d=D.reshape(H//q,q,W//q,q).mean((1,3)); P=Q/q; sky=np.zeros_like(d); up=np.zeros_like(d); wt=0; wu=0
for a in np.arange(16)/16*2*np.pi:
    hx=np.zeros_like(d)
    for r in (.12,.3,.6,1,1.6,2.5,4,6.5,10):
        sx,sz=int(round(np.cos(a)*r*P)),int(round(np.sin(a)*r*P)); hx=np.maximum(hx,(np.roll(d,(-sz,-sx),(0,1))-d)/r)
    v=1-hx/np.sqrt(1+hx*hx); sky+=v; wt+=1; w=max(0,np.sin(a))**1.0; up+=v*w; wu+=w
sky/=wt; up/=wu
gx=(np.roll(d,-1,1)-np.roll(d,1,1))*P/2; gy=(np.roll(d,-1,0)-np.roll(d,1,0))*P/2; nl=1/np.sqrt(1+gx*gx+gy*gy); NX,NY,NZ=-gx*nl,-gy*nl,nl
big=lambda a:np.asarray(Image.fromarray(a.astype(f32)).resize((W,H),Image.BICUBIC))
sky,up,NX,NY,NZ=map(big,(sky,up,NX,NY,NZ))
np.savez_compressed('wall.npz',D=D[::2,::2].astype(np.float16),sky=sky[::2,::2].astype(np.float16)); np.save('wall_parts.npy',np.stack([D,sky,up,NX,NY,NZ,tone[idx].astype(f32),groove.astype(f32),crack,n1,n2,ID.astype(f32)]).astype(np.float16))
print('bodies',len(bodies),'relief %.1f to %.1f m'%(D.min(),D.max()),'%.0f s'%(time.time()-t0))

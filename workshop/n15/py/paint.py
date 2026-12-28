"""colour of the rock wall from its relief: layers, dark streaks, dust on the ledges, and baked light in soft steps.   paint.py out.png [flat]"""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
D,sky,up,NX,NY,NZ,tone,groove,crack,n1,n2,ID=np.load('wall_parts.npy').astype(np.float32); H,W=D.shape; Q=W/64
hexc=lambda s:np.array([int(s[i:i+2],16)/255 for i in(1,3,5)],np.float32)
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)
def mixc(a,b,t): t=t[...,None]; return a*(1-t)+b*t
st=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
blur=lambda a,m:gaussian_filter(a,m*Q,mode='wrap')
# layers: four tones, chosen by a random number per layer
pal=[hexc(c) for c in('#bd8757','#cfa374','#dcb68a','#e9cda3')]
c=np.zeros((H,W,3),np.float32)+pal[1]; c=mixc(c,pal[2],st(.36,.40,tone)); c=mixc(c,pal[0],st(.70,.74,tone)*.8); c=mixc(c,pal[3],st(.86,.9,tone))
# every block a little different
rg=np.random.default_rng(5); k=rg.normal(0,1,(200,2)).astype(np.float32)[ID.astype(int)]; c*=1+k[...,:1]*np.array([.045,.045,.045],np.float32)+k[...,1:]*np.array([.012,.0,-.03],np.float32)
c=mixc(c,hexc('#b9764a'),st(.52,.7,n2)*.38); c=mixc(c,hexc('#f6e3bd'),st(.6,.75,n1)*.25)
# dark streaks where water runs down from the ledges: from every deep crease downwards
cre=np.clip((.52-sky)*3,0,1); run=np.zeros_like(cre); a=np.zeros(W,np.float32); k=.5**(1/(3.2*Q))
for y in range(2*H-1,-1,-1): a=np.maximum(a*k,cre[y%H]); run[y%H]=a          # row 0 is the foot: down = towards smaller rows
x=np.arange(W)/W; str_=np.zeros(W,np.float32); r2=np.random.default_rng(8)
for o,(n,w) in enumerate([(70,.5),(150,.3),(320,.2)]): g=r2.random(n).astype(np.float32); u=x*n; i=np.floor(u).astype(int); f=u-i; f=f*f*(3-2*f); str_+=w*(g[i%n]*(1-f)+g[(i+1)%n]*f)
c=mixc(c,hexc('#6e4038'),st(.5,.72,str_[None]*1.0+run*.32-.12+(n2-.5)*.3)*run*.62)
# dust on whatever looks up
c=mixc(c,hexc('#fbe9c6'),st(.42,.8,NY)*.75)
L=lin(c)
# light: from the sky, more of it from above; and a key light from above, in front and a little from the side, with the shadows that the rock throws on itself
q=2; d=D.reshape(H//q,q,W//q,q).mean((1,3)); P=Q/q; Lx,Ly,Lz=(v/np.sqrt(.30**2+.74**2+.60**2) for v in(.30,.74,.60)); h=np.hypot(Lx,Ly); slope=Lz/h; pen=np.full_like(d,-9.)
for r in (.25,.4,.6,.9,1.3,1.8,2.5,3.4,4.6,6,8,10.5): z=np.roll(d,(-int(round(Ly/h*r*P)),-int(round(Lx/h*r*P))),(0,1)); pen=np.maximum(pen,(z-d)/r-slope)
lit=1-st(-.22,.22,gaussian_filter(pen,.6,mode='wrap')); lit=np.asarray(Image.fromarray(lit.astype(np.float32)).resize((W,H),Image.BICUBIC))
key=np.clip(NX*Lx+NY*Ly+NZ*Lz,0,1)*(.18+.82*lit); side=np.clip(NZ,0,1)
amb=np.clip(.5*sky+.5*up,0,1); e=np.clip(.62*amb*(.55+.45*side)+.62*key,0,1.1)**1.08
e*=1-.42*np.clip(groove,0,1)-.3*np.clip(crack,0,1)
# soft steps, like painted film backgrounds
def steps(v,n,s=.20): q=v*n; i=np.floor(q); f=q-i; return (i+st(.5-s,.5+s,f))/n
e=.5*e+.5*steps(np.clip(e,0,1),5)
shade=lin(hexc('#5c3a44'))*.55; k=np.clip(e,0,1.05)[...,None]; out=L*k*1.10+shade*np.clip(1-k,0,1)**1.7*.6
out=srgb(np.clip(out,0,1)); im=(out*255).round().clip(0,255).astype(np.uint8)
np.save('wall_rgb.npy',im); Image.fromarray(im[::-1]).save(sys.argv[1])

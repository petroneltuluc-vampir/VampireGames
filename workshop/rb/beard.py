# A full beard for the player: grey in the middle, black on the sides. Painted hair by hair; the alpha channel
# keeps how long every hair is, and the game grows it with thin layers above the skin.
import numpy as np, json
from PIL import Image, ImageDraw, ImageFilter
from face import *
O,N=raster(); x,y,z=np.abs(O[...,0]),O[...,1],O[...,2]
ss=lambda a,b,t:(lambda q:q*q*(3-2*q))(np.clip((t-a)/(b-a),0,1))
def mask(x,y,z):
    top=np.interp(z,[.012,.034,.05,.068,.085,.105,.14],[1.700,1.662,1.640,1.624,1.619,1.628,1.640]); bot=np.interp(z,[.01,.03,.06,.09,.12],[1.606,1.592,1.572,1.553,1.546])
    m=ss(0,.006,top-y)*ss(-.004,.006,y-bot)*ss(.006,.014,z)
    lips=(x/.0275)**2+((y-1.6155)/.0088)**2; m=m*ss(.8,1.15,lips); m=m*(1-ss(.0,.0045,.0045-x)*ss(1.628,1.633,y)*.55) # the lips stay free, a small gap under the nose
    return np.nan_to_num(m)
m=mask(x,y,z)
im=Image.open('out/me_plain.webp').convert('RGBA'); A=np.asarray(im,np.float32)/255; F=A[:704,768:,:3].copy(); rs=np.random.RandomState(5); S=3
col=Image.new('RGBA',(W*S,Hh*S),(0,0,0,0)); d=ImageDraw.Draw(col); hi=Image.new('L',(W*S,Hh*S)); dh=ImageDraw.Draw(hi)
Y,X=np.nonzero(m>.03); p=m[Y,X]; n=26000; pick=rs.choice(len(Y),n,p=p/p.sum())
for i in pick[np.argsort(Y[pick])[::-1]]:
    a,b=X[i]+rs.rand(),Y[i]+rs.rand(); xx=x[Y[i],X[i]]; grey=1-ss(.022,.040,xx+rs.normal(0,.0035)); L=rs.uniform(5,11)*(.6+.4*m[Y[i],X[i]]); ang=np.pi/2+(W/2-a)/W*1.6+rs.normal(0,.22)
    if rs.rand()<grey*.86: v=rs.uniform(.40,.80); c=(v*.98,v*.97,v)
    else: v=rs.uniform(.015,.07) if rs.rand()>grey*.5 else rs.uniform(.1,.25); c=(v*1.05,v,v)
    pts=[(a*S,b*S),((a+np.cos(ang)*L*.5)*S,(b+np.sin(ang)*L*.5)*S),((a+np.cos(ang+.25*rs.normal())*L)*S,(b+np.sin(ang)*L)*S)]; d.line(pts,fill=tuple(int(q*255) for q in c)+(235,),width=2)
    dh.ellipse((a*S-2.6,b*S-2.6,a*S+2.6,b*S+2.6),fill=int(255*np.clip(m[Y[i],X[i]]*rs.uniform(.45,1.1),0,1)))
c=np.asarray(col.resize((W,Hh),Image.LANCZOS),np.float32)/255; h=np.asarray(hi.resize((W,Hh),Image.BOX),np.float32)/255
grey=(1-ss(.022,.040,np.nan_to_num(x,nan=1)))[...,None]; under=np.array([.05,.045,.045])*(1-grey)+np.array([.24,.235,.24])*grey
F=F*(1-m[...,None]*.88)+under*m[...,None]*.88; a=c[...,3:]*np.clip(m[...,None]*1.6,0,1); F=F*(1-a)+np.where(c[...,3:]>.02,c[...,:3],F)*a
out=np.asarray(im).copy(); out[:704,768:,:3]=(np.clip(F,0,1)*255).astype('uint8'); al=np.asarray(im)[:704,768:,3].astype(np.float32); out[:704,768:,3]=np.where(m>.02,255-np.clip(h*1.25,0,1)*127*(m>.08),al).astype('uint8')
r=Image.fromarray(out); r.save('out/me.webp',quality=86,alpha_quality=95,method=5,exact=True); r.convert('RGB').crop((768+180,150,768+590,430)).resize((1230,840),Image.LANCZOS).save('beard.png')
# the layers above the skin
vm=mask(np.abs(pos[:,0]),pos[:,1],pos[:,2]); ok=(hu[:,0]>.18)&(hu[:,0]<.82)&(hu[:,1]<.6)&(hu[:,1]>.2); T=[t for t in tri if ok[t].all() and vm[t].max()>.02]; ids=sorted({int(i) for t in T for i in t}); ix={v:k for k,v in enumerate(ids)}
ln=[float(round((.0045+.0125*(1-ss(.02,.055,abs(pos[i,0])))*(1-ss(1.585,1.625,pos[i,1])))*min(1,vm[i]*1.5+.1),5)) for i in ids]
json.dump({'v':ids,'l':ln,'t':[ix[int(i)] for t in T for i in t]},open('beard.json','w')); print(len(ids),len(T),max(ln))

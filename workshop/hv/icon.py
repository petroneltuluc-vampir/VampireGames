# app icon: the hero in front of the blood moon -> icon.png (768); icon.py save writes the files of the app and the website
import sys,glob,numpy as np; from PIL import Image; from scipy.ndimage import gaussian_filter as gf
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/hv/'; R='/home/user/wizard-repo/'; Q=768
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); srgb=lambda C:np.where(C<=.0031308,C*12.92,1.055*np.power(np.maximum(C,1e-9),1/2.4)-.055); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
import cv2; a=cv2.imread(S+'w/tmp/f/icon.png',cv2.IMREAD_UNCHANGED).astype(np.float32); a/=65535. if a.max()>300 else 255.; a=cv2.resize(a[...,[2,1,0,3]],(Q,Q),interpolation=cv2.INTER_AREA); yy,xx=np.mgrid[0:Q,0:Q].astype(np.float32)/Q
CX,CY,RR=.54,.36,.47; mo=Image.open(R+'vampire-moon.webp').convert('RGB'); mw=int(2*RR*Q/.976); mo=lin(np.asarray(mo.resize((mw,mw),Image.LANCZOS)).astype(np.float32)/255); M=np.zeros((Q,Q,3),np.float32); x0,y0=int(CX*Q-mw/2),int(CY*Q-mw/2); a0,b0,a1,b1=max(0,x0),max(0,y0),min(Q,x0+mw),min(Q,y0+mw); M[b0:b1,a0:a1]=mo[b0-y0:b1-y0,a0-x0:a1-x0]
r=np.hypot(xx-CX,yy-CY)/RR; d=ss(1.004,.992,r)[...,None]; M=M*np.array([1.75,1.02,.72])+np.array([.035,.003,.001]); M=M*(1-.35*ss(.6,1.,r))[...,None]
hz=np.exp(-np.maximum(r-1,0)*3.2)[...,None]; I=np.array([.42,.022,.016])*hz*.75+np.array([.030,.002,.006]); I=I*(1-d)+M*d; al=a[...,3:]; sh=gf(al[...,0],16)[...,None]; I=I*(1-.60*sh)
F=lin(a[...,:3])*1.10; I=I*(1-al)+F*al; I=I*(1-.38*ss(.50,.78,np.hypot(xx-.5,(yy-.46)*.96)))[...,None]; m=Image.fromarray((np.clip(srgb(np.clip(I,0,1)),0,1)*255+.5).astype(np.uint8)); m.save(S+'icon.png')
o=Image.new('RGB',(1500,790),(70,80,95)); o.paste(m,(10,10)); y=10
for n,ref in((192,'xxxhdpi'),(96,'xhdpi'),(48,'mdpi')):
    f=R+'android/app/src/hungry/res/mipmap-%s/ic_launcher.png'%ref; k=Image.open(f).convert('RGBA'); i=m.resize(k.size,Image.LANCZOS).convert('RGBA'); i.putalpha(k.getchannel('A')); o.paste(i,(800,y),i); y+=n+20
q=Image.open(R+'icon-vampire-512.png').convert('RGB').resize((400,400),Image.LANCZOS); o.paste(q,(1040,10)); o.save(S+'z1.png')
if 'save' in sys.argv:
    for n in(192,512): m.resize((n,n),Image.LANCZOS).save(R+'icon-vampire-%d.png'%n,optimize=True)
    for f in glob.glob(R+'android/app/src/hungry/res/mipmap-*/ic_launcher.png'): k=Image.open(f).convert('RGBA'); i=m.resize(k.size,Image.LANCZOS).convert('RGBA'); i.putalpha(k.getchannel('A')); i.save(f,optimize=True)
    print('saved')

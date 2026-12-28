# both finished pictures out of one render: fin.py name [size]
import sys,os,cv2,numpy as np; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; sys.path[:0]=[S+'n12/py',S+'n11/it/py']
from back import street; import post
from PIL import Image
n=sys.argv[1]; D=S+'n12/p/wk/'; im=post.load(D+n+'.png'); N=im.shape[0]; O=int(sys.argv[2]) if len(sys.argv)>2 else N; z={k:v for k,v in np.load(D+n+'.npz').items()}; DY=.05; k=N/700.; ss=post.ss; lum=post.lum; al=im[...,3:]
br=np.clip(street(D+'bk-real0.png',N,dy=DY),0,1); bc=np.clip(street(D+'bk-comic0.png',N,dy=DY),0,1); over=lambda a,b:a[...,:3]*a[...,3:]+b*(1-a[...,3:]); yy,xx=np.mgrid[0:N,0:N]/N-.5
# real: a little clearer, a soft glow from outside, darker corners
g=cv2.GaussianBlur((br*(1-al)*ss(.35,.9,lum(br))[...,None]).astype(np.float32),(0,0),22*k); a=over(im,br); a=1-(1-a)*(1-g*.55); b=cv2.GaussianBlur(a.astype(np.float32),(0,0),1.2*k); a=a+(a-b)*.35; v=lum(a)[...,None]; a=v+(a-v)*1.10; a=np.clip(.5+(a-.5)*1.10-.01,0,1); vg=1-.42*ss(.42,.78,np.hypot(xx,yy*1.02))[...,None]; a*=vg
# comic: clean colours with ink, the light of the real one lies over it in large soft areas
E=z['Emission'].astype(np.float32); z['Emission']=np.maximum(E,(1-al)*(al<.985)); d=z['Depth'].astype(np.float32); z['Depth']=np.where(al<.5,40.,np.minimum(d,40.)); oi=z['Object_Index'].astype(np.float32); z['Object_Index']=np.where(al<.5,0,oi); I2=np.dstack([over(im,bc),np.ones((N,N),np.float32)]); post.OUT=N
c=post.comic(I2,z,False,1.9*k)[...,:3]; m=(al[...,0]>.985)&(E.max(-1)<.05); w=m.astype(np.float32)[...,None]; G=lambda q,s:cv2.GaussianBlur((q*w).astype(np.float32),(0,0),s)/np.maximum(cv2.GaussianBlur(w[...,0],(0,0),s),1e-3)[...,None]
s=9*k; r=np.clip((G(im[...,:3],s)+.02)/(G(c,s)+.02),.22,1.15); r=cv2.bilateralFilter(r.astype(np.float32),0,.10,10*k); lr=lum(r)[...,None]; st=np.array([.34,.50,.68,.88,1.06],np.float32); q=np.full_like(lr,st[0])
for t,u in zip(st[:-1],st[1:]): q+=ss((t+u)/2-.022,(t+u)/2+.022,lr)*(u-t)
r=r/np.maximum(lr,.05)*(q*.6+lr*.4); r=1+(r-1)*.80; c=np.where(w>0,np.clip(c*r*1.10,0,1),c); c=c*(1-w*0); c*=1-.22*ss(.45,.8,np.hypot(xx,yy))[...,None]
for q,f in((a,''),(c,'-comic')): p=Image.fromarray((np.clip(q,0,1)*255+.5).astype(np.uint8)); p=p.resize((O,O),Image.LANCZOS) if O!=N else p; p.save(D+n+f+'.fin.png'); p.save(D+'vampire-wake'+f+'.webp','WEBP',quality=80,method=6); print(f or 'real',os.path.getsize(D+'vampire-wake'+f+'.webp'))
o=np.concatenate([a,c],1); o=cv2.resize(o.astype(np.float32),(2000,1000),interpolation=cv2.INTER_AREA) if N>1000 else o; cv2.imwrite(D+n+'-c.jpg',(np.clip(o,0,1)[...,::-1]*255).astype(np.uint8),[1,92])

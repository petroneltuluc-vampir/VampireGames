import cv2, numpy as np, sys
im=cv2.imread(sys.argv[1]); H,W=im.shape[:2]; im=cv2.resize(im,(W*2,H*2),interpolation=cv2.INTER_CUBIC)
s=im.copy()
for _ in range(5): s=cv2.bilateralFilter(s,13,34,9)
s=cv2.medianBlur(s,9)
# the face keeps its detail, everything around it gets calmer
t=cv2.resize(s,(W,H),interpolation=cv2.INTER_AREA)
for _ in range(4): t=cv2.medianBlur(t,15); t=cv2.bilateralFilter(t,15,40,9)
t=cv2.resize(t,(W*2,H*2),interpolation=cv2.INTER_CUBIC)
yy,xx=np.mgrid[0:H*2,0:W*2].astype(np.float32)/2; disc=np.hypot(xx-885,yy-400)<408; dark=(cv2.cvtColor(s,cv2.COLOR_BGR2HSV)[...,2]<105).astype(np.uint8); dark=cv2.morphologyEx(dark,cv2.MORPH_OPEN,np.ones((19,19),np.uint8)); dark=cv2.dilate(dark,np.ones((13,13),np.uint8))>0
face=np.hypot((xx-800)/222,(yy-480)/262)<1; cape=yy>620-.0*xx
m=cv2.GaussianBlur((disc&~dark&~face&~cape).astype(np.float32),(0,0),4)[...,None]; s=(t*m+s*(1-m)).astype(np.uint8)
f=s.astype(np.float32)/255; hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); h,sa,v=cv2.split(hsv)
# brightness in flat steps with narrow soft edges
v=cv2.GaussianBlur(v,(0,0),2.2); L=[.0,.09,.2,.34,.5,.68,.86]; O=[.035,.12,.27,.46,.66,.85,1.]
out=np.full_like(v,O[0])
for i in range(1,7): out+= (O[i]-O[i-1])*np.clip((v-L[i])/.012+.5,0,1)
sa=np.clip(cv2.GaussianBlur(sa,(0,0),2)*1.18,0,1); q=np.round(sa*7)/7; sa=sa*.4+q*.6
c=cv2.cvtColor(cv2.merge([h,sa,out]),cv2.COLOR_HSV2BGR); c=cv2.GaussianBlur(c,(0,0),1.0)
# cold shadows
lum=out[...,None]; c=c*(1-.55*np.clip(.3-lum,0,.3)/.3)+np.array([.13,.05,.075],np.float32)*(np.clip(.3-lum,0,.3)/.3)*.55
# ink: difference of two blurs
g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; g=np.sqrt(g); a=cv2.GaussianBlur(g,(0,0),2.4); b=cv2.GaussianBlur(g,(0,0),4.4)
d=a-b; ink=np.clip((-d-.009)/.012,0,1); ink=cv2.GaussianBlur(ink,(0,0),.9)
c=c*(1-ink[...,None])+np.array([.05,.015,.025],np.float32)*ink[...,None]
c=cv2.resize(np.clip(c,0,1),(W,H),interpolation=cv2.INTER_AREA); cv2.imwrite(sys.argv[2],(c*255).astype(np.uint8))

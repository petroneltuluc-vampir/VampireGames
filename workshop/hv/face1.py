# one portrait as a small picture of its own, realistic and comic: face1.py who r,g,b out-real.webp out-comic.webp [size]
import subprocess,sys,cv2,numpy as np; from PIL import Image
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/hv/'; F=S+'w/tmp/f/'; n=sys.argv[1]; c=np.array([float(x) for x in sys.argv[2].split(',')],np.float32); Q=int(sys.argv[5]) if len(sys.argv)>5 else 224
yy,xx=np.mgrid[0:448,0:448].astype(np.float32)/448; ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); srgb=lambda C:np.where(C<=.0031308,C*12.92,1.055*np.power(np.maximum(C,1e-9),1/2.4)-.055)
def rd(f): a=cv2.imread(f,cv2.IMREAD_UNCHANGED).astype(np.float32); a/=65535. if a.max()>300 else 255.; return a[...,[2,1,0,3]]
for mode,out in(('real',sys.argv[3]),('comic',sys.argv[4])):
    r=np.hypot(xx-.5,(yy-.44)*1.05)
    if mode=='real': a=rd(F+n+'.png'); bg=(lin(c)*1.5)[None,None]*np.exp(-(r/.36)**2)[...,None]+lin(c)*.10+.006; I=lin(a[...,:3])*a[...,3:]+bg*(1-a[...,3:]); I=I*(1-.45*ss(.42,.78,np.hypot(xx-.5,yy-.5)))[...,None]; I=srgb(np.clip(I,0,1))
    else: subprocess.run([sys.executable,S+'toon.py',F+n+'.png',F+n+'.npz',F+n+'-k.png','1.15','.02','-eyes','1'],check=True,capture_output=True); a=rd(F+n+'-k.png'); k=np.where(r<.36,1.,.62)[...,None]; k=cv2.GaussianBlur(k.astype(np.float32),(0,0),.8)[...,None]; I=a[...,:3]*a[...,3:]+np.clip(c*1.05*k,0,1)*(1-a[...,3:])
    k_=int(448*.80); y_=int(448*.10); x_=(448-k_)//2+int(448*.03); I=I[y_:y_+k_,x_:x_+k_]
    im=Image.fromarray((np.clip(cv2.resize(I.astype(np.float32),(Q,Q),interpolation=cv2.INTER_AREA),0,1)*255+.5).astype(np.uint8)); im.save(out,'WEBP',quality=84,method=6); im.save(S+'face-%s-%s.png'%(n,mode)); print(out,len(open(out,'rb').read())//1000,'KB')

# the twelve portraits in one picture: sheet.py ; realistic and comic
import subprocess,sys,cv2,numpy as np; from PIL import Image
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/hv/'; F=S+'w/tmp/f/'; R='/home/user/wizard-repo/'; Q=224
N=dict(me=((.62,.06,.04),'-eyes 9'),ilka=((.62,.36,.16),'-brown'),emil=((.14,.42,.52),'-brown'),ada=((.60,.05,.12),'-eyes 9'),mira=((.34,.22,.66),'-eyes 9'),nero=((.70,.34,.06),'-eyes 9'),vesper=((.42,.12,.62),'-eyes 9'),grigore=((.08,.42,.16),'-eyes 9'),varga=((.56,.28,.08),'-eyes 9 -brown'),drac=((.66,.03,.04),'-eyes 9'),eye=((.34,.10,.62),'-'),radio=((.55,.30,.10),'-'))
yy,xx=np.mgrid[0:448,0:448].astype(np.float32)/448; ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); srgb=lambda C:np.where(C<=.0031308,C*12.92,1.055*np.power(np.maximum(C,1e-9),1/2.4)-.055)
def rd(f): a=cv2.imread(f,cv2.IMREAD_UNCHANGED).astype(np.float32); a/=65535. if a.max()>300 else 255.; return a[...,[2,1,0,3]]
for mode in('real','comic'):
    o=np.zeros((3*Q,4*Q,3),np.float32)
    for i,(n,(c,e)) in enumerate(N.items()):
        c=np.array(c,np.float32); r=np.hypot(xx-.5,(yy-.44)*1.05)
        if mode=='real': a=rd(F+n+'.png'); bg=(lin(c)*1.5)[None,None]*np.exp(-(r/.36)**2)[...,None]+lin(c)*.10+.006; I=lin(a[...,:3])*a[...,3:]+bg*(1-a[...,3:]); I=I*(1-.45*ss(.42,.78,np.hypot(xx-.5,yy-.5)))[...,None]; I=srgb(np.clip(I,0,1))
        else:
            subprocess.run([sys.executable,S+'toon.py',F+n+'.png',F+n+'.npz',F+n+'-k.png','1.15','.02']+e.split(),check=True,capture_output=True); a=rd(F+n+'-k.png'); k=np.where(r<.36,1.,.62)[...,None]; k=cv2.GaussianBlur(k.astype(np.float32),(0,0),.8)[...,None]; I=a[...,:3]*a[...,3:]+np.clip(c*1.05*k,0,1)*(1-a[...,3:])
        o[i//4*Q:(i//4+1)*Q,i%4*Q:(i%4+1)*Q]=cv2.resize(I.astype(np.float32),(Q,Q),interpolation=cv2.INTER_AREA)
    f=R+('vampire-faces.webp' if mode=='real' else 'vampire-faces-comic.webp'); im=Image.fromarray((np.clip(o,0,1)*255+.5).astype(np.uint8)); im.save(f,'WEBP',quality=82,method=6); im.save(S+'faces-%s.png'%mode); print(f,len(open(f,'rb').read())//1000,'KB')

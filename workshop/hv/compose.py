# title picture: compose.py real|comic scene.png green.png hero.png out.png
import sys,numpy as np; from PIL import Image; from scipy.ndimage import gaussian_filter as gf, label, zoom
mode,scn,grn,hero,out=sys.argv[1:6]; lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); srgb=lambda C:np.where(C<=.0031308,C*12.92,1.055*np.power(np.maximum(C,1e-9),1/2.4)-.055); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
A=lin(np.asarray(Image.open(scn).convert('RGB')).astype(np.float32)/255); G=np.asarray(Image.open(grn).convert('RGB')).astype(np.float32)/255; H,W=A.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
q=G[...,1]-np.maximum(G[...,0],G[...,2]); m=q>.5; l,n=label(m); big=np.zeros(n+1,bool); c=np.bincount(l.ravel()); big[1:]=c[1:]>250; big[0]=False; near=gf(big[l].astype(np.float32),1.2)>.02; sky=np.clip(q,0,1)*near; sky=ss(.08,.92,sky)
CX,CY,R=float(sys.argv[6]) if len(sys.argv)>6 else 800,float(sys.argv[7]) if len(sys.argv)>7 else 330,float(sys.argv[8]) if len(sys.argv)>8 else 345
mo=Image.open('/home/user/wizard-repo/vampire-moon.webp').convert('RGB'); k=2*R/(.976*mo.width); mw=int(mo.width*k); mo=lin(np.asarray(mo.resize((mw,mw),Image.LANCZOS)).astype(np.float32)/255)
M=np.zeros_like(A); x0,y0=int(CX-mw/2),int(CY-mw/2); a0,b0=max(0,x0),max(0,y0); a1,b1=min(W,x0+mw),min(H,y0+mw); M[b0:b1,a0:a1]=mo[b0-y0:b1-y0,a0-x0:a1-x0]
r=np.hypot(xx-CX,yy-CY)/R; disc=ss(1.003,.990,r)[...,None]
if mode=='real':
    M=M*np.array([2.1,1.35,1.05])+np.array([.05,.004,.002]); M=M*(1-.45*ss(.55,1.,r))[...,None]
    hz=np.exp(-np.maximum(r-1,0)*1.7)[...,None]; Sk=A*.40+np.array([.60,.050,.026])*hz*.46+np.array([.040,.005,.012]); Sk=Sk*(1-disc)+M*disc
    # thin clouds in front of the moon
    rg=np.random.RandomState(4); cl=np.zeros((H,W),np.float32)
    for o_,(sy,sx) in enumerate(((3,5),(6,11),(13,24),(27,50))): t=rg.rand(sy+3,sx+3).astype(np.float32); z=zoom(t,((H+2)/(sy+3),(W+2)/(sx+3)),order=3)[:H,:W]; cl+=z*.55**o_
    cl=(cl-cl.min())/(cl.max()-cl.min()); cl=ss(.50,.86,cl)*ss(1.6,.3,r)*(.35+.65*ss(H*.1,H*.5,yy)); Sk=Sk*(1-cl[...,None]*.58)+np.array([.20,.022,.020])*cl[...,None]*.55
    B=np.stack([gf(A[...,i],1.1) for i in range(3)],-1); B=B*np.array([.80,.66,.70])*(.86-.34*ss(H*.55,H,yy))[...,None]; fog=np.exp(-np.maximum(r-.75,0)*2.6)[...,None]*.20; B=B+np.array([.55,.055,.025])*fog
    k_=sky[...,None]; I=B*(1-k_)+Sk*k_; bl=np.stack([gf((I*(I.max(-1,keepdims=True)>.35))[...,i],16) for i in range(3)],-1); I=I+bl*.38
    I=I*(1-.42*ss(.62,1.25,np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2))))[...,None]
else:
    lu=M@np.array([.5,.4,.1]); lu=gf(lu,2.2); p=np.percentile(lu[(r<.95)],[22,58,86]); e=.012; st=ss(p[0]-e,p[0]+e,lu)*.33+ss(p[1]-e,p[1]+e,lu)*.33+ss(p[2]-e,p[2]+e,lu)*.34; pal=np.array([[.36,.022,.012],[.66,.055,.018],[.90,.135,.035],[1.,.30,.085]]); x=np.clip(st*3,0,2.999); i=x.astype(int); f=(x-i)[...,None]; M=pal[i]*(1-f)+pal[i+1]*f; M=M*(1-.35*ss(.86,.885,np.hypot((xx-CX+R*.10)/R,(yy-CY+R*.10)/R)))[...,None]
    Sk=np.array([.030,.010,.042])*np.ones_like(A); 
    for a,c_ in((2.15,(.060,.010,.040)),(1.72,(.120,.012,.034)),(1.36,(.24,.016,.022))): Sk=np.where((ss(a+.006,a-.006,r)>.5)[...,None],np.array(c_),Sk)
    st_=np.clip(A.max(-1)-.12,0,1)*3; Sk=Sk+np.array([1.,.9,.8])*(st_*(r>1.36))[...,None]; ed=ss(.012,.004,np.abs(r-1.))[...,None]; Sk=Sk*(1-disc)+M*disc; Sk=Sk*(1-ed*.9); k_=sky[...,None]; B=A*np.array([.92,.80,.90])*(1-.30*ss(H*.55,H,yy))[...,None]; I=B*(1-k_)+Sk*k_; I=I*(1-.35*ss(.70,1.25,np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2))))[...,None]
if hero!='-':
    h=np.asarray(Image.open(hero).convert('RGBA')).astype(np.float32)/255; al=h[...,3:]; C=lin(h[...,:3]); 
    if mode=='real': sh=gf(al[...,0],14)[...,None]; I=I*(1-.45*sh*(1-al)) ; I=I*(1-al)+C*al
    else: I=I*(1-al)+C*al
I=np.clip(I,0,1); o=srgb(I)+(np.random.RandomState(1).rand(H,W,1)-.5)/255*(1.5 if mode=='real' else 0); Image.fromarray((np.clip(o,0,1)*255+.5).astype(np.uint8)).save(out)

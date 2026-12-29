# puts the title picture together: comp.py BG.png FG.png OUT.png WIDTH
import sys, numpy as np; from PIL import Image, ImageFilter; from scipy.ndimage import gaussian_filter
S='/tmp/claude-0/s/419743353919/scratchpad/'; R='/home/user/vampiregames/'; BG,FG,OUT,W=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]); H=W*9//16; k=W/1600
def ld(f,wh=None): im=Image.open(f).convert('RGBA'); im=im if wh is None or im.size==wh else im.resize(wh,Image.LANCZOS); return np.asarray(im,np.float32)/255
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); enc=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); G=lambda a,s:gaussian_filter(a,(s*k,s*k,0)[:a.ndim]) if a.ndim==3 else gaussian_filter(a,s*k)
Y,X=np.mgrid[0:H,0:W]/k; bg=lin(ld(BG,(W,H))[...,:3]); bg=G(bg,2.6); pic=bg*1.0
def over(dst,src,a): return dst*(1-a[...,None])+src*a[...,None]
def person(n,cx,top,h,flip=False,gain=1.):
    global pic
    im=Image.open(f'{R}racing/{n}.webp').convert('RGBA'); im=im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im; hh=round(h*k); ww=round(hh*im.width/im.height); a=np.asarray(im,np.float32)/255; a[...,:3]*=a[...,3:]; a=np.stack([np.asarray(Image.fromarray(a[...,i]).resize((ww,hh),Image.LANCZOS)) for i in range(4)],-1); a=np.clip(a,0,1)
    x0,y0=round(cx*k-ww/2),round(top*k); F=np.zeros((H,W,4),np.float32); xa,xb=max(0,x0),min(W,x0+ww); ya,yb=max(0,y0),min(H,y0+hh); F[ya:yb,xa:xb]=a[ya-y0:yb-y0,xa-x0:xb-x0]; al=F[...,3]; c=lin(np.where(al[...,None]>.003,F[...,:3]/np.maximum(al[...,None],.003),0))
    fade=1-ss(520,760,Y)*.70; c=c*gain*fade[...,None]
    pic=pic*(1-.45*np.clip(G(al,26),0,1)[...,None]*(1-al[...,None])); glow=np.clip(G(1-al,5)-(1-al),0,1) # a thin edge of red moonlight
    side=np.clip(1-np.abs(X-800)/620,0,1)*ss(620,120,Y); c=c+(glow*side)[...,None]*np.array([.55,.12,.05]); pic=over(pic,c,al)
def cape(P,rim):
    "a dark cloth that falls from the shoulder, so that the portrait does not end in the air"
    global pic
    from PIL import ImageDraw; from scipy.interpolate import PchipInterpolator, CubicSpline
    q=np.array(P,float); t=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; u=np.linspace(0,t[-1],200); L=np.stack([PchipInterpolator(t,q[:,0])(u),PchipInterpolator(t,q[:,1])(u)],1); z=3; im=Image.new('L',(W*z,H*z)); ImageDraw.Draw(im).polygon([tuple(p*k*z) for p in L]+[(L[-1][0]*k*z,H*z+9),(L[0][0]*k*z,H*z+9)],fill=255); a=np.asarray(im.resize((W,H),Image.LANCZOS),np.float32)/255; a=G(a,1.2)
    d=np.clip(1-G(a,7),0,1)*a; fold=.5+.5*np.sin((X-L[0][0])/11+np.sin(Y/47)*1.3); c=np.array([.010,.005,.009])*(1+.9*fold[...,None])+(d*2.2)[...,None]*np.array(rim)+(np.clip(1-G(a,26),0,1)*a*fold*.5)[...,None]*np.array(rim); pic=pic*(1-.35*np.clip(G(a,22),0,1)[...,None]*(1-a[...,None])); pic=over(pic,c*(1-.6*ss(560,760,Y))[...,None],a)
def sparks(n,seed,ok,gain):
    global pic; rng=np.random.default_rng(seed); sp=np.zeros((H,W),np.float32)
    while n:
        x,y=rng.uniform(0,1600),rng.uniform(0,860); r=rng.uniform(.7,2.1); q=rng.uniform(.25,1.); e=rng.uniform(1.,1.9)
        if not ok(x,y): continue
        n-=1; x0,x1,y0,y1=[int(v*k) for v in (x-9,x+9,y-9,y+9)]; sl=(slice(max(0,y0),y1),slice(max(0,x0),x1)); sp[sl]+=q*np.exp(-(((X[sl]-x)/r)**2+((Y[sl]-y)/(r*e))**2))
    pic=pic+(sp*.9+G(sp,5)*1.6)[...,None]*np.array([1.,.40,.14])*gain
sparks(120,11,lambda x,y:True,1.)
cape([(470,452),(560,462),(640,500),(700,566),(738,660),(760,760)],(.42,.055,.03)); cape([(1140,460),(1010,474),(944,520),(900,590),(870,670),(850,760)],(.42,.055,.03)); person('vlad',352,-66,900); person('nocta',1256,-52,900)
f=ld(FG,(W,H)); al=f[...,3]; c=lin(np.where(al[...,None]>.003,f[...,:3],0)); sh=np.clip(G(al,30),0,1); c=c*1.24; pic=pic*(1-.55*sh[...,None]*(1-al[...,None])); pic=over(pic,c,al)
# glow, sparks, dark corners
br=np.clip(pic-.62,0,None); pic=pic+G(br,10)*.55+G(br,42)*.55; m=np.exp(-(((X-805)/330)**2+((Y-240)/300)**2)); pic=pic+(m*.05)[...,None]*np.array([1.,.22,.08])*(1-al[...,None]*.7)
v=1-.55*ss(.62,1.25,np.hypot((X-800)/900,(Y-430)/620)); pic=pic*v[...,None]
o=np.clip(enc(pic),0,1); o=np.clip(o+(o-.5)*.05*(1-np.abs(2*o-1)),0,1); Image.fromarray((o*255+.5).astype(np.uint8)).save(OUT); print(OUT,o.shape,o.mean().round(3))

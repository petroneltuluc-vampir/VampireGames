# from the rendered fronts to the pictures of the game: rain streaks, soot, moss, shade; colour (sRGB 8 bit) and second picture (relief x, relief y, gloss, glass)
import sys,os,numpy as np,cv2; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ct/'; sys.path.insert(0,S+'py')
def srgb(x): x=np.clip(x,0,1); return np.where(x<.0031308,x*12.92,1.055*x**(1/2.4)-.055)
def lin(x): x=np.asarray(x,np.float32); return np.where(x<.04045,x/12.92,((x+.055)/1.055)**2.4)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def pn(h,w,beta,seed,fx=1.,fy=1.): # seamless noise 0..1
    r=np.random.default_rng(seed); ky=np.fft.fftfreq(h)[:,None]*h*fy; kx=np.fft.rfftfreq(w)[None]*w*fx; k=np.hypot(kx,ky); k[0,0]=1; F=(r.normal(size=k.shape)+1j*r.normal(size=k.shape))*k**(-beta/2); F[0,0]=0; n=np.fft.irfft2(F,s=(h,w)); n=(n-n.mean())/n.std(); return .5+n*.2
def cellpic(name,seed=1,streak=.55,moss=.35,soot=.6,sat=.92,tile=True,gain=1.):
    d=np.load(S+'cells/'+name+'.npz'); a=d['alb'].astype(np.float32); N=d['nor'].astype(np.float32); m=d['msc'].astype(np.float32); z=d['dep'].astype(np.float32)[...,0]; h,w=z.shape; x0,x1,y0,y1=d['box']; ppm=w/(x1-x0); ao=np.clip(m[...,1],0,1); gl=np.clip(m[...,2],0,1)
    ln=np.linalg.norm(N,axis=-1,keepdims=True); N=np.where(ln>.2,N/np.maximum(ln,.2),[0,0,1.])
    # water runs down below every ledge
    r=max(1,int(.03*ppm)); above=np.roll(z,r,0) if tile else np.vstack([z[:1].repeat(r,0),z[:-r]]); led=np.clip((above-z-.02)/.10,0,1); led=led*(led>0); run=np.zeros_like(z); rows=range(h*2) if tile else range(h); c=np.zeros(w); dec=np.exp(-1/(.75*ppm)); hx=pn(4,w,1.2,seed+3)[0]; hx=np.clip((hx-.42)*3.2,0,1.6); hx=hx+np.clip((np.random.default_rng(seed).random(w)-.93)*12,0,1); hx=cv2.GaussianBlur(hx[None].astype(np.float32),(0,0),ppm*.006)[0]
    for i in rows:
        j=i%h; c=np.maximum(c*dec,led[j]*hx); 
        if i>=h or not tile: run[j]=c
    run=cv2.GaussianBlur(run.astype(np.float32),(0,0),ppm*.004); n1=pn(h,w,2.2,seed+9); n2=pn(h,w,1.1,seed+11); wallish=(1-gl)
    k=np.clip(run*(.5+n1),0,1)*streak*wallish; a=a*(1-k[...,None]*(1-np.array([.30,.27,.24])))
    # soot and damp in corners, moss on ledges and low places
    so=ss(.95,.35,ao)*soot*(.6+.8*n2)*wallish; a=a*(1-np.clip(so,0,1)[...,None]*(1-np.array([.36,.32,.28]))); up=ss(.35,.8,N[...,1]); mo=np.clip(up*ss(.45,.62,n1)+ss(.30,.08,(h-1-np.arange(h))[:,None]/h)*ss(.55,.7,n1*.6+n2*.4)*.5,0,1)*moss*wallish; a=a*(1-mo[...,None])+mo[...,None]*(a.mean(-1,keepdims=True)*np.array([.75,1.05,.45])*.7+np.array([.012,.02,.006]))
    a=a*(.80+.40*n1)[...,None]; g=a.mean(-1,keepdims=True); a=g+(a-g)*sat; a=a*(.30+.70*ao)[...,None]*gain
    gloss=1-np.clip(m[...,0],0,1); return a,N,gloss*(1-gl)+gl*.95,gl,z
def down(x,w,h): return cv2.resize(x.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)
def pics(a,N,g,gl,w,h):
    A=(srgb(down(a,w,h))*255+.5).astype(np.uint8); n=down(N,w//2,h//2); n/=np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-3); X=np.stack([n[...,0]*.5+.5,n[...,1]*.5+.5,down(g,w//2,h//2),down(gl,w//2,h//2)],-1); return A,(np.clip(X,0,1)*255+.5).astype(np.uint8)

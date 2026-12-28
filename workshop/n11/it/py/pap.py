# paints the sheets: paper with fibres and stains, print, handwriting, stamps, crayons
import os,math,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops; from scipy.ndimage import gaussian_filter as gf
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; IMG=S+'n11/it/img/'; REPO='/home/user/wizard-repo/'
HAND='la-belle-aurore-400'; ILKA='caveat-700'; TYPE='special-elite'; KID='gochi-hand-400'; MARK='permanent-marker'; ROM='cinzel'; FRAK='unifrakturcook'; PIR='pirata-one'; SANS='fjalla-one'; ART='limelight'; PLAY='playfair-display-sc'; APPLE='homemade-apple-400'
_f={}
def font(n,s):
    q=(n,int(s))
    if q not in _f: p=next(p for p in(S+'n11/fonts/'+n+'.ttf',S+'ct/fonts/'+n+'.ttf',n) if os.path.exists(p)); _f[q]=ImageFont.truetype(p,int(s))
    return _f[q]
hexc=lambda c:tuple(int(c.lstrip('#')[i:i+2],16) for i in(0,2,4)) if isinstance(c,str) else tuple(c)
def field(w,h,s,seed,an=1.): r=np.random.default_rng(seed); k=max(1,int(s/3)); a=r.standard_normal((h//k+8,w//k+8)); a=gf(a,(s/k*an,s/k)); a=(a-a.mean())/(a.std()+1e-9); return np.asarray(Image.fromarray(a.astype(np.float32)).resize((w,h),Image.BICUBIC))
def _one(A): # only the largest piece stays, no crumbs
    from scipy.ndimage import label
    l,n=label(A>60); return A if n<2 else A*(gf((l==1+np.argmax(np.bincount(l.ravel())[1:])).astype(np.float32),1.2)>.05)
class Pg:
    def __init__(s,w=750,h=1050,c='#efe5cd',seed=1,age=.35,fib=.02,edge=.5,clean=False):
        s.w,s.h,s.seed=w,h,seed; s.r=np.random.default_rng(seed); a=np.ones((h,w,3),np.float32)*np.array(hexc(c))/255
        if not clean:
            n=field(w,h,2.0,seed); m=field(w,h,60,seed+1); b=field(w,h,16,seed+2); y,x=np.mgrid[0:h,0:w]; e=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y))/min(w,h); q=np.exp(-e/.055)*edge*age*(1+.35*b)
            t=np.clip(.08*m+q,-.2,1)*age*1.6; a=a*(1+fib*n[...,None])*(1-np.clip(t,-.05,.8)[...,None]*np.array([.30,.48,.70]))
            for _ in range(int(age*8)): # stains
                cx,cy,R=s.r.uniform(0,w),s.r.uniform(0,h),s.r.uniform(.04,.13)*w; d=np.hypot(x-cx,(y-cy)*s.r.uniform(.8,1.2))/R+.10*b; a*=1-(np.exp(-((d-1)/.07)**2)*.10+np.clip(1-d,0,1)**.3*.05)[...,None]*np.array([.6,.9,1.3])*age*1.6
        s.im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).convert('RGBA'); s.d=ImageDraw.Draw(s.im)
    def lay(s,f,blur=0,alpha=1.,rough=0.,mode='over'): # paints on an own layer: soft edges, ink that did not take everywhere
        L=Image.new('RGBA',(s.w,s.h),(0,0,0,0)); f(ImageDraw.Draw(L),L); A=np.asarray(L.filter(ImageFilter.GaussianBlur(blur)) if blur else L).astype(np.float32)
        if rough: A=A.copy(); A[...,3]*=np.clip(.9+rough*field(s.w,s.h,1.6,s.seed+7)*.5+rough*field(s.w,s.h,18,s.seed+9)*.4,0,1)
        A=A.copy(); A[...,3]*=alpha; B=np.asarray(s.im).astype(np.float32); k=A[...,3:]/255
        if mode=='mul': B[...,:3]=B[...,:3]*(1-k+k*A[...,:3]/255)
        else: B[...,:3]=B[...,:3]*(1-k)+A[...,:3]*k
        s.im=Image.fromarray(np.clip(B,0,255).astype(np.uint8),'RGBA'); s.d=ImageDraw.Draw(s.im); return s
    def t(s,x,y,tx,size,f=TYPE,c='#2a2422',a='la',rot=0,al=.92,rough=.25,lead=1.3,sp=0,blur=.4,sw=0):
        def go(d,L):
            fo=font(f,size)
            if rot: T=Image.new('RGBA',(s.w*2,s.h*2),(0,0,0,0)); D=ImageDraw.Draw(T); [D.text((s.w,s.h+i*size*lead),l,font=fo,fill=hexc(c)+(255,),anchor=a,stroke_width=sw,stroke_fill=hexc(c)+(255,)) for i,l in enumerate(tx.split('\n'))]; T=T.rotate(rot,Image.BICUBIC,center=(s.w,s.h)); L.paste(T.crop((int(s.w-x),int(s.h-y),int(s.w-x)+s.w,int(s.h-y)+s.h)),(0,0))
            else:
                for i,l in enumerate(tx.split('\n')):
                    if sp:
                        X=x-(sum(fo.getlength(q)+sp for q in l)-sp)*{'l':0,'m':.5,'r':1}[a[0]]
                        for q in l: d.text((X,y+i*size*lead),q,font=fo,fill=hexc(c)+(255,),anchor='l'+a[1],stroke_width=sw,stroke_fill=hexc(c)+(255,)); X+=fo.getlength(q)+sp
                    else: d.text((x,y+i*size*lead),l,font=fo,fill=hexc(c)+(255,),anchor=a,stroke_width=sw,stroke_fill=hexc(c)+(255,))
        return s.lay(go,blur,al,rough)
    def para(s,x,y,w,tx,size,f=TYPE,lead=1.35,**k): # wraps words into a column; gives back the height where it ends
        fo=font(f,size); out=[]
        for q in tx.split('\n'):
            l=''
            for wd in q.split(' '):
                if fo.getlength((l+' '+wd).strip())>w and l: out.append(l); l=wd
                else: l=(l+' '+wd).strip()
            out.append(l)
        s.t(x,y,'\n'.join(out),size,f,lead=lead,**k); return y+len(out)*size*lead
    def line(s,P,c='#2a2422',w=3,al=.9,rough=.2,blur=.5,wob=0.,mode='over'):
        P=np.array(P,float)
        if wob: Q=[]; [Q.extend([P[i]+(P[i+1]-P[i])*t for t in np.linspace(0,1,12,endpoint=False)]) for i in range(len(P)-1)]; Q.append(P[-1]); P=np.array(Q)+np.stack([gf(s.r.standard_normal(len(Q)),2),gf(s.r.standard_normal(len(Q)),2)],-1)*wob
        return s.lay(lambda d,L:d.line([tuple(p) for p in P],fill=hexc(c)+(255,),width=int(w),joint='curve'),blur,al,rough,mode)
    def rect(s,x0,y0,x1,y1,c=None,o=None,w=2,al=1.,rough=0.,r=0,mode='over'): return s.lay(lambda d,L:d.rounded_rectangle((x0,y0,x1,y1),r,fill=hexc(c)+(255,) if c else None,outline=hexc(o)+(255,) if o else None,width=w),.4,al,rough,mode)
    def oval(s,x,y,rx,ry=None,c=None,o=None,w=3,al=1.,rough=0.): ry=ry or rx; return s.lay(lambda d,L:d.ellipse((x-rx,y-ry,x+rx,y+ry),fill=hexc(c)+(255,) if c else None,outline=hexc(o)+(255,) if o else None,width=w),.4,al,rough)
    def poly(s,P,c,al=1.,rough=0.,blur=.5): return s.lay(lambda d,L:d.polygon([tuple(p) for p in P],fill=hexc(c)+(255,)),blur,al,rough)
    def stamp(s,x,y,r,tx,sub='',c='#6a2fb0',rot=-14,al=.62,f=SANS):
        def go(d,L):
            T=Image.new('RGBA',(int(r*4),int(r*4)),(0,0,0,0)); D=ImageDraw.Draw(T); m=r*2; k=hexc(c)+(255,); D.ellipse((m-r,m-r,m+r,m+r),outline=k,width=max(3,int(r*.06))); D.ellipse((m-r*.82,m-r*.82,m+r*.82,m+r*.82),outline=k,width=max(2,int(r*.025))); D.text((m,m-(r*.10 if sub else 0)),tx,font=font(f,r*.42),fill=k,anchor='mm')
            if sub: D.text((m,m+r*.34),sub,font=font(f,r*.20),fill=k,anchor='mm')
            T=T.rotate(rot,Image.BICUBIC); L.paste(T,(int(x-m),int(y-m)))
        return s.lay(go,.6,al,.9)
    def bar(s,x,y,w,h,seed=3,c='#1c1a1c'): r=np.random.default_rng(seed); X=x; 
    def barcode(s,x,y,w,h,seed=3,c='#1c1a1c'):
        def go(d,L):
            r=np.random.default_rng(seed); X=x
            while X<x+w: q=r.integers(1,5)*w/180; d.rectangle((X,y,X+q,y+h),fill=hexc(c)+(255,)); X+=q+r.integers(1,5)*w/180
        return s.lay(go,.3,.95)
    def paste(s,im,x,y,w=None,h=None,rot=0,al=1.): # another picture on the sheet
        im=im.convert('RGBA'); im=im.resize((int(w or im.width),int(h or im.height)),Image.LANCZOS)
        if al<1: a=np.asarray(im).copy(); a[...,3]=(a[...,3]*al).astype(np.uint8); im=Image.fromarray(a)
        if rot: im=im.rotate(rot,Image.BICUBIC,expand=True)
        s.im.alpha_composite(im,(int(x),int(y))) if x>=0 and y>=0 else s.im.paste(im,(int(x),int(y)),im); s.d=ImageDraw.Draw(s.im); return s
    def tear(s,side='r',at=1.,amp=.02,seed=5,burn=0.): # torn or burned edge: what is beyond is gone
        a=np.asarray(s.im).astype(np.float32).copy(); y,x=np.mgrid[0:s.h,0:s.w]; q={'r':x/s.w,'l':1-x/s.w,'b':y/s.h,'t':1-y/s.h}[side]; e=(field(s.w,s.h,26,seed)*.6+field(s.w,s.h,7,seed+1)*.35+field(s.w,s.h,2.2,seed+2)*.12)*amp; d=at-q+e
        if burn: k=np.clip(d/burn,0,1); k7=(k**.7)[...,None]; a[...,:3]*=k7*(1-(1-k7)*np.array([0,.35,.6]))+(1-k7)*np.array([.05,.035,.03]); g=np.exp(-((d-.004)/.006)**2); a[...,:3]=a[...,:3]*(1-g[...,None]*.6)+np.array([255,120,30])*g[...,None]*.6*(field(s.w,s.h,14,seed+4)>.2)[...,None]
        else: f=np.exp(-np.clip(d,0,1)/.006)[...,None]; a[...,:3]=a[...,:3]*(1-f*.8)+np.array([250,246,236])*f*.8
        a[...,3]*=np.clip(d*s.w/1.5+.5,0,1); a[...,3]=_one(a[...,3]); s.im=Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA'); s.d=ImageDraw.Draw(s.im); return s
    def crayon(s,P,c,w=14,al=.9,fill=False,seed=0): # wax crayon: rough, with gaps where the paper is low
        def go(d,L):
            r=np.random.default_rng(seed+int(abs(P[0][0]))); k=hexc(c)+(255,)
            if fill:
                X=np.array(P); x0,y0=X.min(0); x1,y1=X.max(0); M=Image.new('L',(s.w,s.h),0); ImageDraw.Draw(M).polygon([tuple(p) for p in P],fill=255); q=[]; n=int((x1-x0+y1-y0)/(w*.60))+1
                for i in range(n+1): t=i*w*.60; q+=[(x0+t+r.uniform(-w,w)*.25,y0-w),(x0+t-(y1-y0)+r.uniform(-w,w)*.25,y1+w)] if i%2 else [(x0+t-(y1-y0),y1+w),(x0+t,y0-w)]
                d.line(q,fill=k,width=int(w*.9),joint='curve'); L.putalpha(ImageChops.multiply(L.getchannel('A'),M.filter(ImageFilter.GaussianBlur(2))))
            else:
                Q=[]; X=np.array(P,float); [Q.extend([X[i]+(X[i+1]-X[i])*t for t in np.linspace(0,1,10,endpoint=False)]) for i in range(len(X)-1)]; Q.append(X[-1]); Q=np.array(Q)+np.stack([gf(r.standard_normal(len(Q)),2),gf(r.standard_normal(len(Q)),2)],-1)*w*.35; d.line([tuple(p) for p in Q],fill=k,width=int(w),joint='curve'); [d.ellipse((p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2),fill=k) for p in(Q[0],Q[-1])]
        return s.lay(go,.6,al,.75)
    def folds(s,H=(),V=(),k=.16): # light and dark next to a crease
        a=np.asarray(s.im).astype(np.float32).copy(); y,x=np.mgrid[0:s.h,0:s.w]
        for q in H: d=(y/s.h-q)*s.h; a[...,:3]*=(1-k*np.exp(-np.clip(d,0,1e9)/16)*(d>=0)+k*.5*np.exp(-np.clip(-d,0,1e9)/12)*(d<0))[...,None]
        for q in V: d=(x/s.w-q)*s.w; a[...,:3]*=(1-k*np.exp(-np.clip(d,0,1e9)/16)*(d>=0)+k*.5*np.exp(-np.clip(-d,0,1e9)/12)*(d<0))[...,None]
        s.im=Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA'); s.d=ImageDraw.Draw(s.im); return s
    def save(s,n): s.im.save(IMG+n+'.png'); return n+'.png'
_F={}
def face(n,style=''): # the portraits of the game
    L=['me','ilka','emil','ada','mira','nero','vesper','grigore','varga','drac','eye','radio']; im=_F.setdefault(style,Image.open(REPO+f'vampire-faces{style}.webp').convert('RGB')); w,h=im.width//4,im.height//3; i=L.index(n); return im.crop((i%4*w,i//4*h,i%4*w+w,i//4*h+h))
def tone(im,k=1.,c=1.,gray=0.,tint=None,g=1.): a=np.asarray(im.convert('RGB')).astype(np.float32)/255; l=(a@[.3,.59,.11])[...,None]; a=a*(1-gray)+l*gray; a=np.clip((a-.5)*c+.5,0,1)**g*k; a=a if tint is None else a*(np.array(hexc(tint))/255); return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
def soft(im,r=.08): # fades out towards its edges
    im=im.convert('RGBA'); w,h=im.size; y,x=np.mgrid[0:h,0:w]; e=np.minimum(np.minimum(x,w-1-x)/w,np.minimum(y,h-1-y)/h)/r; a=np.asarray(im).copy(); a[...,3]=(np.clip(e,0,1)**.8*255).astype(np.uint8); return Image.fromarray(a)

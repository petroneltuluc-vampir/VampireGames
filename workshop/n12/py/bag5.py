# the blood bag with the name on it: bag(K) builds it around the origin, front to +z. K = the workshop module (kit)
import os,sys,math,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'
def label(path,name='Vlad',w=900,h=860,seed=3):
    r=np.random.default_rng(seed); F=lambda n,s:ImageFont.truetype(next(p for p in(S+'n11/fonts/'+n+'.ttf',S+'ct/fonts/'+n+'.ttf') if os.path.exists(p)),s); im=Image.new('RGB',(w,h),(243,239,228)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,w,170),fill=(176,22,30)); d.text((250,88),'BLOOD',font=F('fjalla-one',136),fill=(250,244,236),anchor='lm'); d.polygon([(130,22),(182,100),(188,122),(172,146),(130,156),(88,146),(72,122),(78,100)],fill=(250,244,236)); d.ellipse((74,68,186,156),fill=(250,244,236)); d.text((w-42,88),'450 ml',font=F('fjalla-one',62),fill=(250,214,206),anchor='rm')
    d.text((44,214),'for:',font=F('special-elite',58),fill=(70,64,62),anchor='lm'); d.line((44,618,w-44,618),fill=(120,112,106),width=5)
    T=Image.new('L',(w,h),0); t=ImageDraw.Draw(T); t.text((w/2+18,436),name,font=F('caveat-700',470),fill=255,anchor='mm',stroke_width=7,stroke_fill=255); T=T.rotate(4,Image.BICUBIC,center=(w/2,430)).filter(ImageFilter.GaussianBlur(1.1)); a=np.asarray(T).astype(np.float32)/255; n=np.asarray(Image.fromarray((r.random((h//9,w//9))*255).astype(np.uint8)).resize((w,h),Image.BICUBIC)).astype(np.float32)/255; a=a*(.90+.16*n); a=np.clip(a,0,1)[...,None]
    x=50 # stripes for the scanner
    while x<520: q=int(r.integers(5,17)); d.rectangle((x,662,x+q,804),fill=(40,38,40)); x+=q+int(r.integers(6,15))
    d.text((w-44,700),'night shift',font=F('special-elite',50),fill=(80,74,72),anchor='rm'); d.text((w-44,768),'No. 1',font=F('special-elite',50),fill=(80,74,72),anchor='rm')
    A=np.asarray(im).astype(np.float32); A=A*(1-a)+np.array([24,34,92],np.float32)*a; g=np.asarray(Image.fromarray((r.random((h//40,w//40))*255).astype(np.uint8)).resize((w,h),Image.BICUBIC)).astype(np.float32)/255; A*=(1-.07*g[...,None]*np.array([.6,1,1.5])); Image.fromarray(np.clip(A,0,255).astype(np.uint8)).save(path)
def mats(K,level):
    G=K.G; g=G('blood'); p=g.pos(); z=g.n('ShaderNodeSeparateXYZ',Vector=p).outputs['Y']; n=g.noise(p,3.2,3.,.55); b=g.mix(g.map(n,.3,.7,0,1),(.085,.0012,.003),(.17,.003,.006)); nm=g.bump(g.noise(p,6.,3.,.5),.10,.02)
    f=g.pbr(base=b,rough=.16,spec=.5,coat=1.,coatrough=.05,normal=nm); tl=g.n('ShaderNodeBsdfTranslucent',Color=(.62,.012,.012,1)).outputs[0]; blood=g.n('ShaderNodeMixShader',i0=.34,i1=f,i2=tl).outputs[0]
    foil=g.pbr(base=(.55,.36,.34),rough=.14,spec=.5,coat=1.,coatrough=.05,normal=nm); tr=g.n('ShaderNodeBsdfTransparent',Color=(.92,.84,.82,1)).outputs[0]; foil=g.n('ShaderNodeMixShader',i0=.52,i1=foil,i2=tr).outputs[0]
    return g.out(g.n('ShaderNodeMixShader',i0=g.ss(level-.012,level+.012,g.add(z,g.mul(n,.02))),i1=blood,i2=foil).outputs[0])
def bag(K,w=1.5,h=2.05,T=.30,png=None,fill=.70,seed=2):
    png=png or S+'n12/p/wk/label.png'; os.path.exists(png) or label(png); r=np.random.default_rng(seed); ph=r.uniform(0,6.28,6); lv=-h/2+h*fill; M=mats(K,lv)
    def z(u,v): X=np.abs(2*u-1); Y=2*v-1; q=np.clip(1-X**3.4,0,1)**.55*np.clip(1-np.abs(Y)**5,0,1)**.55; return T*q*(.58+.42*(1-v)**.8)*(1+.055*np.sin(9*u+ph[0]+3*v)+.045*np.sin(13*v+ph[1]+5*u)+.03*np.sin(23*u-17*v+ph[2]))
    def xy(u,v): X=2*u-1; Y=2*v-1; k=1-.085*(X**2)**1.2*(Y**2)**4; return X*k*w/2*.93,Y*(1-.075*(Y**2)**1.2*(X**2)**4)*h/2*.93
    for s in(1,-1): K.grid(lambda u,v,s=s:(xy(u if s>0 else 1-u,v)[0],xy(u if s>0 else 1-u,v)[1],s*z(u if s>0 else 1-u,v)),56,72,M,smooth=80)
    F=K.solid('#c9aaa2',.22,coat=.8,dirt=.15,bump=0.); K.plate(K.rrect(w,h,.17),.022,F,b=.008,holes=(K.rrect(w*.86,h*.875,.12),)) # the welded edge
    K.box(w*.80,.17,.026,F,r=.01,y=h/2+.03); K.box(.30,.07,.034,K.solid('#2a1a1c',.7),r=.012,y=h/2+.045) # slit for the hook
    L=lambda u,v:(xy(.115+.77*u,.10+.605*v)[0],xy(.115+.77*u,.10+.605*v)[1],z(.115+.77*u,.10+.605*v)+.012); K.grid(L,40,40,K.pmat(png,rough=.55,coat=.15,back=None,bump=.05),smooth=80)
    P=K.solid('#d8c8c0',.3,coat=.6,dirt=.2,bump=0.); R=K.solid('#7a0a12',.22,coat=.9,dirt=.1,bump=0.)
    for x,l,m in((-.36,.20,P),(0,.26,R),(.36,.20,P)): K.cyl(.060,l,m,x=x,y=-h/2-l/2+.05,seg=32); K.cyl(.082,.06,m,x=x,y=-h/2-l+.07,seg=32)
    return (0,-h/2-.24,0)

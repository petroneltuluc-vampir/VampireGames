# wall surfaces, 3.0 x 3.2 m, seamless on all sides: colour (linear), height (m), roughness.  tex.py [name ...]
import numpy as np, sys, os
from scipy.ndimage import gaussian_filter, map_coordinates
from PIL import Image
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; OUT=S+'ct/tex/'; TX=S+'city/osm/textures/cc0textures/'
W,H=3.0,3.2; NX=1920; PX=NX/W; NY=int(round(H*PX)); PXM=1/PX
Y,X=np.mgrid[0:NY,0:NX].astype(np.float32); X=(X+.5)*PXM; Y=H-(Y+.5)*PXM # y up
def hexl(h,k=1.): h=h.lstrip('#'); c=np.array([int(h[i:i+2],16)/255 for i in (0,2,4)]); return (np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)*k).astype(np.float32)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def pn(lo,hi,beta=1.,seed=0,aniso=(1,1)):
    "seamless noise with waves between lo and hi metres; mean 0, spread 1"
    r=np.random.default_rng(seed); f=np.fft.rfft2(r.standard_normal((NY,NX),dtype=np.float32)); ky=np.fft.fftfreq(NY,PXM)[:,None]*aniso[1]; kx=np.fft.rfftfreq(NX,PXM)[None]*aniso[0]; k=np.sqrt(kx*kx+ky*ky)+1e-9; w=k**(-beta-.0)*ss(1/hi*.5,1/hi,k)*(1-ss(1/lo,2/lo,k)); w[0,0]=0; a=np.fft.irfft2(f*w,s=(NY,NX)).astype(np.float32); a-=a.mean(); return a/(a.std()+1e-9)
def fb(seed,big=1.5,small=.01,beta=1.25,aniso=(1,1)): return pn(small,big,beta,seed,aniso)
def h1(i,s=0): i=np.asarray(i,np.int64); n=(i*374761393+s*668265263+1013904223)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; n^=n>>16; return ((n&0xffffff)/16777216.).astype(np.float32)
def h2(i,j,s=0): return h1(np.asarray(i,np.int64)*7919+np.asarray(j,np.int64)*104729,s)
def blur(a,m): return gaussian_filter(a,m*PX,mode='wrap')
def warp(a,dx,dy): 
    yy,xx=np.mgrid[0:NY,0:NX].astype(np.float32); return map_coordinates(a,[yy+dy*PX,xx+dx*PX],order=1,mode='grid-wrap')
_ph={}
def photo(name,size,kind='Color',at=(0,0)):
    "a photographed material repeated every 'size' metres (3/size and 3.2/size should be whole numbers); linear light"
    a=np.asarray(Image.open(TX+f'{name}/{name}_{kind}.jpg').convert('RGB'),np.float32)/255; w,h=size; u=((X+at[0])/w%1)*a.shape[1]-.5; v=((-(Y+at[1]))/h%1)*a.shape[0]-.5; s=max(1.,a.shape[1]/w*PXM)
    if s>1.3: a=gaussian_filter(a,(s*.4,s*.4,0),mode='wrap')
    o=np.stack([map_coordinates(a[...,c],[v,u],order=1,mode='grid-wrap') for c in range(3)],-1); return o if kind!='Color' else np.where(o<=.04045,o/12.92,((o+.055)/1.055)**2.4)
def rel(a,m=.4): "brightness of a photo without its slow changes: about 1"; l=a.mean(-1) if a.ndim==3 else a; return l/np.maximum(blur(l,m),1e-4)
def pal(t,cols): "t 0..1 through a list of colours"; C=np.stack(cols); x=np.clip(t,0,.99999)*(len(C)-1); i=x.astype(int); f=(x-i)[...,None]; return C[i]*(1-f)+C[np.minimum(i+1,len(C)-1)]*f
def save(name,col,hgt,rough,ao=None,**k):
    g0=(np.roll(hgt,-1,1)-np.roll(hgt,1,1))/(2*PXM); g1=-(np.roll(hgt,-1,0)-np.roll(hgt,1,0))/(2*PXM); l=np.sqrt(g0*g0+g1*g1+1); N=np.stack([-g0/l,-g1/l,1/l],-1)
    if ao is None: ao=np.clip(1-np.maximum(blur(hgt,.008)-hgt,0)*46,.25,1)*np.clip(1-np.maximum(blur(hgt,.035)-hgt,0)*16,.4,1)
    np.savez(OUT+name+'.npz',col=np.clip(col,0,1).astype(np.float16),nor=N.astype(np.float16),rough=np.clip(rough,0,1).astype(np.float16),ao=ao.astype(np.float16),hgt=hgt.astype(np.float32),**k)
    c=np.clip(col*ao[...,None]*np.clip(.45+.65*(N@np.array([-.45,.62,.64],np.float32)),0,2)[...,None],0,1); s=np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055); Image.fromarray((s*255).astype(np.uint8)).resize((NX//2,NY//2),Image.LANCZOS).save(OUT+name+'.png'); print(name,'ok',flush=True)
# ---- masonry: rows of blocks. returns distance to the joint (m), id of the block, place inside it
def rows(nr,layout,seed,wob=.0016):
    "layout(r) -> list of joint positions in metres, 0..3"
    w1=pn(.03,.5,1.2,seed+91)*wob; w2=pn(.03,.5,1.2,seed+92)*wob; x=(X+w1)%W; y=(Y+w2)%H; rh=H/nr; r=np.minimum((y/rh).astype(int),nr-1); fy=y-r*rh; dy=np.minimum(fy,rh-fy); dx=np.zeros_like(x); idd=np.zeros(x.shape,np.int64); u=np.zeros_like(x); bw=np.zeros_like(x)
    for q in range(nr):
        m=r==q; J=np.sort(np.asarray(layout(q),float)%W); xs=x[m]; k=np.searchsorted(J,xs,side='right')-1; a=J[k]; a=np.where(k<0,J[-1]-W,a); b=np.where(k<0,J[0],J[(k+1)%len(J)]+np.where(k+1>=len(J),W,0)); dx[m]=np.minimum(xs-a,b-xs); u[m]=(xs-a)/(b-a); bw[m]=b-a; idd[m]=q*1000+(k%len(J))
    return dx,dy,idd,u,fy/rh,bw,r
def rrect(dx,dy,r): "distance inward from the edge of a block with round corners"; ax=np.maximum(r-dx,0); ay=np.maximum(r-dy,0); return np.where((ax>0)&(ay>0),r-np.sqrt(ax*ax+ay*ay),np.minimum(dx,dy))
def brick(name,seed,cols,mortar,bond='flemish',nr=42,joint=.0095,depth=.007,soot=.5,salt=.35,worn=1.,rough=.86,var=1.):
    def lay(q):
        if bond=='flemish': o=(q%2)*.1875+(h1(q,seed)-.5)*.012; L=[]; [L.extend([o+i*.375,o+i*.375+.25]) for i in range(8)]; return L
        if bond=='english': return [i*.125+(h1(q,seed)-.5)*.01 for i in range(24)] if q%4==0 else [(q%2)*.125+i*.25+(h1(q,seed)-.5)*.014 for i in range(12)]
        return [(q%2)*.125+i*.25+(h1(q,seed)-.5)*.02 for i in range(12)]
    dx,dy,i,u,v,bw,r=rows(nr,lay,seed); n0=fb(seed+1,.09,.004,1.); n1=fb(seed+2,.6,.02,1.2); n2=fb(seed+3,2.,.1,1.4); n3=pn(.002,.012,.6,seed+4)
    d=rrect(dx,dy,.007)-joint/2-np.maximum(n0,0)*.0011*worn; chip=ss(1.2,2.6,n0+(h1(i,seed+5)-.5)*1.6)*ss(.022,.004,d)*.006*worn; d2=d-chip
    k1,k2,k3=h1(i,seed+6),h1(i,seed+7),h1(i,seed+8); up=ss(-.001,.0042,d2); tilt=(u-.5)*(k2-.5)*.0040+(v-.5)*(k3-.5)*.0030
    hb=(k1-.5)*.0032+tilt+n0*.00042+n3*.00020-chip*.4; pit=ss(1.5,2.4,pn(.004,.02,.4,seed+9))*.0016; hb-=pit; hm=-depth+n0*.0009+n3*.0005+ss(-.5,2.5,n1)*.0020; hgt=hm*(1-up)+hb*up
    t=np.clip(k1*.86+.07+(n1*.055+n0*.030)*var,0,1); c=pal(t,cols); c*=(1+.10*n0*.6+.05*n3)[...,None]; dark=ss(.86,.93,k2); c=c*(1-.42*dark[...,None]); 
    m=mortar*(1+.10*n0+.07*n3)[...,None]*np.clip(1+.16*n2,.5,1.4)[...,None]; col=m*(1-up[...,None])+c*up[...,None]
    s=ss(-.2,2.2,n2+.35*n1)*soot; col=col*(1-.62*s[...,None]); e=ss(1.0,2.4,fb(seed+11,.9,.02,1.3)+.25*n0)*salt; col=col*(1-e[...,None]*.6)+hexl('#c9c0b2')*e[...,None]*.6
    save(name,col,hgt,rough-.10*k3*up+.05*(1-up),up=up.astype(np.float16))
def ashlar(name,seed,cols,joint_c,nr=8,lens=(.55,.95),joint=.007,depth=.009,chamfer=.0,rock=.0025,soot=.45,ph=('Concrete034',(1.5,.8)),rough=.82,rust=0.):
    def lay(q):
        g=np.random.default_rng(seed*100+q); L=[]; x=g.uniform(0,.5); a=x
        while x<a+W-.30: L.append(x); x+=g.uniform(*lens)
        L=np.array(L); e=(a+W)-L[-1]; 
        if e<lens[0]*.7: L=L[:-1]; 
        s=W/((a+W-L[0])) ; return L
    dx,dy,i,u,v,bw,r=rows(nr,lay,seed,.0022); n0=fb(seed+1,.08,.004,1.); n1=fb(seed+2,.5,.012,1.15); n2=fb(seed+3,2.,.1,1.4); n3=pn(.002,.010,.6,seed+4); g=rel(photo(ph[0],ph[1]),.12)
    d=rrect(dx,dy,.010)-joint/2-np.maximum(n0,0)*.0016; chip=ss(1.3,2.8,n1+n0*.4)*ss(.05,.006,d)*.012; d2=d-chip; k1,k2,k3=h1(i,seed+6),h1(i,seed+7),h1(i,seed+8); up=ss(-.001,.005,d2)
    face=ss(0,chamfer,d)*rock*4.6 if chamfer else 0.; mar=ss(.018,.030,d) # a tooled margin round a rougher face
    fine=np.sin((X*.83+Y*.55)*2*np.pi/.0105+n1*2.5)*.00022*ss(.35,.6,k3); hb=(k1-.5)*.0030+n0*.00050+n3*.00022+n1*rock*(.35+.65*mar)*(1. if rock else 0)+fine-chip*.5+face; hgt=(-depth+n0*.0010)*(1-up)+hb*up
    t=np.clip(k1*.8+.1+n1*.07,0,1); c=pal(t,cols)*(g**.9)[...,None]*(1+.05*n0+.035*n3)[...,None]; c*=(1-.16*ss(.5,2.2,n1))[...,None]; col=joint_c*(1+.1*n0)[...,None]*(1-up[...,None])+c*up[...,None]; s=ss(-.3,2.1,n2+.3*n1)*soot; col=col*(1-.6*s[...,None]); e=ss(1.3,2.6,fb(seed+11,.7,.02,1.2))*.5*rust; col=col*(1-e[...,None]*.5)+hexl('#7a5a3a')*e[...,None]*.5
    save(name,col,hgt,rough-.06*k2,up=up.astype(np.float16))
def plaster(name,seed,cols,under,patch=1.45,crack=1.,ph=('Plaster002',(1.5,1.6)),rough=.90,soot=.5,bands=()):
    b=np.load(OUT+under+'.npz'); n0=fb(seed+1,.10,.004,1.); n1=fb(seed+2,.8,.012,1.3); n2=fb(seed+3,2.2,.08,1.5); n3=pn(.002,.012,.6,seed+4); g=photo(*ph); gr=rel(g,.15)
    f=fb(seed+5,1.3,.012,1.55)+.10*n0; f=(f-f.mean())/f.std(); edge=(patch-f)*.05; on=ss(-.0015,.0015,edge) # plaster still there: 1
    # cracks: borders of big warped cells, only here and there
    rg=np.random.default_rng(seed); P=rg.uniform(0,1,(16,2))*[W,H]; xx=X+n1*.035+n0*.004; yy=Y+fb(seed+6,.8,.02,1.3)*.035; D=np.full((2,)+X.shape,9.,np.float32)
    for p in P:
        q=np.hypot((xx-p[0]+W/2)%W-W/2,(yy-p[1]+H/2)%H-H/2); lo=np.minimum(D[0],q); D[1]=np.minimum(D[1],np.maximum(D[0],q)); D[0]=lo
    cr=ss(.0042,.0008,(D[1]-D[0]))*ss(-.1,.9,fb(seed+7,1.2,.1,1.4))*crack; near=ss(.10,.0,edge)*on; cr=np.maximum(cr,ss(.0030,.0006,np.abs(fb(seed+8,.35,.02,1.3))*.02)*near*ss(.2,.8,fb(seed+9,.6,.05,1.3)))
    hp=.016+n1*.0014+n2*.0018+n0*.00035+n3*.00018-cr*.0050+near*.0016; hu=b['hgt'].astype(np.float32); hgt=hp*on+hu*(1-on); t=np.clip(.5+.16*n2+.10*n1,0,1); c=pal(t,cols)*(gr**1.2)[...,None]*(1+.035*n0+.02*n3)[...,None]; c*=(1-.75*cr)[...,None]; pale=ss(.035,.004,edge)*on; c=c*(1-pale[...,None]*.40)+hexl('#c8bca6')*pale[...,None]*.40
    s=ss(-.2,2.2,n2*.8+.4*n1)*soot; c=c*(1-.55*s[...,None]); col=c*on[...,None]+b['col'].astype(np.float32)*1.05*(1-on[...,None]); ao=np.clip(1-np.maximum(blur(hgt,.008)-hgt,0)*46,.25,1)*np.clip(1-np.maximum(blur(hgt,.03)-hgt,0)*22,.35,1)
    save(name,col,hgt,rough*on+.9*(1-on)-.05*ss(0,2,n2),ao,on=on.astype(np.float16))
J={
 'b0':lambda:brick('b0',11,[hexl(c) for c in('#46231f','#6a352c','#804436','#91513e','#a3664e')],hexl('#8f8170'),'flemish',soot=.55,salt=.30),
 'b3':lambda:brick('b3',23,[hexl(c) for c in('#2c2023','#46302e','#5a3a33','#6a4437','#7a5644')],hexl('#4a4340'),'english',soot=.5,salt=.18),
 's1':lambda:ashlar('s1',31,[hexl(c) for c in('#8b8577','#a29b8b','#b0a996','#bdb6a4')],hexl('#5e584e'),nr=8,soot=.55,rock=.0008),
 's5':lambda:ashlar('s5',47,[hexl(c) for c in('#57504a','#6b6156','#7d7060','#8c7d69')],hexl('#38332f'),nr=10,lens=(.38,.72),joint=.010,depth=.014,rock=.0030,soot=.6,rust=.6),
 'p2':lambda:plaster('p2',53,[hexl(c) for c in('#8f6a3a','#b08a4e','#c39b5c','#cfab70')],'b0',patch=1.55,soot=.55),
 'p4':lambda:plaster('p4',67,[hexl(c) for c in('#968b75','#b3a78e','#c4b99f','#d0c6ad')],'b3',patch=1.75,crack=.8,soot=.6),
}
if __name__=='__main__':
    for n in (sys.argv[1:] or J): J[n]()

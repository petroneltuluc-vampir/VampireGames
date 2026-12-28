# drawn with numbers: cloth, bark, church windows, neon signs  -> ct/extra/<name>.npz (A 512 sRGB, X 256: relief x, relief y, gloss, light mask)
import sys,os,math; from post import *; from PIL import Image,ImageDraw,ImageFont
EX=S+'extra/'; FONT=S+'fonts/'; PI=math.pi
def save(n,a,h=None,k=1.,m=None,g=None,N=None):
    A=(srgb(down(a,512,512))*255+.5).astype(np.uint8); X=np.zeros((256,256,4),np.float32); X[...,:2]=.5; X[...,2]=.2 if g is None else down(np.broadcast_to(g,a.shape[:2]),256,256)
    if h is not None: gx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*k; gy=-(np.roll(h,-1,0)-np.roll(h,1,0))*.5*k; l=np.sqrt(gx*gx+gy*gy+1); N=np.stack([-gx/l,-gy/l,1/l],-1)
    if N is not None: X[...,:2]=down(N,256,256)[...,:2]*.5+.5
    X[...,3]=1. if m is None else down(m,256,256); np.savez(EX+n+'.npz',A=A,X=(np.clip(X,0,1)*255+.5).astype(np.uint8)); cv2.imwrite(EX+n+'.jpg',np.concatenate([A,cv2.resize((np.clip(X[...,[0,1,3]],0,1)*255).astype(np.uint8),(512,512))],1)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,90])
def canvas():
    n=1024; y,x=np.mgrid[0:n,0:n].astype(np.float32)/n; wv=.5+.25*np.sin(x*2*PI*170)*np.cos(y*2*PI*170)+.12*(pn(n,n,.3,1)-.5)*4; big=pn(n,n,2.6,2); mid=pn(n,n,1.6,3); fold=np.abs(np.sin(PI*(x*2+.35*(pn(n,n,3.,5)-.5)))); st=ss(.60,.72,pn(n,n,2.,7)); seam=ss(.010,.004,np.abs((x*2+.5)%1-.5)); stitch=ss(.0035,.0015,np.abs(np.abs((x*2+.5)%1-.5)-.018))*(((y*64)%1)<.62)
    c=(.60+.16*(mid-.5)*4*.4+.05*(wv-.5))[...,None]*np.array([1.,.96,.88]); c*=(1-.30*st[...,None]*np.array([.7,.9,1.])); c*=(1-.35*ss(.62,.80,big)[...,None]); c*=(1-.28*seam[...,None]); c=c*(1-stitch[...,None]*.35); drip=pn(8,n,1.1,9)[0]; run=ss(.60,.74,drip)[None]*(.4+.6*pn(n,n,1.8,10)); c*=(1-.30*run[...,None]); h=big*26+mid*5+wv*.8+seam*2.; save('canvas',c,h,1.)
def bark(): # long plates with deep furrows between them
    from scipy.spatial import cKDTree
    n=1024; y,x=np.mgrid[0:n,0:n].astype(np.float32)/n; r=np.random.default_rng(21); sm=lambda q,b,k:np.clip((pn(n,n,b,q)-.5)*k,-.5,.5); w1=sm(31,4.,1.); w2=sm(32,4.,1.); w3=sm(33,2.8,1.); k=4.6; m=84; P=np.c_[r.random(m),r.random(m)*(1/k)]; X=(x+w1*.20+w3*.034)%1; Y=((y+w2*.16+w3*.10)%1)/k; d,i=cKDTree(P,boxsize=[1.,1/k]).query(np.stack([X,Y],-1).reshape(-1,2),k=2,workers=2); d=d.reshape(n,n,2); i=i[:,0].reshape(n,n); e=d[...,1]-d[...,0]+w3*.006; pl=ss(.0018,.0095,e); kk=r.random(m)[i]
    g=pn(n,n,1.5,34,1.,9.); f=pn(n,n,1.,35); lines=ss(.42,.30,g)*pl; crk=ss(.0016,.0006,np.abs(sm(36,2.6,1.)+w1*.2)*.05)*pl; h=pl*15*(.7+.6*kk)+np.minimum(e*260,6)-lines*5-crk*7+(f-.5)*3
    c=np.array([.016,.011,.009])*(1-pl[...,None])+pl[...,None]*(np.array([.205,.165,.140])*(.66+.60*kk)[...,None]*(.70+.55*g)[...,None]*(.80+.4*f)[...,None]); c*=(1-.55*lines[...,None])*(1-.7*crk[...,None])*(.62+.38*ss(.006,.030,e))[...,None]; mo=ss(.60,.72,pn(n,n,2.4,37))*pl; c=c*(1-.45*mo[...,None])+.45*mo[...,None]*np.array([.105,.130,.060])*(.6+.8*f)[...,None]; save('bark',c*1.6,h,1.)
JEW=['#8c1020','#c01f2c','#5a1030','#1c3f8c','#2f6ac0','#15305e','#1f6a4a','#3b8f5a','#c98a22','#e8b84a','#6a2a86','#9a4ab0']
def hx(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in(0,2,4)])
class Glass: # coloured panes between lead lines; every pane gets its own tone afterwards
    def __init__(s,w,h,seed): s.w,s.h=w,h; s.c=Image.new('RGB',(w,h),(20,24,60)); s.l=Image.new('L',(w,h)); s.st=Image.new('L',(w,h)); s.d=ImageDraw.Draw(s.c); s.e=ImageDraw.Draw(s.l); s.f=ImageDraw.Draw(s.st); s.r=np.random.default_rng(seed); s.t=max(5,int(w/150))
    def poly(s,P,c,lead=True): P=[tuple(p) for p in P]; s.d.polygon(P,fill=tuple(int(v) for v in (hx(c) if isinstance(c,str) else c))); (s.line(P+[P[0]]) if lead else None)
    def line(s,P,t=None): s.e.line([tuple(p) for p in P],fill=255,width=t or s.t,joint='curve')
    def circ(s,x,y,r,c=None,n=40): P=[(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,2*PI,n+1)]; (s.poly(P[:-1],c) if c else s.line(P))
    def dia(s,x0,y0,x1,y1,st,cols): # a ground of lozenges
        k=0
        for j in range(-1,int((y1-y0)/st)+2):
            for i in range(-1,int((x1-x0)/st)+2): cx=x0+(i+.5*(j%2))*st; cy=y0+j*st*.75; s.poly([(cx,cy-st*.75),(cx+st*.5,cy),(cx,cy+st*.75),(cx-st*.5,cy)],cols[(i*7+j*3)%len(cols)]); k+=1
    def done(s,arch): # arch: mask of the opening (255 = glass)
        L=np.asarray(s.l,np.float32)/255; C=lin(np.asarray(s.c,np.float32)/255); St=np.asarray(s.st,np.float32)/255; free=((L<.5)&(St<.5)&(arch>.5)).astype(np.uint8); n,lab=cv2.connectedComponents(free,connectivity=4); r=s.r; k=r.uniform(.45,1.45,n)**1.2; j=r.uniform(.82,1.18,(n,3)); a=C*(k[lab][...,None]*j[lab]); h,w=L.shape; t=pn(h,w,1.6,31); t2=pn(h,w,2.8,33); a*=(.55+.9*t)[...,None]*(.6+.8*t2)[...,None]; dl=cv2.distanceTransform(free,cv2.DIST_L2,5); a*=(.45+.55*ss(0,w*.012,dl))[...,None]; a=np.clip(a*1.7,0,1.6); gl=free*1.
        ds=cv2.distanceTransform(((St>.5)|(arch<.5)).astype(np.uint8),cv2.DIST_L2,5); R=w*.016; hs=np.minimum(ds/R,1); hs=1-(1-hs)**2; stone=(.42+.5*pn(h,w,1.2,37))[...,None]*np.array([.36,.33,.33])*(.45+.55*hs)[...,None]; ism=((St>.5)|(arch<.5))[...,None]; a=np.where(ism,stone,np.where((L>.5)[...,None],np.array([.012,.012,.016]),a)); hh=np.where(ism[...,0],hs*R*1.3+3,np.where(L>.5,3.,0)+pn(h,w,1.4,39)*3); return a,hh,gl
def lancet(w,h,x0,x1,ytop,ybot): # points of a pointed arch window in pixels
    hw=(x1-x0)/2; cx=(x0+x1)/2; ys=ytop+hw*math.sqrt(3); R=[(cx-hw+2*hw*math.cos(t),ys-2*hw*math.sin(t)) for t in np.linspace(0,PI/3,16)]; Lf=[(2*cx-x,y) for x,y in R[::-1]]; return [(x0,ybot),(x1,ybot)]+R+Lf
def mask(w,h,P): m=Image.new('L',(w,h)); ImageDraw.Draw(m).polygon([tuple(p) for p in P],fill=255); return np.asarray(m,np.float32)/255
def edge(s,P,t): s.f.line([tuple(p) for p in P]+[tuple(P[0])],fill=255,width=t,joint='curve')
def rose(s,x,y,r,a0=0.):
    for k,(q,c) in enumerate(((1.,'#7d1020'),(.72,'#c01f2c'),(.44,'#e05048'))):
        n=(7,6,5)[k]
        for i in range(n): a=a0+k*.4+2*PI*i/n; s.poly([(x+math.cos(a)*r*q*.25,y+math.sin(a)*r*q*.25)]+[(x+math.cos(a+u)*r*q*v,y+math.sin(a+u)*r*q*v) for u,v in((-.42,.75),(-.25,.97),(0,1.02),(.25,.97),(.42,.75))],c)
    s.circ(x,y,r*.16,'#e8b84a')
def bat(s,x,y,k,c='#141018'): # wings open; k = half span
    W=[(0,-.16),(.06,-.30),(.10,-.17),(.20,-.12),(.38,-.34),(.62,-.40),(1.,-.20),(.86,-.06),(.80,.12),(.66,.04),(.54,.20),(.42,.08),(.28,.26),(.16,.12),(.0,.36)]; P=[(x+a*k,y+b*k) for a,b in W]+[(x-a*k,y+b*k) for a,b in W[::-1][1:-1]]; s.poly(P,c); s.line([(x+.10*k,y-.12*k),(x+.42*k,y+.08*k)]); s.line([(x-.10*k,y-.12*k),(x-.42*k,y+.08*k)])
def stained(): # two windows for the nave (187 x 512 each), a strip of small panes
    n=1024; O=np.zeros((2048,2048,3),np.float32); H=np.zeros((2048,2048),np.float32); M=np.zeros((2048,2048),np.float32); w,h=748,2048
    for q in range(2):
        s=Glass(w,h,50+q); s.dia(0,0,w,h,94,(['#15305e','#1c3f8c','#24509e','#5a1030'],['#3a1450','#6a2a86','#15305e','#4a1c66'])[q]); P=lancet(w,h,26,w-26,34,h-26); hw=w/2
        for x in(26,w-26): # border of small panes
            for j in range(26): y=h-26-j*62; s.poly([(x-34,y),(x+34,y),(x+34,y-62),(x-34,y-62)],['#c01f2c','#e8b84a','#1f6a4a'][j%3])
        for i,y in enumerate((1690,1180,690)): # three round pictures
            r=236; s.circ(hw,y,r+34,'#c98a22'); s.circ(hw,y,r,['#7a1420','#122a5a','#2a1238'][(i+q)%3]); [s.line([(hw+math.cos(a)*r,y+math.sin(a)*r),(hw+math.cos(a)*(r+34),y+math.sin(a)*(r+34))]) for a in np.linspace(0,2*PI,17)[:-1]]
            k=(i+q*3)%6
            if k==0: rose(s,hw,y,170); s.poly([(hw-20,y+165),(hw+8,y+165),(hw+40,y+230),(hw+16,y+232)],'#1f6a4a')
            elif k==1: s.circ(hw+34,y-26,128,'#f0dca0'); s.circ(hw+4,y-60,104,'#e05048'); bat(s,hw,y+58,178)
            elif k==2: # chalice
                s.poly([(hw-104,y-120),(hw+104,y-120),(hw+84,y-10),(hw+30,y+46),(hw-30,y+46),(hw-84,y-10)],'#e8b84a'); s.poly([(hw-92,y-120),(hw+92,y-120),(hw+82,y-66),(hw-82,y-66)],'#c01f2c'); s.poly([(hw-22,y+46),(hw+22,y+46),(hw+26,y+120),(hw-26,y+120)],'#c98a22'); s.poly([(hw-92,y+170),(hw+92,y+170),(hw+40,y+116),(hw-40,y+116)],'#e8b84a')
            elif k==3: # castle
                s.poly([(hw-215,y+90),(hw-120,y+60),(hw+110,y+40),(hw+215,y+95),(hw+150,y+176),(hw-150,y+176)],'#1f4a3a'); s.circ(hw-88,y-96,56,'#f0dca0')
                for x0,x1,t in((-96,-40,-70),(-40,48,-10),(48,104,-120)): s.poly([(hw+x0,y+64),(hw+x1,y+64),(hw+x1,y+t),(hw+x0,y+t)],'#8a7a9a'); s.poly([(hw+x0-12,y+t),(hw+x1+12,y+t),(hw+(x0+x1)/2,y+t-86)],'#c01f2c'); s.poly([(hw+(x0+x1)/2-12,y+t+34),(hw+(x0+x1)/2+12,y+t+34),(hw+(x0+x1)/2+12,y+t+66),(hw+(x0+x1)/2-12,y+t+66)],'#e8b84a')
            elif k==4: # wolf head
                s.poly([(hw-120,y-150),(hw-62,y-70),(hw+62,y-70),(hw+120,y-150),(hw+124,y-10),(hw+46,y+70),(hw+30,y+150),(hw-30,y+150),(hw-46,y+70),(hw-124,y-10)],'#6a6a82'); s.poly([(hw-40,y+20),(hw+40,y+20),(hw+30,y+150),(hw-30,y+150)],'#a8a8b8'); s.poly([(hw-26,y+112),(hw+26,y+112),(hw,y+150)],'#141018'); [s.poly([(hw+e*88,y-30),(hw+e*36,y+2),(hw+e*74,y+8)],'#f0c84a') for e in(-1,1)]
            else: # sword and crown
                s.poly([(hw-10,y-150),(hw+10,y-150),(hw+16,y+80),(hw-16,y+80)],'#c8d0dc'); s.poly([(hw-70,y+80),(hw+70,y+80),(hw+70,y+104),(hw-70,y+104)],'#e8b84a'); s.poly([(hw-12,y+104),(hw+12,y+104),(hw+12,y+170),(hw-12,y+170)],'#7a1420'); s.poly([(hw-110,y+10),(hw+110,y+10),(hw+126,y-70),(hw+62,y-26),(hw,y-90),(hw-62,y-26),(hw-126,y-70)],'#e8b84a')
        rose(s,hw,330,92,.3); [s.poly([(hw+math.cos(a-.2)*104,330+math.sin(a-.2)*104),(hw+math.cos(a)*170,330+math.sin(a)*170),(hw+math.cos(a+.2)*104,330+math.sin(a+.2)*104)],'#1f6a4a') for a in np.linspace(0,2*PI,9)[:-1]]
        edge(s,P,26); s.f.line([(26,935),(w-26,935)],fill=255,width=16); s.f.line([(26,1435),(w-26,1435)],fill=255,width=16); a,hh,g=s.done(mask(w,h,P)); O[:,q*w:(q+1)*w]=a; H[:,q*w:(q+1)*w]=hh; M[:,q*w:(q+1)*w]=g
    w2=2048-2*w; s=Glass(w2,2048,60); s.dia(0,0,w2,2048,110,['#8a5a1c','#c98a22','#a06a2a','#7a1420']); a,hh,g=s.done(np.ones((2048,w2),np.float32)); O[:,2*w:]=a; H[:,2*w:]=hh; M[:,2*w:]=g; save('stained',O,H,.8,M,g=np.where(M>.5,.75,.2))
def altar(): # 6.4 m wide, 8 m high: three lights and a rose
    n=2048; s=Glass(n,n,70); s.dia(0,0,n,n,128,['#15305e','#1c3f8c','#5a1030','#24509e','#3a1450']); kx=n/6.4; ky=n/8.; X=lambda m:n/2+m*kx; Y=lambda m:n-m*ky # metres: x from the middle, y from the sill
    P=[(X(-3.1),Y(.1)),(X(3.1),Y(.1))]+[(X(-3.1+6.2*math.cos(t)),Y(2.55+6.2*math.sin(t))) for t in np.linspace(0,PI/3,20)]+[(X(3.1-6.2*math.cos(t)),Y(2.55+6.2*math.sin(t))) for t in np.linspace(PI/3,0,20)]
    for x in(-2.0,0,2.0): # side borders of the lights
        for e in(-.86,.86): [s.poly([(X(x+e-.09),Y(y)),(X(x+e+.09),Y(y)),(X(x+e+.09),Y(y+.22)),(X(x+e-.09),Y(y+.22))],['#c01f2c','#e8b84a'][int(y*5)%2]) for y in np.arange(.2,4.4,.22)]
    q=lambda pts,c,ox=0.:s.poly([(X(a+ox),Y(b)) for a,b in pts],c)
    # the middle light: a crowned prince in a red cloak
    q([(-.76,.2),(.76,.2),(.70,1.4),(.50,2.6),(.24,3.12),(-.24,3.12),(-.50,2.6),(-.70,1.4)],'#a01524'); q([(-.30,.2),(.30,.2),(.24,1.7),(.20,2.75),(-.20,2.75),(-.24,1.7)],'#1a1622'); q([(-.24,1.72),(.24,1.72),(.23,1.86),(-.23,1.86)],'#e8b84a'); q([(-.55,2.6),(-.22,3.12),(-.34,3.40),(-.62,3.0)],'#7d1020'); q([(.55,2.6),(.22,3.12),(.34,3.40),(.62,3.0)],'#7d1020'); q([(-.17,3.08),(.17,3.08),(.20,3.45),(.15,3.66),(-.15,3.66),(-.20,3.45)],'#dcc8b8'); q([(-.17,3.08),(.17,3.08),(.13,3.22),(0,2.92),(-.13,3.22)],'#3a3438'); q([(-.23,3.62),(.23,3.62),(.29,3.98),(.13,3.80),(0,4.04),(-.13,3.80),(-.29,3.98)],'#f0c84a'); q([(-.23,3.3),(-.17,3.62),(-.23,3.68),(-.31,3.2)],'#241c22'); q([(.23,3.3),(.17,3.62),(.23,3.68),(.31,3.2)],'#241c22')
    q([(-.05,.5),(.05,.5),(.06,2.35),(-.06,2.35)],'#c8d0dc'); q([(-.26,2.30),(.26,2.30),(.26,2.40),(-.26,2.40)],'#e8b84a'); q([(-.22,2.42),(.22,2.42),(.18,2.62),(-.18,2.62)],'#dcc8b8')
    # left: the wolf under the moon, right: the castle
    s.circ(X(-2.0),Y(3.3),.46*kx,'#f0dca0'); q([(-.74,.2),(.74,.2),(.60,.9),(.1,1.15),(-.5,.95)],'#1f4a3a',-2.); q([(-.44,.95),(-.30,1.75),(-.42,2.3),(-.18,2.72),(.10,3.02),(.05,2.66),(.30,2.62),(.16,2.36),(.22,1.9),(.42,1.5),(.44,1.0)],'#4a4a62',-2.); q([(-.18,2.72),(-.30,2.95),(-.06,2.86)],'#6a6a82',-2.); q([(-.44,.95),(-.30,1.75),(-.1,1.4),(-.1,1.0)],'#6a6a82',-2.)
    q([(-.76,.2),(.76,.2),(.70,1.0),(.2,1.35),(-.40,1.15),(-.72,.8)],'#1f4a3a',2.)
    for a,b,t in((-.52,-.20,2.35),(-.20,.24,2.0),(.24,.56,2.75)): q([(a,1.2),(b,1.2),(b,t),(a,t)],'#8a7a9a',2.); q([(a-.06,t),(b+.06,t),((a+b)/2,t+.62)],'#c01f2c',2.); q([((a+b)/2-.06,t-.45),((a+b)/2+.06,t-.45),((a+b)/2+.06,t-.2),((a+b)/2-.06,t-.2)],'#f0c84a',2.)
    # the rose with the bat
    cx,cy,R=0.,5.62,1.18; s.circ(X(cx),Y(cy),(R+.05)*kx,'#c98a22')
    for i in range(12):
        a=2*PI*i/12; b=a+2*PI/12; m=(a+b)/2; P2=lambda r,t:(X(cx+r*math.cos(t)),Y(cy)-(r*math.sin(t))*kx); s.poly([P2(.46,a),P2(.92,a+.04),P2(1.12,m),P2(.92,b-.04),P2(.46,b)],['#c01f2c','#1c3f8c'][i%2]); s.poly([P2(.60,m),P2(.80,m-.12),P2(.96,m),P2(.80,m+.12)],'#e8b84a')
    s.circ(X(cx),Y(cy),.46*kx,'#f0dca0'); bat(s,X(cx),Y(cy)+4,.42*kx,'#5a0c18')
    for e in(-1,1): s.circ(X(e*1.72),Y(5.0),.34*kx,'#6a2a86'); rose(s,X(e*1.72),Y(5.0),.24*kx)
    s.circ(X(0),Y(7.25),.24*kx,'#c01f2c')
    # stone tracery
    for x in(-1.0,1.0): s.f.line([(X(x),Y(0)),(X(x),Y(4.2))],fill=255,width=int(.13*kx))
    for x in(-2.,0,2.): A=[(X(x-1+2*math.cos(t)),Y(3.25)-2*math.sin(t)*kx*.62) for t in np.linspace(0,PI/3,14)]+[(X(x+1-2*math.cos(t)),Y(3.25)-2*math.sin(t)*kx*.62) for t in np.linspace(PI/3,0,14)]; s.f.line([tuple(p) for p in A],fill=255,width=int(.12*kx),joint='curve')
    for r,t in((R+.08,.13),(.50,.07)): s.f.line([(X(cx+r*math.cos(a)),Y(cy)-r*math.sin(a)*kx) for a in np.linspace(0,2*PI,60)],fill=255,width=int(t*kx),joint='curve')
    [s.f.line([(X(cx+.5*math.cos(a)),Y(cy)-.5*math.sin(a)*kx),(X(cx+R*math.cos(a)),Y(cy)-R*math.sin(a)*kx)],fill=255,width=int(.05*kx)) for a in np.linspace(0,2*PI,13)[:-1]]
    for e in(-1,1): s.f.line([(X(e*1.72+.38*math.cos(a)),Y(5.0)-.38*math.sin(a)*kx) for a in np.linspace(0,2*PI,40)],fill=255,width=int(.09*kx),joint='curve')
    s.f.line([(X(.28*math.cos(a)),Y(7.25)-.28*math.sin(a)*kx) for a in np.linspace(0,2*PI,40)],fill=255,width=int(.08*kx),joint='curve'); edge(s,P,int(.13*kx)); a,h,g=s.done(mask(n,n,P)); save('altar',a,h,.8,g,g=np.where(g>.5,.75,.2))
def neon(name,signs):
    n=1024; O=np.zeros((2*n,2*n,3),np.float32); M=np.zeros((2*n,2*n),np.float32); H=np.zeros((2*n,2*n),np.float32); F=lambda f,s:ImageFont.truetype(FONT+f+'.ttf',s)
    for q,(lines,col,font,bg,kind) in enumerate(signs):
        c=lin(hx(col)/255); im=Image.new('L',(n,n)); d=ImageDraw.Draw(im); d2=Image.new('L',(n,n)); e=ImageDraw.Draw(d2); back=Image.new('L',(n,n)); b=ImageDraw.Draw(back)
        def word(t,x,y,size,sp=None): # tubes follow the outline of the letters
            f=F(font,size); g=Image.new('L',(n,n)); ImageDraw.Draw(g).text((x,y),t,font=f,fill=255,anchor='mm'); g=g if not sp else g.transform((n,n),Image.AFFINE,(1/sp,0,x-x/sp,0,1,0),Image.BICUBIC); a=np.asarray(g); b.bitmap((0,0),g,fill=255); k=np.ones((3,3),np.uint8); o=cv2.dilate(a,k,iterations=9); i=cv2.erode(o,k,iterations=9); nonlocal tube; tube=np.maximum(tube,(np.abs(cv2.distanceTransform((a>127).astype(np.uint8),cv2.DIST_L2,5)-cv2.distanceTransform((a<=127).astype(np.uint8),cv2.DIST_L2,5)-size*.028)<5.2)*1.)
        tube=np.zeros((n,n),np.float32)
        if kind=='v':
            t=lines[0]; st=(n-150)/len(t); wide=2.1 if len(t)<6 else 2.5; [word(ch,n//2,75+st*(i+.5),int(st*1.06),wide) for i,ch in enumerate(t)]
        else:
            st=(n-(300 if kind in('cup','drop') else 160))/len(lines); y0=250 if kind in('cup','drop') else 80
            for i,t in enumerate(lines): size=int(st*1.0); f=F(font,size); 
            for i,t in enumerate(lines):
                size=int(st*.98)
                while ImageDraw.Draw(im).textlength(t,font=F(font,size))>n-150: size-=6
                word(t,n//2,y0+st*(i+.5),size)
        fr=Image.new('L',(n,n)); r=ImageDraw.Draw(fr); r.rounded_rectangle([26,26,n-26,n-26],60,outline=255,width=11); r.rounded_rectangle([50,50,n-50,n-50],44,outline=255 if kind!='v' else 0,width=9)
        if kind=='drop': r.line([(n//2,80),(n//2+62,170),(n//2+50,218),(n//2,240),(n//2-50,218),(n//2-62,170),(n//2,80)],fill=255,width=11,joint='curve')
        if kind=='cup': r.line([(n//2-90,90),(n//2+90,90),(n//2,190),(n//2-90,90)],fill=255,width=11,joint='curve'); r.line([(n//2,190),(n//2,236)],fill=255,width=11); r.line([(n//2-50,238),(n//2+50,238)],fill=255,width=11); r.ellipse([n//2-4,104,n//2+40,148],outline=255,width=9)
        T=np.maximum(tube,np.asarray(fr,np.float32)/255); T=cv2.GaussianBlur(T,(0,0),1.6); core=ss(.55,1.,T); g1=cv2.GaussianBlur(T,(0,0),11); g2=cv2.GaussianBlur(T,(0,0),38); glow=np.clip(g1*1.5+g2*1.25,0,1.4); BK=np.asarray(back,np.float32)/255; no=pn(n,n,1.8,80+q); base=lin(hx(bg)/255)*(.5+.9*no)[...,None]; base=base*(1-BK[...,None]*.55)+BK[...,None]*.55*np.array([.30,.28,.26])*(.6+.6*no)[...,None]; ru=ss(.60,.72,pn(n,n,1.7,90+q)); base=base*(1-ru[...,None]*.7)+ru[...,None]*.7*np.array([.13,.055,.025])
        a=base*(1-np.clip(glow*.9+core,0,1))[...,None]+c*(glow*.62)[...,None]+core[...,None]*(c*.35+.65)*1.0; y,x=(q//2)*n,(q%2)*n; O[y:y+n,x:x+n]=np.clip(a,0,1); M[y:y+n,x:x+n]=np.clip(glow*.9+core,0,1); H[y:y+n,x:x+n]=BK*3+T*4+no*3
    save(name,O,H,.6,M,g=.3)
if __name__=='__main__':
    W=sys.argv[1:] or ['canvas','bark','stained','altar','neon0','neon1']
    for w in W:
        if w=='neon0': neon(w,[(['HOTEL'],'#ff5a6e','fjalla-one','#1c1016','v'),(['BAR'],'#4fe6d8','limelight','#0c1a20','cup'),(['BLOOD','BANK'],'#ff3b4c','fjalla-one','#1a0c10','drop'),(['CINEMA'],'#ffc23d','limelight','#20160c','v')])
        elif w=='neon1': neon(w,[(['OPEN','24 H'],'#b98cff','fjalla-one','#14101e','o'),(['MOTEL'],'#ff5a6e','limelight','#1c1016','v'),(['DINER'],'#4fe6d8','limelight','#0c1a20','cup'),(['TATTOO'],'#b98cff','fjalla-one','#14101e','v')])
        else: globals()[w]()
        print('MAT',w,flush=True)

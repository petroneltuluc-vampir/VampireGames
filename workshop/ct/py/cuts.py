# see-through pictures: leaves, weeds, litter, wires, blood, road paint, graffiti  -> ct/cut/<name>.npy (512 x 512 RGBA, sRGB)
import sys,os,math; from post import *; from PIL import Image,ImageDraw,ImageFont
CU=S+'cut/'; FONT=S+'fonts/'; os.makedirs(CU,exist_ok=True); PI=math.pi; N=1536
def hx(h): h=h.lstrip('#'); return lin(np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]))
def save(n,c,a,sz=512): # colour of the see-through places = nearest colour
    have=a>.35; _,lab=cv2.distanceTransformWithLabels((~have).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.nonzero(have); lut=np.zeros(lab.max()+1,np.int64); lut[lab[ys,xs]]=ys*a.shape[1]+xs; c=c.reshape(-1,3)[lut[lab]].reshape(c.shape); c=down(c,sz,sz); q=down(a.astype(np.float32),sz,sz); R=np.dstack([(srgb(c)*255+.5).astype(np.uint8),(np.clip(q,0,1)*255+.5).astype(np.uint8)]); np.save(CU+n+'.npy',R); print('CUT',n,flush=True)
class Pile: # leaves on top of each other: height, light, shadow
    def __init__(s,n=N): s.n=n; s.c=np.zeros((n,n,3),np.float32); s.a=np.zeros((n,n),np.float32); s.z=np.zeros((n,n),np.float32)
    def leaf(s,P,col,mid=None,veins=(),dark=.45,z=0.,shine=0.,shadow=6):
        n=s.n; P=np.asarray(P,np.float32); x0,y0=np.floor(P.min(0)-shadow-4).astype(int); x1,y1=np.ceil(P.max(0)+shadow+4).astype(int); x0,y0=max(x0,0),max(y0,0); x1,y1=min(x1,n),min(y1,n)
        if x1-x0<3 or y1-y0<3: return
        o=np.array([x0,y0]); m=np.zeros((y1-y0,x1-x0),np.float32); q=np.round((P-o)*16).astype(np.int32); cv2.fillPoly(m,[q],1.,cv2.LINE_AA,4); sh=cv2.GaussianBlur(np.roll(m,(shadow,shadow//3),(0,1)),(0,0),shadow*.7+.5); w=(slice(y0,y1),slice(x0,x1)); s.c[w]*=(1-.62*sh*(1-m*0))[...,None]
        yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); c=np.broadcast_to(np.asarray(col,np.float32),(y1-y0,x1-x0,3)).copy()
        if mid is not None: # two halves in different light, a pale middle vein
            a,b=np.asarray(mid[0],np.float32),np.asarray(mid[1],np.float32); d=b-a; L=np.linalg.norm(d)+1e-3; d/=L; sd=(xx-a[0])*d[1]-(yy-a[1])*d[0]; t=((xx-a[0])*d[0]+(yy-a[1])*d[1])/L; lit=.5+.5*np.sign(sd)*np.sign(d[1]*.8+d[0]*-.5+.01); c*=(.62+.62*lit*np.clip(1-np.abs(sd)/(L*.75),.3,1)+.18*t)[...,None]; v=np.exp(-(sd/(1.1+L*.010))**2)*(t>-.05)*(t<1); c=c*(1-v[...,None]*.5)+np.asarray(col)*1.9*v[...,None]*.5
        for a,b in veins: vm=np.zeros_like(m); cv2.line(vm,tuple(np.round((np.asarray(a)-o)*16).astype(int).tolist()),tuple(np.round((np.asarray(b)-o)*16).astype(int).tolist()),1.,1,cv2.LINE_AA,4); c=c*(1-.30*vm[...,None])+np.asarray(col)*1.7*.30*vm[...,None]
        ed=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,3); c*=(.72+.28*np.clip(ed/5,0,1))[...,None]; s.c[w]=s.c[w]*(1-m[...,None])+c*m[...,None]; s.a[w]=np.maximum(s.a[w],m)
    def stroke(s,P,r0,r1,col):
        for i in range(len(P)-1): t=i/(len(P)-1); r=r0+(r1-r0)*t; a,b=np.asarray(P[i]),np.asarray(P[i+1]); d=b-a; l=np.hypot(*d)+1e-3; q=np.array([-d[1],d[0]])/l*r; s.leaf([a-q,b-q,b+q,a+q],np.asarray(col)*(1.0),dark=0,shadow=3)
def ivyleaf(p,ang,sz,r):
    R=[(0,.0),(.18,-.24),(.52,-.30),(.42,-.02),(.80,.10),(.44,.30),(.34,.52),(0,1.05)]; Pt=[(x,y) for x,y in R]+[(-x,y) for x,y in R[::-1][1:-1]]; c,s=math.cos(ang),math.sin(ang); k=r.uniform(.72,1.0); T=lambda q:(p[0]+(q[0]*k*c-q[1]*s)*sz,p[1]+(q[0]*k*s+q[1]*c)*sz); return [T(q) for q in Pt],(T((0,-.05)),T((0,1.0))),[(T((0,.05)),T((e*.70,.10))) for e in(-1,1)]+[(T((0,.08)),T((e*.42,-.24))) for e in(-1,1)]
def ivy():
    r=np.random.default_rng(3); p=Pile(); G=['#2e4a26','#3a5a2c','#24401f','#4a6a34','#5a6a30','#6a5a2a','#7a4a26']
    vines=[]
    for i in range(15): # stems hang down from the upper edge
        x=N*(.05+.90*i/14)+r.normal()*30; y=-20.; L=N*(.45+.55*r.random())*(1.-.25*abs(i-7)/7*r.random()); a=0.; P=[(x,y)]
        while y<L: a=a*.86+r.normal()*.16; x+=math.sin(a)*28; y+=28; P.append((min(max(x,40),N-40),y))
        vines.append(P)
    for P in vines: p.stroke(P,8,3,hx('#4a3626')*.6)
    J=[]
    for P in vines:
        for j,(x,y) in enumerate(P):
            t=j/len(P); m=int(7*(1-t)**.6+2.2)
            for _ in range(m): J.append((x+r.normal()*(74*(1-t)+18),y+r.normal()*20,t))
    r.shuffle(J)
    for l in range(3): # lower leaves dark, upper ones light
        for x,y,t in J[l::3]: sz=r.uniform(30,56)*(1-.35*t); P,m,v=ivyleaf((x,y),r.normal()*.75,sz,r); c=hx(G[min(6,int(abs(r.normal())*2.6))])*r.uniform(.7,1.35)*(.50+.38*l); p.leaf(P,c,m,v,shadow=9)
    n=pn(N,N,1.2,5); save('ivy',p.c*(.62+.76*n)[...,None]*1.25,p.a)
def ivyb(): # a patch with a ragged edge all around: stems creep out from the middle
    r=np.random.default_rng(21); p=Pile(); G=['#2e4a26','#3a5a2c','#24401f','#4a6a34','#5a6a30','#6a5a2a','#7a4a26']; ph=r.uniform(0,6.28,4); vines=[]
    edge=lambda a:N*(.335+.045*math.sin(3*a+ph[0])+.035*math.sin(5*a+ph[1])+.03*math.sin(9*a+ph[2]))
    for i in range(30):
        a=i/30*2*PI+r.normal()*.10; x,y=N*.5+r.normal()*70,N*.5+r.normal()*70; g=a; P=[(x,y)]
        while math.hypot(x-N/2,y-N/2)<edge(math.atan2(y-N/2,x-N/2))*r.uniform(.98,1.22) and len(P)<60: g+=r.normal()*.22+math.sin(a-g)*.18; x+=math.cos(g)*26; y+=math.sin(g)*26; P.append((x,y))
        vines.append(P)
    for P in vines: p.stroke(P,7,2.5,hx('#4a3626')*.6)
    J=[]
    for P in vines:
        for j,(x,y) in enumerate(P):
            d=math.hypot(x-N/2,y-N/2)/(N*.40); m=int(4.2*(1.15-min(d,1.1))**.5+1.3)
            for _ in range(m): J.append((x+r.normal()*(46-18*min(d,1)),y+r.normal()*(46-18*min(d,1)),d))
    r.shuffle(J)
    for l in range(3):
        for x,y,d in J[l::3]: sz=r.uniform(30,56)*(1.05-.30*min(d,1.1)); P,m,v=ivyleaf((min(max(x,60),N-60),min(max(y,60),N-60)),r.normal()*.8,sz,r); c=hx(G[min(6,int(abs(r.normal())*2.6))])*r.uniform(.7,1.35)*(.50+.38*l); p.leaf(P,c,m,v,shadow=9)
    n=pn(N,N,1.2,15); save('ivyb',p.c*(.62+.76*n)[...,None]*1.25,p.a)
def weeds():
    r=np.random.default_rng(8); p=Pile(); B=N-6
    def blade(x,h,lean,w,col,curl): P=[];Q=[]; n=12; X=[]; 
    for l in range(3):
        for i in range((120,120,95)[l]):
            x0=N/2+r.normal()*N*.155; h=N*r.uniform(.30,.95)*(1-.55*abs(x0-N/2)/(N*.5))*(1.05-.12*l); a=(x0-N/2)/(N*.5)*.75+r.normal()*.20; w=r.uniform(5,11)*(1.1 if l==2 else .9); bend=r.normal()*.9+a*.9; L=[];Rr=[]; x,y=x0,float(B); n=14
            for k in range(n+1):
                t=k/n; g=a+bend*t*t; q=w*(1-t**1.7)+.6; L.append((x-math.cos(g)*q,y-math.sin(g)*q)); Rr.append((x+math.cos(g)*q,y+math.sin(g)*q)); x+=math.sin(g)*h/n; y-=math.cos(g)*h/n
            c=hx(['#6a6a34','#7c7440','#4a5a2a','#8a7a48','#5a6630','#9a8a58'][r.integers(6)])*r.uniform(.6,1.2)*(.42+.33*l); p.leaf(L+Rr[::-1],c,((x0,B),(x,y)),shadow=5)
    for i in range(7): # dock leaves and seed heads
        a=(i-3)*.36+r.normal()*.12; h=N*r.uniform(.22,.36); w=h*.20; x0,y0=N/2+(i-3)*46,B; P=[]; T=lambda u,v:(x0+math.sin(a)*u*h+math.cos(a)*v*w,y0-math.cos(a)*u*h+math.sin(a)*v*w); E=[(0,.10),(.22,.55),(.45,.95),(.68,.80),(.88,.36),(1,0)]; p.leaf([T(u,v) for u,v in E]+[T(u,-v) for u,v in E[::-1]],hx('#44582c')*r.uniform(.55,.95),(T(0,0),T(1,0)),[(T(u,0),T(u+.12,e*.7)) for u in(.2,.35,.5,.65) for e in(-1,1)],shadow=10)
    for i in range(9):
        a=r.normal()*.22; x0=N/2+r.normal()*170; h=N*r.uniform(.72,.97); P=[(x0+math.sin(a*t)*h*t,B-math.cos(a*t)*h*t) for t in np.linspace(0,1,12)]; p.stroke(P,4,2.5,hx('#7a6a40')*.8); x,y=P[-1]; [p.leaf([(x+r.normal()*9-8,y+q*9),(x+r.normal()*9,y+q*9-11),(x+r.normal()*9+8,y+q*9)],hx('#a08a5a')*r.uniform(.6,1.1),shadow=2) for q in range(16)]
    p.a[-4:]=0; save('weeds',p.c*(.7+.6*pn(N,N,1.2,9))[...,None]*1.3,p.a)
def quadp(x,y,w,h,a): c,s=math.cos(a),math.sin(a); return [(x+u*w*c-v*h*s,y+u*w*s+v*h*c) for u,v in((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))]
def oak(p,x,y,s,r,cols):
    a=r.uniform(0,2*PI); n=26; t=np.linspace(0,2*PI,n,endpoint=False); rr=(.62+.38*np.cos(t))*(1+.16*np.cos(9*t)); k=r.uniform(.6,.85); P=[(x+(q*math.cos(u)*math.cos(a)-q*k*math.sin(u)*math.sin(a))*s,y+(q*math.cos(u)*math.sin(a)+q*k*math.sin(u)*math.cos(a))*s) for q,u in zip(rr,t)]; m=((x-math.cos(a)*s*.35,y-math.sin(a)*s*.35),(x+math.cos(a)*s,y+math.sin(a)*s)); p.leaf(P,hx(cols[r.integers(len(cols))])*r.uniform(.6,1.25),m,shadow=7)
OAK=['#6b4a26','#7c5a2c','#54331c','#8a6a35','#3f2a1a','#74401f','#5a5230','#8a4a22']
def litter():
    r=np.random.default_rng(12); p=Pile(); W=lambda:(N*(.5+r.normal()*.19),N*(.5+r.normal()*.19))
    for _ in range(34): oak(p,*W(),r.uniform(26,46),r,OAK)
    def paper(x,y,w,h,a,kind):
        P=np.array(quadp(x,y,w,h,a)); nx=9; E=[]; # crumpled edge
        for i in range(4): q=[P[i]+(P[(i+1)%4]-P[i])*t+r.normal(size=2)*w*.012 for t in np.linspace(0,1,nx)[:-1]]; E+=q
        p.leaf(E,hx('#cfc6ae')*r.uniform(.55,.95),shadow=9); im=Image.new('L',(N,N)); d=ImageDraw.Draw(im); T=lambda u,v:tuple(np.array([x,y])+np.array([math.cos(a),math.sin(a)])*u*w+np.array([-math.sin(a),math.cos(a)])*v*h)
        if kind=='news':
            d.line([T(-.42,-.40),T(.42,-.40)],fill=255,width=int(w*.075)); 
            for c in range(3): 
                for l in range(16): d.line([T(-.42+c*.29,-.28+l*.045),T(-.42+c*.29+.25*r.uniform(.8,1),-.28+l*.045)],fill=150,width=max(1,int(h*.012)))
            d.polygon([T(-.13,-.28),T(.12,-.28),T(.12,-.02),T(-.13,-.02)],fill=170)
        else: 
            for l in range(9): d.line([T(-.38,-.34+l*.08),T(.38*r.uniform(.3,1),-.34+l*.08)],fill=130,width=max(1,int(h*.014)))
        k=np.asarray(im,np.float32)[...,None]/255*.72; p.c=p.c*(1-k)+np.array([.03,.028,.03])*k; f=np.zeros((N,N),np.float32); cv2.fillPoly(f,[np.round(np.array(quadp(x+math.cos(a)*w*.25,y+math.sin(a)*w*.25,w*.5,h,a))).astype(np.int32)],1.); p.c*=(1-.20*f*(p.a>.5))[...,None]
    paper(N*.40,N*.42,330,420,.35,'news'); paper(N*.66,N*.60,190,250,-.7,'note'); paper(N*.28,N*.72,170,225,1.2,'note'); paper(N*.70,N*.28,240,300,2.2,'news')
    x,y=N*.52,N*.74; a=.5; p.leaf(quadp(x,y,120,66,a),hx('#b03030'),((x-60*math.cos(a),y-60*math.sin(a)),(x+60*math.cos(a),y+60*math.sin(a))),shadow=12); p.leaf(quadp(x,y,34,64,a),hx('#c8ccd2')*.8,shadow=0) # a flat can
    x,y=N*.22,N*.40; p.leaf([(x-30,y-52),(x+30,y-52),(x+44,y+58),(x-44,y+58)],hx('#d8d0c0')*.8,((x,y-52),(x,y+58)),shadow=12); p.leaf([(x-40,y-6),(x+40,y-6),(x+42,y+26),(x-42,y+26)],hx('#7a3a2a'),shadow=0)
    for _ in range(12): oak(p,*W(),r.uniform(24,42),r,OAK)
    for _ in range(60): x,y=W(); s=r.uniform(4,11); p.leaf([(x+math.cos(t)*s*r.uniform(.6,1.2),y+math.sin(t)*s*r.uniform(.6,1.2)) for t in np.linspace(0,2*PI,6)[:-1]],hx('#6a6462')*r.uniform(.4,1.2),shadow=3)
    save('litter',p.c*(.72+.56*pn(N,N,1.5,13))[...,None],p.a)
def leaves():
    r=np.random.default_rng(15); p=Pile()
    for _ in range(330): q=abs(r.normal())*.17; t=r.uniform(0,2*PI); oak(p,N*(.5+math.cos(t)*q*1.15),N*(.5+math.sin(t)*q*.9),r.uniform(24,50),r,OAK)
    for _ in range(70): oak(p,N*r.uniform(.08,.92),N*r.uniform(.08,.92),r.uniform(22,42),r,OAK)
    save('leaves',p.c*(.7+.6*pn(N,N,1.4,16))[...,None]*1.1,p.a)
def blood():
    n=N; r=np.random.default_rng(20); y,x=np.mgrid[0:n,0:n].astype(np.float32)/n; f=np.zeros((n,n),np.float32)
    for cx,cy,s in((.46,.50,.20),(.60,.43,.12),(.38,.62,.10),(.55,.63,.11)): f+=np.exp(-(((x-cx)**2+(y-cy)**2)/s**2))
    f+=(pn(n,n,2.2,21)-.5)*.75; m=ss(.60,.64,f); im=Image.new('L',(n,n)); d=ImageDraw.Draw(im)
    for _ in range(90): a=r.uniform(0,2*PI); q=.20+abs(r.normal())*.13; s=n*.012*r.uniform(.25,1.3)*(1.2-q); X,Y=n*(.49+math.cos(a)*q),n*(.53+math.sin(a)*q); l=s*r.uniform(1,3.2); d.line([(X,Y),(X+math.cos(a)*l,Y+math.sin(a)*l)],fill=255,width=max(2,int(s*1.5))); d.ellipse([X-s,Y-s,X+s,Y+s],fill=255)
    for k in range(13): a=-.62+r.normal()*.05; X,Y=n*(.56+r.normal()*.035),n*(.44+r.normal()*.035); l=n*r.uniform(.12,.42); w=n*r.uniform(.003,.012); d.polygon([(X-w,Y-w),(X+w,Y+w),(X+math.cos(a)*l+w*.2,Y+math.sin(a)*l)],fill=255) # dragged away
    m=np.maximum(m,np.asarray(im,np.float32)/255); th=cv2.GaussianBlur(m,(0,0),n*.02); c=np.array([.135,.010,.012])*(1.25-.85*th)[...,None]*(.7+.6*pn(n,n,1.7,22))[...,None]; hi=ss(.62,.66,pn(n,n,2.6,23))*ss(.8,1.,th); c=c+hi[...,None]*np.array([.10,.03,.035]); save('blood',c,m)
def mesh(): # chain link, 3 x 3 m
    n=2048; k=20; y,x=np.mgrid[0:n,0:n].astype(np.float32)/n*k; w=.036; c=np.zeros((n,n,3),np.float32); a=np.zeros((n,n),np.float32); z=np.full((n,n),-9.,np.float32)
    for sg in(1,-1):
        u=(x+sg*y); f=(u+.5)%1-.5; wob=.06*np.sin(y*2*PI)*sg; d=np.abs(f+wob*.3)*.7071; m=d<w; hgt=.35*np.sin((y+(0 if sg>0 else .5))*2*PI)*sg; q=np.sqrt(np.clip(1-(d/w)**2,0,1)); t=m&(hgt>z); z[t]=hgt[t]; sh=.28+.72*q*(.75+.25*np.sign(f+wob*.3)*sg); col=np.array([.42,.44,.47])*sh[...,None]; c[t]=col[t]; a[m]=1
    ru=ss(.58,.70,pn(n,n,1.9,30)); c=c*(1-.75*ru[...,None])+.75*ru[...,None]*np.array([.17,.075,.035])*(c.mean(-1,keepdims=True)*2.4); hole=np.hypot(x/k-.70,(y/k-.70)*1.1)+(pn(n,n,1.8,31)-.5)*.10; a=a*(hole>.105); a=np.maximum(a,((y<.13)|(y>k-.13))*1.); c[(y<.13)|(y>k-.13)]=[.30,.31,.33]; save('mesh',c,a)
def fence(): # picture of the iron fence for the distance: 2.2 x 2.2 m
    n=1024; im=Image.new('L',(n,n)); d=ImageDraw.Draw(im); k=n/2.2; Y=lambda v:n-v*k
    for y in(.36,1.82): d.rectangle([0,Y(y+.05),n,Y(y)],fill=255)
    for i in range(0,14):
        x=(i+.0)*k*2.2/14; w=.017*k; tall=2.02 if i%2 else 1.92; tall=min(tall,2.0); d.rectangle([x-w,Y(tall),x+w,Y(.08)],fill=255); d.polygon([(x,Y(tall+.17)),(x+.036*k,Y(tall+.03)),(x,Y(tall-.02)),(x-.036*k,Y(tall+.03))],fill=255)
    a=np.asarray(im,np.float32)/255; c=np.array([.040,.036,.042])*(.6+1.1*pn(n,n,1.3,33))[...,None]; ru=ss(.60,.72,pn(n,n,1.8,34)); c=c*(1-ru[...,None]*.7)+ru[...,None]*.7*np.array([.10,.045,.025]); save('fence',c,a)
def zebra(): # stripes across 2.4 m, 4.8 m long
    n=1024; y,x=np.mgrid[0:n,0:n].astype(np.float32)/n; k=5; f=(x*k)%1; m=ss(.13,.15,f)*ss(.69,.67,f)*ss(.0,.02,y)*ss(1.,.98,y); w=.5*pn(n,n,1.7,40)+.32*pn(n,n,.8,41)+.18*pn(n,n,2.8,42); trk=np.exp(-((y-.33)/.10)**2)+np.exp(-((y-.72)/.10)**2)*.7; m=m*ss(.585,.555,w+trk*.045); cr=np.abs(pn(n,n,2.0,43)-.5); m=m*ss(.002,.006,cr); c=np.array([.52,.49,.42])*(.62+.55*pn(n,n,1.6,44))[...,None]; save('zebra',c,m)
def spray(im,sz=2.): a=np.asarray(im,np.float32)/255; return a
def graf(q):
    n=N; F=lambda f,s:ImageFont.truetype(FONT+f+'.ttf',s); r=np.random.default_rng(60+q); c=np.zeros((n,n,3),np.float32); a=np.zeros((n,n),np.float32); yy,xx=np.mgrid[0:n,0:n].astype(np.float32)/n
    def put(im,col,soft=5,drip=False,col2=None):
        nonlocal c,a
        m=np.asarray(im,np.float32)/255
        if drip:
            for _ in range(16):
                ys,xs=np.nonzero(m>.5); i=r.integers(len(ys)); x,y=xs[i],ys[i]; l=int(r.uniform(.04,.20)*n); w=int(r.uniform(4,8)); m[y:min(n,y+l),max(0,x-w):x+w]=1
        m=cv2.GaussianBlur(m,(0,0),soft); m=np.clip(m*(.75+.7*pn(n,n,.6,61+q)),0,1); k=hx(col)[None,None] if col2 is None else hx(col)*(1-yy[...,None])+hx(col2)*yy[...,None]; c=c*(1-m[...,None])+k*m[...,None]; a=np.maximum(a,m)
    im=lambda:Image.new('L',(n,n))
    if q==0: # BITE BACK
        for t,y,s in(('BITE',.33,520),('BACK',.70,470)):
            f=F('permanent-marker',s); o=im(); ImageDraw.Draw(o).text((n//2,int(n*y)),t,font=f,fill=255,anchor='mm',stroke_width=34,stroke_fill=255); put(o,'#14101c',6)
        for t,y,s in(('BITE',.33,520),('BACK',.70,470)): f=F('permanent-marker',s); o=im(); ImageDraw.Draw(o).text((n//2,int(n*y)),t,font=f,fill=255,anchor='mm'); put(o,'#ff4a5e',4,True,'#ffb04a')
    if q==1: # a bat with a crown
        W=[(0,-.10),(.05,-.24),(.10,-.12),(.20,-.08),(.40,-.30),(.66,-.34),(1.,-.10),(.86,-.02),(.80,.18),(.66,.06),(.54,.26),(.42,.10),(.28,.32),(.16,.16),(0,.44)]; P=lambda k,dy=0:[(n/2+x*n*.44*k,n*.52+y*n*.62*k+dy) for x,y in W]+[(n/2-x*n*.44*k,n*.52+y*n*.62*k+dy) for x,y in W[::-1][1:-1]]
        o=im(); d=ImageDraw.Draw(o); d.polygon(P(1.),fill=255); d.line(P(1.)+[P(1.)[0]],fill=255,width=52,joint='curve'); put(o,'#e8e0f4',8); o=im(); ImageDraw.Draw(o).polygon(P(.94),fill=255); put(o,'#4a1a78',5,True,'#141028'); o=im(); d=ImageDraw.Draw(o); [d.polygon([(n/2+e*20,n*.50),(n/2+e*74,n*.465),(n/2+e*60,n*.52)],fill=255) for e in(-1,1)]; put(o,'#5affc8',3); o=im(); ImageDraw.Draw(o).polygon([(n*.38,n*.30),(n*.36,n*.12),(n*.44,n*.21),(n*.5,n*.08),(n*.56,n*.21),(n*.64,n*.12),(n*.62,n*.30)],fill=255); put(o,'#ffd040',5,True)
    if q==2: # THEY RUN AT NIGHT
        for i,(t,s,y,cc) in enumerate((('DON\'T',300,.18,'#7df3ff'),('TRUST',390,.42,'#7df3ff'),('THE MOON',250,.68,'#ff5a7a'))): f=F('permanent-marker',s); o=im(); ImageDraw.Draw(o).text((n//2+int(r.normal()*30),int(n*y)),t,font=f,fill=255,anchor='mm'); put(o,cc,4,i>0)
        o=im(); d=ImageDraw.Draw(o); d.line([(n*.14,n*.83),(n*.5,n*.86),(n*.88,n*.82)],fill=255,width=26); put(o,'#ff5a7a',5,True)
    save('graf%d'%q,c*(.65+.6*pn(n,n,1.4,66+q))[...,None],a*ss(.30,.42,pn(n,n,.9,70+q)*.5+pn(n,n,2.,71+q)*.5))
if __name__=='__main__':
    for w in sys.argv[1:]: (graf(int(w[4:])) if w.startswith('graf') else globals()[w]())

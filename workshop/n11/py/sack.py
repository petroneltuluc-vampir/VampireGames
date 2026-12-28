# the bag with the clothes: an old doctor's bag, brown leather, brass frame. sack = closed, sack2 = open and empty, the folded blue scrubs next to it. x along the bag, y up, z = front
from pk import *
from PIL import Image,ImageDraw,ImageFont,ImageFilter
POS=(1.15,.425,-.92); YAW=-.35; HL,H=.315,.33
def loc(p): x,y,z=[p[i]-POS[i] for i in range(3)]; c,s=math.cos(-YAW),math.sin(-YAW); return (x*c+z*s,y,-x*s+z*c)
Q=[(8,72),(13,65),(24,63),(28,53),(23,41),(27,27),(18,12),(28,11),(37,24),(48,20),(43,8),(58,8),(63,20),(75,17),(87,24),(92,38),(99,50),(84,52),(85,40),(78,30),(68,31),(61,43),(83,60),(68,62),(80,79),(62,73),(65,95),(46,71),(42,59),(38,66),(37,74),(48,87),(33,80),(24,84),(14,80)] # the dragon of the black seal
def _dr():
    im=Image.new('L',(256,256),0); d=ImageDraw.Draw(im); d.polygon([(28+x*2,228-y*2) for x,y in Q],fill=255); d.ellipse((6,6,250,250),outline=255,width=9); return np.asarray(im.filter(ImageFilter.GaussianBlur(1.6))).astype(np.float32)/255
DR=_dr()
def _lab():
    im=Image.new('RGB',(360,200),(216,198,158)); d=ImageDraw.Draw(im); f=ImageFont.truetype(S+'n11/fonts/la-belle-aurore-400.ttf',150); d.text((196,104),'Vlad',font=f,fill=(38,18,16),anchor='mm',stroke_width=3,stroke_fill=(38,18,16)); d.ellipse((14,86,42,114),fill=(120,92,40)); d.ellipse((21,93,35,107),fill=(24,18,14)); d.rectangle((3,3,356,196),outline=(150,120,76),width=5); return np.asarray(im).astype(np.float32)/255
LAB=_lab(); lin3=lambda a:np.where(a<.04045,a/12.92,((a+.055)/1.055)**2.4)
def pic(A,u,v): h,w=A.shape[:2]; X,Y=np.clip(u,0,1)*(w-1),(1-np.clip(v,0,1))*(h-1); return np.stack([map_coordinates(A[...,i],[Y,X],order=1) for i in range(A.shape[2])],-1) if A.ndim==3 else map_coordinates(A,[Y,X],order=1)
def leather(tone='#5a3018',wear='#a8703c',stitch=(),dragon=None,seam=None):
    def fx(col,flat,ink,um,vm,u,v,seed):
        a=noise(um,vm,.55,11+seed%5,2,30,1.2); g=noise(um,vm,.22,23+seed%3,14,120,.35); cr=np.abs(noise(um*.7,vm*1.6,.42,31+seed%4,3,26,.9)); crease=ss(.10,.0,cr)*ss(-.4,1.,a); e=np.minimum(np.minimum(u,1-u)*um.max(),np.minimum(v,1-v)*vm.max()); w=np.clip(ss(.030,.0,e+.008*a)*.75+ss(1.1,2.3,a+g*.3)*.45,0,1)[...,None]
        c=lin(tone)*(1+.20*a+.10*g)[...,None]*(1-.5*crease[...,None]); c=c*(1-w*.6)+lin(wear)*w*.6; f=lin(tone)*1.35*(1-.22*ss(.0,1.6,-a))[...,None]; f=f*(1-.5*w)+lin(wear)*.5*w; ink=np.zeros_like(ink)
        for q in stitch: # a seam: distance from the edge, metres
            d=np.abs(e-q); on=(((um if um.max()>vm.max() else vm)/.011)%1<.62)*(d<.0022); c=np.where(on[...,None],lin('#c9a878'),c); c=c*(1-.35*ss(.006,.002,d)*(1-on))[...,None]; f=np.where(on[...,None],lin('#d8b888'),f)
        if dragon: cx,cy,r=dragon; X,Y=(um-cx)/r*.5+.5,(vm-cy)/r*.5+.5; ok=(X>0)&(X<1)&(Y>0)&(Y<1); m=pic(DR,X,Y)*ok; lo=pic(DR,X+.014,Y+.022)*ok; c=c*(1-.62*m)[...,None]+lin('#e0b070')*(np.clip(lo-m,0,1)*.22)[...,None]; f=f*(1-.60*(m>.5))[...,None]
        return c,f,ink
    return fx
def brass(kind='bar'):
    def fx(col,flat,ink,um,vm,u,v,seed):
        a=noise(um,vm,.30,41+seed%5,2,40,.9); g=noise(um,vm,.12,47,10,90,.4); e=np.minimum(np.minimum(u,1-u)*um.max(),np.minimum(v,1-v)*vm.max()); d=np.clip(.32+.30*a+.3*ss(.010,0,e),0,.85)[...,None]; c=lin('#c89a48')*(1+.10*g)[...,None]*(1-d)+np.array([.070,.045,.018])*d; f=np.broadcast_to(lin('#d8a850'),c.shape).copy(); ink=np.zeros_like(ink)
        if kind=='lock': X,Y=um-um.max()/2,vm-vm.max()*.46; k=(np.hypot(X,Y-.006)<.0075)|((np.abs(X)<.0030)&(Y<.004)&(Y>-.016)); c=np.where(k[...,None],.004,c); f=np.where(k[...,None],.01,f); r=np.minimum(np.hypot(np.abs(X)-um.max()*.40,np.abs(vm-vm.max()/2)-vm.max()*.34),1); c=c*(1-.6*ss(.0065,.0045,r))[...,None]+lin('#f0cc80')*(ss(.0045,.003,r)*.5)[...,None]
        if kind=='buckle': X,Y=np.abs(u-.5)*2,np.abs(v-.5)*2; h=(np.maximum(X/.62,Y/.55)<1); c=np.where(h[...,None],lin('#2c160a')*(1+.2*a)[...,None],c); f=np.where(h[...,None],lin('#3a1e0e'),f); pr=(np.abs(u-.5)<.07)&(v>.10)&(v<.82); c=np.where(pr[...,None],lin('#d8b060'),c); f=np.where(pr[...,None],lin('#e0b45c'),f)
        return c,f,ink
    return fx
def label(col,flat,ink,um,vm,u,v,seed): c=lin3(pic(LAB,u,v)); n=noise(um,vm,.4,53,2,40,1.); return c*(1+.05*n)[...,None],c*1.05,np.zeros_like(ink)
def cloth(tone,dirt=.1):
    def fx(col,flat,ink,um,vm,u,v,seed): g=col.mean(-1,keepdims=True); g=g/max(g.mean(),1e-6); n=noise(um,vm,.5,61+seed%5,2,30,1.2); e=np.minimum(np.minimum(v,1-v),np.minimum(u,1-u)); return lin(tone)*np.clip(.8+.2*g,.5,1.3)*(1-dirt*(.5+.4*n))[...,None],np.broadcast_to(lin(tone)*1.12,col.shape)*(1-.25*ss(.06,0,e))[...,None],np.zeros_like(ink)
    return fx
def prof(v,op): v=np.asarray(v,float); return (.150*(1-v**1.9)+(.030 if not op else .165)*v**1.9+.030*np.sin(np.pi*np.clip(v*1.25,0,1))*(1-.55*op))
def shell(s,op=0):
    top=H if not op else H-.015; hx=lambda v:HL-.010*np.asarray(v)-.006*np.sin(np.pi*np.asarray(v)); wr=lambda X,Y,k:.0040*np.sin(X*23+Y*15+k)+.0030*np.sin(X*9-Y*31+k*2)
    F=lambda sg,o=0.,op=op:(lambda u,v:(sg*hx(v)*(2*u-1)*(1-o*1.5),o*2+(top-o*2)*v,sg*(prof(v,op)-o+(.012*np.sin(np.pi*u)*np.sin(np.pi*v)+wr(2*u,v,sg))*1.)))
    fr=dict(n=(6,6),N=(40,30),F=(1,3),var=0); s.patch(F(1),2*HL,.36,'fabric',(1,1,1),fx=leather(stitch=(.012,),dragon=(HL,.165,.066)),imp=1.45,**fr); s.patch(F(-1),2*HL,.36,'fabric',(1,1,1),fx=leather(stitch=(.012,)),imp=.7,**fr)
    G=lambda sg,o=0.:(lambda u,v:(sg*(hx(v)-o-(.052 if not op else .028)*np.sin(np.pi*u)*np.asarray(v)**1.2),o*2+(top-o*2)*v,sg*(1-2*u)*(prof(v,op)-o)))
    for sg in(1,-1): s.patch(G(sg),.32,.34,'fabric',(1,1,1),fx=leather('#4c2814',stitch=(.010,)),imp=.9,n=(4,5),N=(24,24),F=(2,2),var=0)
    s.quad((-HL,.002,-.15),(HL,.002,-.15),(HL,.002,.15),(-HL,.002,.15),'fabric',fx=leather('#3a1e10'),imp=.2,F=None)
    if op: # the lining
        for sg in(1,-1): f=F(sg,.012); s.patch(lambda u,v,f=f:f(1-u,v),2*HL,.34,'fabric',(1,1,1),fx=cloth('#6a1420',.25),imp=.75,n=(6,4),N=(24,16),F=(1,1),var=0); g=G(sg,.012); s.patch(lambda u,v,g=g:g(1-u,v),.3,.32,'fabric',(1,1,1),fx=cloth('#5c101c',.25),imp=.6,n=(4,4),N=(12,12),F=(1,1),var=0)
        s.quad((-HL+.02,.03,.15),(HL-.02,.03,.15),(HL-.02,.03,-.15),(-HL+.02,.03,-.15),'fabric',fx=cloth('#4a0c16',.3),imp=.4,F=None)
    return top,F
def bar(s,x0,x1,y,z,h=.020,t=.012): s.box(x0,x1,y-h/2,y+h/2,z-t/2,z+t/2,'metal',faces='xXYyZz',lows='xXy',fx=brass(),var=0,imp=1.1,F=None)
def handle(s,z,lean,x=.115,h=.115,y0=H): a=np.linspace(0,np.pi,8); P=[(-x*math.cos(t),y0+h*math.sin(t)**.8*math.cos(lean),z+h*math.sin(t)**.8*math.sin(lean)) for t in a]; s.tube(P,.0115,6,'fabric',(1,1,1),fx=leather('#34190c','#7a4a26'),var=0,F=None,imp=.9); [s.box(q-.016,q+.016,y0-.022,y0+.014,z-.011,z+.011,'metal',faces='xXYZz',fx=brass(),var=0,F=None,imp=.9) for q in(-x,x)]
def corner(s,F): # brass on the lower corners
    for sg in(1,-1):
        for k in(0,1):
            f=F(sg); s.patch(lambda u,v,f=f,k=k,sg=sg:(lambda q:(q[0],q[1],q[2]+sg*.004))(f((.0+.11*u) if k==0 else (.89+.11*u),.0+.17*v*(1-(u if k==0 else 1-u)*.75))),.07,.055,'metal',(1,1,1),fx=brass(),var=0,n=(2,2),F=None,imp=.9)
def strap(s,x,F,op):
    f=F(1); b=F(-1); W=.036
    def g(sg):
        q=F(sg); return lambda u,v:(lambda p:(sg*(x*sg+W*(u-.5)),p[1],p[2]+sg*.0105))(q((sg*(x*sg+W*(u-.5))*sg/HL+1)/2,v*(.97 if not op else .80)))
    for sg in(1,-1): s.patch(g(sg),W,.36,'fabric',(1,1,1),fx=leather('#2e160a','#80502a',stitch=(.004,)),n=(1,6),N=(4,24),F=(1,2),var=0,imp=1.1 if sg>0 else .5)
    if not op: s.patch(lambda u,v:(x+W*(u-.5),H+.017+.010*np.sin(np.pi*v),.042-.084*v),W,.09,'fabric',(1,1,1),fx=leather('#2e160a','#80502a'),n=(1,3),N=(4,8),F=None,var=0)
    v=.60; p=f((x/HL+1)/2,v); p2=f((x/HL+1)/2,v+.05); a=math.atan2(p2[2]-p[2],p2[1]-p[1]); s.push(x,float(p[1]),float(p[2])+.016,rx=-a*-1.); s.box(-.027,.027,-.021,.021,-.004,.004,'metal',faces='xXyYZ',fx=brass('buckle'),var=0,F=None,imp=1.8); s.pop()
def sack(seed=5):
    s=PK(seed); top,F=shell(s,0)
    for z in(.012,-.012): bar(s,-HL+.012,HL-.012,H+.004,z,.026,.014)
    for x in(-HL+.010,HL-.010): s.box(x-.010,x+.010,H-.045,H+.018,-.026,.026,'metal',faces='xXYyZz',fx=brass(),var=0,F=None)
    for x in(-.205,.205): strap(s,x,F,0)
    handle(s,.030,.50); handle(s,-.030,-.62); corner(s,F)
    s.push(0,H-.022,.046,rx=-.10); s.box(-.036,.036,-.030,.030,-.006,.006,'metal',faces='xXyYZ',fx=brass('lock'),var=0,F=(1,1),imp=2.0); s.pop()
    # the paper label, tied to the handle, lying on the front
    s.push(.105,H-.115,.158,rx=-.30,rz=-.16); s.patch(lambda u,v:(-.10+.20*u,-.055+.11*v,.004+.010*np.sin(u*2.6+.3)+.006*v),.20,.11,'fabric',(1,1,1),fx=label,n=(4,1),N=(12,6),F=(1,1),var=0,imp=2.4,ink=False); s.patch(lambda u,v:(.10-.20*u,-.055+.11*v,.002+.010*np.sin((1-u)*2.6+.3)+.006*v),.20,.11,'fabric','#c8b68c',n=(2,1),F=None,var=0,imp=.3); s.pop()
    s.tube([(.012,H-.108,.176),(.055,H-.03,.110),(.108,H+.035,.052)],.0022,4,'fabric','#b89868',var=0,F=None)
    return s
def sack2(seed=6):
    s=PK(seed); top,F=shell(s,1); z=.158
    for sg in(1,-1): bar(s,-HL+.012,HL-.012,top+.004,sg*z,.026,.014); s.box(sg*(HL-.012)-.007,sg*(HL-.012)+.007,top-.012,top+.012,-z,z,'metal',faces='xXYyZz',lows='Zz',fx=brass(),var=0,F=None)
    for x in(-.205,.205): strap(s,x,F,1)
    handle(s,z+.008,1.9,y0=top); handle(s,-z-.008,-1.7,y0=top); corner(s,F)
    s.push(0,top-.026,z+.012,rx=.0); s.box(-.036,.036,-.030,.030,-.006,.006,'metal',faces='xXyYZ',fx=brass('lock'),var=0,F=(1,1),imp=1.6); s.pop()
    # the scrubs, folded: trousers below, shirt on top
    s.push(.60,.0,.075,ry=-.30)
    for (w,d,y0,y1,tn,sd) in((.185,.150,0,.050,'#2456a8',1.),(.170,.140,.046,.098,'#2d68c4',2.)):
        def f(u,v,w=w,d=d,y0=y0,y1=y1,sd=sd): k=lambda t:np.sqrt(np.clip(1-np.clip(1-np.minimum(t,1-t)/.10,0,1)**2.4,0,1)); h=k(u)*k(v); X=w*(2*u-1); Z=d*(1-2*v); return (X,y0+(y1-y0)*(.45+.55*h)+(.004*np.sin(X*27+sd)+.004*np.sin(Z*31-X*9+sd))*h,Z)
        s.patch(f,2*w,2*d,'fabric',(1,1,1),n=(7,6),N=(34,30),F=(2,2),var=0,fx=cloth(tn),imp=1.0,size=(.5,.5)); m=(y1-y0)*.5
        for q in(0,1): s.box(-w,w,y0+m*q*.96,y0+m*(q+1)*.90,-d,d,'fabric',faces='xXZz',lows='z',fx=cloth(tn,.2),var=0,F=None,imp=.8,size=(.5,.5))
    s.patch(lambda u,v:(-.075+.15*u-(.5-u)*.02,.103+.003*np.sin(u*9),.115-.105*v-.05*np.abs(u-.5)*(v)),.15,.11,'fabric',(1,1,1),n=(4,2),N=(12,8),F=None,var=0,fx=cloth('#1b4488'),imp=.9,size=(.5,.5)); s.pop() # collar
    return s
_L=[((.10,1.64,.42),26.,.05),((-1.76,.80,-.80),5.,.02)]
LAMPS=[(loc(p),w,r) for p,w,r in _L]
_w=lambda *q:tuple(loc(p) for p in q)
WALLS=[_w((-.1,.424,-.4),(2.2,.424,-.4),(2.2,.424,-1.46),(-.1,.424,-1.46)),_w((-2.2,.1,-1.46),(2.2,.1,-1.46),(2.2,2.1,-1.46),(-2.2,2.1,-1.46)),_w((2.2,.1,1.5),(2.2,.1,-1.46),(2.2,2.3,-1.46),(2.2,2.3,1.5)),_w((-2.2,.1,-1.46),(-2.2,.1,1.5),(-2.2,2.3,1.5),(-2.2,2.3,-1.46)),_w((-2.3,2.12,-1.5),(2.3,2.12,-1.5),(2.3,2.45,1.8),(-2.3,2.45,1.8)),_w((-2.2,.1,1.5),(2.2,.1,1.5),(2.2,.1,-1.46),(-2.2,.1,-1.46))]

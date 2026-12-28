# the shelter on the roof: x right, y up, z to the open side
from pk import *
Z0,Z1=-1.5,1.5; W=2.2; RF,RB=2.52,2.06 # roof: height in front and at the back
roofy=lambda z:RB+(RF-RB)*(z+1.62)/(1.86+1.62)
BO=[(1.75,2.45,2.95),(1.25,1.85,2.35),(2.1,2.7,3.0),(.95,1.45,1.9),(1.5,1.95,2.2)] # weathered boards: tints on the wood picture
RED,CREAM='#74121e','#b8aa8c'
def camp(seed=3):
    s=PK(seed); r=s.rng; bo=lambda i:BO[i%len(BO)]
    # ---------- pictures painted on
    def tin(tone,rust=.5,wave=.115,amp=.010,along='u'):
        def disp(um,vm,u,v): a=um if along=='u' else vm; return amp*np.sin(a/wave*2*np.pi)
        def fx(col,flat,ink,um,vm,u,v,seed):
            a=um if along=='u' else vm; b=vm if along=='u' else um; e=np.minimum(np.minimum(v,1-v)*p_['lv'],np.minimum(u,1-u)*p_['lu']); streak=noise(a*6,b*.5,3.,40+seed%5,2,60,.8); q=noise(um,vm,2.7,50+seed%7,2,50,1.1); m=ss(1.35-rust*1.5,1.75-rust*1.5,q*.75+streak*.6+ss(.16,0,e)*1.1)
            z=np.array(lin(tone)); ru=np.stack([.16+.05*q,.055+.022*q,.020+.006*q],-1); c=z*(1+.10*noise(um,vm,1.7,61,3,60,.9)[...,None]+.07*streak[...,None]); c=c*(1-m[...,None])+np.clip(ru,.01,1)*m[...,None]; c=c*(1-.55*ss(.35,.9,-np.sin(a/wave*2*np.pi)))[...,None]
            g=ss(.12,0,e+.05*noise(um,vm,2.7,90+seed%7,2,7,1.)); f=np.where((g>.5)[...,None],lin('#7a4428'),z*1.15); f=f*(1-.26*ss(-.2,.9,-np.sin(a/wave*2*np.pi)))[...,None]; return c,f,ink
        p_={}; return dict(disp=disp,fx=fx,_p=p_)
    def T(f,lu,lv,tone,rust=.5,**k): # a corrugated sheet
        q=tin(tone,rust,**{a:k.pop(a) for a in('wave','amp','along') if a in k}); p_=q.pop('_p'); p=s.patch(f,lu,lv,'metal',(1,1,1),var=0,**q,**k); p_['lu'],p_['lv']=p['lu'],p['lv']; return p
    def canvas(tone,dirt=.5,stripes=None,seam=None):
        def fx(col,flat,ink,um,vm,u,v,seed):
            g=col.mean(-1,keepdims=True); g=g/max(g.mean(),1e-6); c=np.broadcast_to(lin(tone),col.shape).copy(); f=c.copy()
            if stripes: k=((um/stripes[0]).astype(int)%2==1)[...,None]; c=np.where(k,lin(stripes[1]),c); f=c.copy()
            q=noise(um,vm,3.1,70+seed%6,2,40,1.2); e=np.minimum(np.minimum(v,1-v),np.minimum(u,1-u)); d=np.clip(dirt*(.5+.38*q+.8*ss(.22,0,e)),0,.85)[...,None]; c=c*np.clip(.72+.28*g,.5,1.3)*(1-d)+np.array([.030,.024,.018])*d
            if seam: a=np.abs((um/seam+.5)%1-.5)*seam; c=c*(1-.35*ss(.016,.004,a))[...,None]; ink=np.maximum(ink,(a<.007)*1.)
            return c,f*(1-.22*ss(.05,.0,e))[...,None],ink
        return fx
    # ---------- floor and the posts
    s.patch(lambda u,v:(-W+2*W*u,.10+0*u,Z1-(Z1-Z0)*v),2*W,Z1-Z0,'plank',(1.05,1.05,1.05),var=0,N=(60,40),F=(1,1)); s.quad((-W,0,Z1),(W,0,Z1),(W,.10,Z1),(-W,.10,Z1),tint=bo(1),imp=.7)
    for i,(x,z,h) in enumerate([(-W+.03,Z1-.05,RF-.10),(W-.03,Z1-.05,RF-.10),(-W+.05,Z0+.05,RB-.06),(W-.05,Z0+.05,RB-.06)]): s.box(x-.055,x+.055,0,h,z-.055,z+.055,tint=bo(1+i%2),faces='xXzZ',imp=.8,Fz=1)
    for x in(-.86,1.0): s.box(x-.05,x+.05,.1,RF-.12,Z1-.10,Z1,tint=bo(1),faces='xXzZ',imp=.9)
    s.beam((-W-.06,RF-.13,Z1-.05),(W+.06,RF-.13,Z1-.05),.11,.13,tint=bo(3),imp=.9)
    for x in(-W+.05,W-.05): s.beam((x,RB-.08,Z0),(x,RF-.13,Z1),.09,.11,tint=bo(1),imp=.45)
    s.far=False
    for z in(-.6,.55): s.beam((-W,roofy(z)-.10,z),(W,roofy(z)-.10,z),.09,.09,tint=bo(1),imp=.45,ends=False)
    s.far=True
    # ---------- back wall: boards seen from inside, tin behind
    s.quad((-W,.1,Z0+.04),(W,.1,Z0+.04),(W,RB,Z0+.04),(-W,RB,Z0+.04),'plank',(.95,.92,.90),long=False,N=(60,30),var=0,imp=.9); T(lambda u,v:(W-2*W*u,.0+RB*v,Z0+0*u),2*W,RB,'#7d8790',.7,imp=.35,F=(1,1))
    # ---------- left wall: upright boards of different length
    x=Z0; i=0
    while x<Z1-.03:
        w=min(r.uniform(.25,.36),Z1-x); g=r.uniform(.006,.022); top=roofy(x)-.10-abs(r.normal(0,.035)); a=r.normal(0,.010); t=bo(int(r.integers(0,5))); y0=r.uniform(.0,.05)
        z0,z1=x+g/2,x+w-g/2; X0,X1=-W-.035,-W-.005; A=lambda X,z,y,a=a,z0=z0:(X,y,z+a*(y-1)); s.quad(A(X0,z0,y0),A(X0,z1,y0),A(X0,z1,top),A(X0,z0,top),tint=t); s.quad(A(X1,z1,y0),A(X1,z0,y0),A(X1,z0,top),A(X1,z1,top),tint=t,imp=.7)
        s.quad(A(X0,z1,y0),A(X1,z1,y0),A(X1,z1,top),A(X0,z1,top),tint=t,imp=.5,F=None); s.quad(A(X1,z0,y0),A(X0,z0,y0),A(X0,z0,top),A(X1,z0,top),tint=t,imp=.5,F=None); x+=w; i+=1
    s.beam((-W-.055,.55,Z0+.05),(-W-.055,.62,Z1-.02),.035,.15,tint=bo(1),up=(0,1,0)); s.beam((-W-.055,.72,Z1-.1),(-W-.055,1.62,Z0+.1),.035,.14,tint=bo(0))
    # ---------- right wall: two sheets of tin
    for (a,b,o,tn,ru) in((Z1+.02,-.12,.030,'#8f9aa3',.45),(.05,Z0-.02,.012,'#6f8a92',.65)):
        h0,h1=roofy(a)-.09,roofy(b)-.09; f=lambda u,v,a=a,b=b,o=o,h0=h0,h1=h1:(W+o+0*u,.02+(h0+(h1-h0)*u-.02)*v,a+(b-a)*u); L=a-b; T(f,L,2.1,tn,ru,imp=1.,N=(int(L/.115*8),16)); f2=lambda u,v,f=f:(lambda q:(q[0]-.012,q[1],q[2]))(f(1-u,v)); T(f2,L,2.1,tn,ru,imp=.6,N=(int(L/.115*8),10))
    # ---------- front, left: a padded door from some flat, boards beside and above it
    s.box(-1.86,-.94,.06,2.06,Z1-.075,Z1-.03,'doors',(1.25,1.15,1.15),faces='Z',px=(545,20,1000,1010),var=0); s.box(-1.86,-.94,.06,2.06,Z1-.075,Z1-.03,tint=(.9,.8,.8),faces='xXyYz',imp=.6)
    s.box(-W,-1.89,.03,RF-.24,Z1-.045,Z1-.01,tint=bo(0),faces='xXYzZ'); s.box(-1.93,-.86,2.10,2.33,Z1-.03,Z1+.005,tint=bo(2),faces='xXyYzZ')
    # ---------- front, right: tin below, a slit with bars, boards above
    T(lambda u,v:(1.05+1.17*u,.04+1.20*v,Z1-.02+0*u),1.17,1.2,'#8b6f52',.55,N=(80,16)); T(lambda u,v:(2.22-1.17*u,.04+1.20*v,Z1-.035+0*u),1.17,1.2,'#8b6f52',.5,imp=.6,N=(80,12))
    s.box(1.02,W+.04,1.20,1.33,Z1-.04,Z1+.02,tint=bo(4)); s.box(1.02,W+.04,1.80,2.02,Z1-.04,Z1+.0,tint=bo(0)); s.box(1.02,W+.02,2.04,2.32,Z1-.045,Z1-.012,tint=bo(1))
    s.far=False
    for x in(1.32,1.62,1.92): s.tube([(x,1.30,Z1-.02),(x,1.82,Z1-.02)],.011,5,tint=(.16,.15,.15))
    s.far=True
    # ---------- the curtain, pulled to the left
    def cu(u,v): fold=np.sin(u*2*np.pi*4.5+.6*np.sin(v*5)); wd=.62-.16*np.sin(np.pi*np.clip(v*1.15-.1,0,1)); return (-.84+wd*u,.16+(2.20-.16)*v,Z1-.12+.055*fold*(.75+.25*np.sin(v*3+u*4)))
    s.patch(cu,1.15,2.04,'fabric',(1,1,1),n=(27,3),N=(110,30),F=(9,1),fx=canvas('#8a1020',.22),var=0,size=(.8,.8)); s.patch(lambda u,v:(lambda q:(q[0],q[1],q[2]-.008))(cu(1-u,v)),1.15,2.04,'fabric',(1,1,1),n=(27,3),N=(80,16),F=(9,1),fx=canvas('#6a0c18',.3),var=0,imp=.55)
    s.tube([(-.86,2.215,Z1-.12),(1.0,2.215,Z1-.12)],.013,5,tint=(.30,.22,.10),F=None)
    # ---------- the roof: tin with real waves, under it dark boards
    wv=.13; nw=int(4.72/wv); X0=-2.36
    def ro(u,v): x=X0+4.72*u; z=1.86-3.48*v; return (x,roofy(z)+.016*np.sin(x/wv*2*np.pi),z)
    T(ro,4.72,3.5,'#77706a',.75,wave=wv,amp=0.,n=(nw*2,1),N=(nw*8,24),F=(12,1),imp=.8); s.patch(lambda u,v:(X0+4.72*u,roofy(-1.62+3.48*v)-.035,-1.62+3.48*v),4.72,3.5,'plank',(.62,.58,.55),N=(60,30),F=(1,1),var=0,imp=.55)
    s.patch(lambda u,v:(X0+4.72*u,roofy(1.86)-.035+(.035+.016*np.sin((X0+4.72*u)/wv*2*np.pi))*v,1.862+0*u),4.72,.05,'metal','#4a3022',n=(nw*2,1),F=None,imp=.8)
    # a sheet of canvas over the left part of it, tied down
    def ta(u,v):
        x=-2.62+3.25*u; z=2.02-3.35*v; side=np.clip((-2.36-x)/.26,0,1); fr=np.clip((z-1.84)/.18,0,1); w=.020*np.sin(x*5.1+z*1.7)+.014*np.sin(x*2.3-z*4.1+1.)+.008*np.sin(x*13+z*2.)
        y=roofy(np.minimum(z,1.86))+.045+w*(1-side)*(1-fr)-side*.52-fr*(.20+.05*np.sin(x*9)); return (x+side*.17+.02*np.sin(z*7)*side,y,z-fr*.07)
    s.patch(ta,3.35,3.4,'fabric',(1,1,1),n=(13,9),N=(90,90),F=(5,4),fx=canvas('#5d6a45',.55,seam=1.05),var=0,size=(.9,.9)); s.patch(lambda u,v:(lambda q:(q[0]+.012*(u>.9),q[1]-.012,q[2]))(ta(1-u,v)),3.35,3.4,'fabric',(1,1,1),n=(13,9),N=(50,50),F=None,fx=canvas('#4a5438',.6),var=0,imp=.28)
    s.push(-.9,roofy(.6)+.075,.6,ry=.4,rz=.02); s.box(-.13,.13,0,.24,-.10,.10,'fabric','#a8a49a',fx=canvas('#9b958a',.35),n=(1,1),F=None); s.box(-.13,.13,0,.24,-.10,.10,'fabric','#a8a49a',faces='',F=None); s.pop() # block of stone
    for x,z,q in((1.55,.62,.17),(-1.75,-.75,.13)): s.push(x,roofy(z)+q,z,rx=.13); s.ring(.23,.105,14,6,F=(8,3),var=0,tint='#201f22'); s.pop()
    s.push(.35,roofy(-.4)+.06,-.4,ry=1.35,rx=.02); s.beam((0,0,-.75),(0,0,.75),.22,.035,tint=bo(0),F=None); s.pop()
    # ---------- the awning of a dead café, faded stripes
    def aw(u,v): x=-1.52+3.24*u; z=1.70+1.18*v; sag=np.sin(np.pi*u)*np.sin(np.pi*v); return (x,2.47-.33*v-.10*sag+.012*np.sin(u*2*np.pi*7)*v,z)
    st=(.216,CREAM); s.patch(lambda u,v:aw(u,1-v),3.24,1.24,'fabric',(1,1,1),n=(12,3),N=(90,34),F=(4,1),fx=canvas(RED,.34,st),var=0,size=(.7,.7),imp=1.05); s.patch(lambda u,v:(lambda q:(q[0],q[1]-.012,q[2]))(aw(u,v)),3.24,1.24,'fabric',(1,1,1),n=(12,3),N=(60,20),F=(4,1),fx=canvas(RED,.5,st),var=0,imp=.55)
    def va(u,v): sc=np.abs(np.sin((3.24*u)/.216*np.pi/1.)); a=aw(u,1.); return (a[0],a[1]-(.17+.05*sc)*(1-v),a[2]+.012+.012*np.sin(u*2*np.pi*7)*(1-v))
    s.patch(va,3.24,.2,'fabric',(1,1,1),n=(30,1),N=(120,5),F=(4,1),fx=canvas(RED,.3,st),var=0,size=(.7,.7),imp=1.1); s.patch(lambda u,v:(lambda q:(q[0],q[1],q[2]-.01))(va(1-u,v)),3.24,.2,'fabric',(1,1,1),n=(30,1),N=(60,3),F=None,fx=canvas(RED,.5,st),var=0,imp=.4)
    for x in(-1.50,1.70): s.tube([(x,0,2.90),(x,2.13,2.86)],.022,6,tint=(.22,.20,.19),F=(4,1)); s.far=False; s.tube([(x,2.11,2.86),(x+np.sign(x)*.55,.02,3.35)],.006,4,'fabric','#8a8068'); s.far=True
    # ---------- three boards to walk on in front of the door
    for i,(x,z,a) in enumerate(((-.42,2.10,.03),(.02,2.16,-.02),(.47,2.06,.05))): s.push(x,.035,z,ry=a); s.beam((0,0,-.62),(0,0,.62),.38,.035,tint=bo(i+1)); s.pop()
    # ---------- inside: bed on a pallet
    s.push(1.06,0,-.94); s.box(-1.02,1.04,.10,.24,-.46,.42,tint=bo(1),faces='xXYZ',imp=.6)
    def soft(x0,x1,y0,y1,z0,z1,tone,dirt,e=.10,n=(6,4),px=.9): # soft box: top with rounded sides
        def f(u,v): a=np.clip((u-.0)/1,0,1); X=x0+(x1-x0)*a; Z=z1+(z0-z1)*v; k=lambda t:(1-np.clip(1-np.minimum(t,1-t)/e,0,1)**2.2)**.5; h=k(u)*k(v); return (X,y0+(y1-y0)*(.25+.75*h)+.010*np.sin(X*9+Z*5)*h,Z)
        s.patch(f,x1-x0,z1-z0,'fabric',(1,1,1),n=n,N=(40,24),fx=canvas(tone,dirt),var=0,size=(px,px),F=(2,2)); s.box(x0,x1,y0-.02,y0+(y1-y0)*.26,z0,z1,'fabric',faces='xXZ',fx=canvas(tone,dirt),var=0,imp=.7,F=None)
    soft(-1.0,1.02,.24,.42,-.44,.40,'#b8ad98',.30,.07,(8,4)); soft(-.98,-.50,.40,.55,-.34,.28,'#d8d0c0',.16,.28,(5,4))
    def bl(u,v): X=-.42+1.48*u; Z=.47-.93*v; d=np.clip((.40-Z)/.0001,0,1); fr=np.clip((Z-.38)/.09,0,1); w=.022*np.sin(X*11+Z*6)+.016*np.sin(X*5-Z*13+2); return (X,.455+w*(1-fr)-fr*(.24+.05*np.sin(X*6)),np.minimum(Z,.425+.02*np.sin(X*15)*fr))
    s.patch(bl,1.48,1.15,'fabric',(1,1,1),n=(12,7),N=(60,46),F=(3,3),fx=canvas('#8d1626',.16,(.37,'#6e0f1c')),var=0,size=(.6,.6)); s.pop()
    # crate with the radio, a candle, a tin cup
    s.push(-1.50,.10,-.98,ry=.16); s.box(-.36,.36,0,.52,-.27,.27,tint=bo(4),faces='xXYZ'); s.far=False
    for y in(.05,.41): s.box(-.375,.375,y,y+.08,.27,.288,tint=bo(0),faces='xXyYZ',imp=.9)
    s.box(-.25,.25,.52,.81,-.10,.12,'bits',(1.25,1.2,1.1),faces='Z',px=(326,406,700,620),var=0,imp=1.5); s.box(-.25,.25,.52,.81,-.10,.12,tint=(.9,.8,.7),faces='xXY',imp=.8); s.tube([(.20,.80,-.02),(.36,1.52,-.10)],.005,4,tint=(.8,.8,.85))
    s.push(-.30,.52,.14); s.lathe([(.001,0),(.032,0),(.032,.10),(.001,.105)],8,'fabric',tint='#e6dcc2',var=0); s.lathe([(.001,.104),(.010,.122),(.0055,.142),(.001,.158)],6,'fabric',tint='#ffd890',glow=1.,var=0); s.pop(); s.pop(); s.far=True
    # the wall of traces: a map, pictures and papers with a red thread
    z=Z0+.052; s.far=False; s.box(-.72,.70,1.02,1.82,z,z+.022,'fabric','#8a6a44',faces='xXyYZ',fx=canvas('#80603c',.18),var=0); z+=.026
    for x,y,w,h,lay,px,a in((-.40,1.47,.40,.33,'bits',(326,802,596,1022),.04),(.02,1.52,.20,.27,'bits2',(640,566,830,790),-.05),(.42,1.50,.30,.31,'pics2',(16,528,488,1008),.03),(-.52,1.16,.17,.22,'bits',(842,626,1022,822),-.07),(-.16,1.19,.22,.22,'bits2',(640,310,830,560),.05),(.18,1.20,.24,.20,'bits',(326,802,596,1022),-.03),(.52,1.19,.16,.20,'bits',(706,626,842,822),.06)):
        s.push(x,y,z+r.uniform(0,.006),rz=a); s.quad((-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,.004),(-w/2,h/2,.004),lay,(1.35,1.3,1.2),px=px,var=.04,imp=1.7); s.pop()
    TH=[(-.40,1.60),(.02,1.62),(.42,1.62),(.18,1.26),(-.40,1.60),(-.52,1.24),(-.16,1.27),(.42,1.62),(.52,1.26)]
    for a,b in zip(TH,TH[1:]): s.beam((*a,z+.016),(*b,z+.016),.006,.004,'fabric','#c01526',up=(0,0,1),ends=False,imp=.8,var=0)
    # three bags of blood on hooks, a shelf with bottles on the left wall
    for x in(1.02,1.30,1.58): s.quad((x-.085,1.20,Z0+.075),(x+.085,1.20,Z0+.075),(x+.085,1.49,Z0+.075),(x-.085,1.49,Z0+.075),'bits2',(1.2,1.1,1.1),px=(640,8,830,300) if x!=1.30 else (846,8,1016,300),var=.03,imp=1.5); s.box(x-.075,x+.075,1.21,1.47,Z0+.045,Z0+.073,'fabric','#6a0a16',faces='xXyY',imp=.7)
    s.box(-W+.02,-W+.24,1.18,1.21,-.55,.75,tint=bo(1),faces='XYyZz',imp=.8)
    for z,rr,h,c in((-.42,.04,.24,'#2f5a38'),(-.28,.035,.20,'#6a3410'),(-.12,.05,.13,'#b8b0a0'),(.10,.045,.27,'#1c3a4a'),(.26,.04,.17,'#7a1420'),(.44,.06,.10,'#8a7a50')): s.lathe([(rr,1.21),(rr,1.21+h*.62),(rr*.36,1.21+h*.78),(rr*.36,1.21+h),(.001,1.21+h)],7,'fabric',c,x=-W+.13,z=z,var=.1,imp=.9)
    s.far=True
    # the lantern
    s.push(.10,1.52,.42); s.far=False; s.tube([(0,.29,0),(0,.90,0)],.005,4,tint=(.2,.18,.16)); s.far=True; s.lathe([(.001,0),(.075,.0),(.085,.035),(.06,.055)],9,'metal',(.30,.20,.12),F=(5,1)); s.lathe([(.052,.055),(.066,.12),(.052,.185)],9,'fabric',tint='#ffcf7a',glow=1.,var=0,F=(5,1)); s.lathe([(.06,.185),(.075,.20),(.035,.255),(.030,.285),(.001,.29)],9,'metal',(.30,.20,.12),F=(5,1)); s.pop()
    # ---------- outside: rain barrel, crate, aerial, pole with the red lamp
    s.push(W+.42,0,1.02); s.lathe([(.27,0),(.305,.30),(.305,.60),(.275,.90),(.285,.91)],12,'fabric','#1f4f7a',fx=canvas('#22527c',.45),F=(7,1)); s.patch(lambda u,v:(.28*v*np.sin(u*2*np.pi),.86+0*u,.28*v*np.cos(u*2*np.pi)),.9,.28,'metal',(.03,.04,.05),n=(12,1),F=None,var=0,imp=.5) if False else s.lathe([(.28,.905),(.001,.88)],12,'metal',(.05,.06,.08),F=(7,1),imp=.6); s.pop()
    s.push(-W-.52,0,1.12,ry=-.22); s.box(-.32,.32,0,.42,-.24,.24,tint=bo(0),faces='xXYzZ',imp=.9); s.box(-.30,.30,.42,.56,-.20,.20,'fabric','#4d5a48',faces='xXYzZ',fx=canvas('#46523c',.4),imp=.9,F=None); s.pop()
    s.push(-1.62,roofy(-1.0),-1.0); s.tube([(0,0,0),(0,1.25,0)],.016,5,tint=(.55,.56,.60),F=(3,1)); s.far=False; s.beam((0,1.18,-.48),(0,1.18,.48),.014,.014,'metal',(.6,.62,.66))
    for i,l in enumerate((.38,.33,.29,.25,.21)): s.beam((-l,1.18,-.44+i*.21),(l,1.18,-.44+i*.21),.010,.010,'metal',(.6,.62,.66),ends=False)
    s.far=True; s.pop()
    s.push(W+.34,0,-.55); s.tube([(0,0,0),(0,4.35,0)],.045,7,tint=(.40,.38,.38),F=(4,1)); s.lathe([(.001,4.35),(.15,4.35),(.15,4.40)],9,'metal',(.16,.15,.16),F=(5,1)); s.grp=1; s.ink=False; s.lathe([(.125,4.40),(.135,4.55),(.115,4.72)],9,'metal',(1,1,1),F=(5,1),imp=.3); s.grp=0; s.ink=True; s.lathe([(.16,4.72),(.17,4.75),(.07,4.84),(.001,4.86)],9,'metal',(.16,.15,.16),F=(5,1)); s.far=False
    for x,z in((-.55,-1.0),(.55,-.75),(.45,.9)): s.tube([(0,3.2,0),(x*1.0,.0,z)],.006,3,tint=(.3,.3,.32))
    s.far=True; s.pop(); return s
LAMPS=[((.10,1.64,.42),26.,.05),((-1.76,.80,-.80),5.,.02)]
WALLS=[((-9,0,9),(9,0,9),(9,0,-1.75),(-9,0,-1.75)),((-9,0,-1.75),(9,0,-1.75),(9,9,-1.75),(-9,9,-1.75))]
if __name__=='__main__':
    s=camp(); n=sum(p['n'][0]*p['n'][1]*2 for p in s.P); f=sum(p['F'][0]*p['F'][1]*2 for p in s.P if p['F']); b=sum(p['N'][0]*p['N'][1]*2 for p in s.P); print(len(s.P),'patches',n,'triangles near',f,'far',b,'for the light; area %.1f'%sum(p['lu']*p['lv']*p['imp']**2 for p in s.P)); print('points per metre %.0f'%s.layout(1536)); X=np.concatenate([s.grid(p,p['n'])[0].reshape(-1,3) for p in s.P]); print(X.min(0),X.max(0))

# furniture and things. Every function builds round (0,0), front to +z, and gives back the boxes that nobody walks through: (x0,x1,z0,z1,height)
from hkit import *
sn,cs=math.sin,math.cos
WARM='#ffb060'; CAND='#ff9a48'; COLD='#cfe8ff'; GREEN='#c8ffd8'; REDL='#ff3a24'
def legs(k,x,z,h,r,mat='wood',y0=0.,taper=.7):
    for a in(-1,1):
        for b in(-1,1): k.lathe([(r*taper,y0),(r,h)],a*x,b*z,mat,n=5)
def bed(k,w=1.7,l=2.05,col='#6a1c24',seed=1,made=True):
    k.bbox(-w/2,w/2,.20,.36,-l/2,l/2,'wood',b=.01); k.bbox(-w/2-.05,w/2+.05,0,1.22,-l/2-.09,-l/2,'woodv',b=.015); k.add('btn',[(-w/2+.1,.42,-l/2+.012),(w/2-.1,.42,-l/2+.012),(w/2-.1,1.12,-l/2+.012),(-w/2+.1,1.12,-l/2+.012)],[[0,1,2,3]],col='#4a2024'); k.bbox(-w/2-.04,w/2+.04,0,.60,l/2,l/2+.07,'woodv',b=.015); [k.lathe([(.05,1.22),(.03,1.27),(.055,1.33),(.0001,1.39)],x*(w/2+.02),-l/2-.045,'wood',n=8) for x in(-1,1)]
    k.pillow(0,.44,0,w-.05,.26,l-.05,'fab',e=.14,nu=12,nv=4,col='#b9ad94'); [k.pillow(x*w*.245,.62,-l/2+.27,w*.42,.17,.42,'fab',e=.5,col='#c9bfa8',nu=12,nv=5) for x in(-1,1)]
    if made:
        r=np.random.default_rng(seed); a,b,c,d=r.uniform(0,6,4); W=w/2+.02
        def f(u,v): x=(u-.5)*2; z=-l*.20+(l*.70-.03)*v; e=max(0,abs(x)-.80)/.20; X=np.sign(x)*(min(abs(x),.80)/.80*W+.035*sn(z*9+a)*e+.03*e); y=.585+.016*sn(z*7+x*5+a)+.012*sn(x*11+b)-e*(.30+.03*sn(z*8+c)); return(X,y,z)
        k.grid(f,14,9,'fab',col=col); k.pillow(0,.60,-l*.20,w*.98,.09,.22,'fab',e=.4,col=col)
    return [(-w/2-.05,w/2+.05,-l/2-.1,l/2+.08,.66)]
def ironbed(k,seed=1,col='#5a5a4e'): # narrow bed of iron
    w,l=.92,1.95
    for z,h in((-l/2,1.05),(l/2,.80)):
        k.tube([(-w/2,0,z),(-w/2,h-.08,z),(-w/2+.09,h,z),(w/2-.09,h,z),(w/2,h-.08,z),(w/2,0,z)],.019,'iron',n=6); [k.bar((x,.34,z),(x,h,z),.009,'iron',n=4) for x in(-.27,-.09,.09,.27)]
    k.bbox(-w/2,w/2,.30,.36,-l/2,l/2,'iron',b=.005); k.pillow(0,.43,0,w-.03,.17,l-.04,'fab',e=.14,nu=12,nv=4,col='#a89c84'); k.pillow(0,.55,-l/2+.24,.66,.14,.36,'fab',e=.5,col='#c2b8a0'); r=np.random.default_rng(seed); a,b=r.uniform(0,6,2)
    def f(u,v): x=(u-.5)*2; z=-l*.10+(l*.58)*v; e=max(0,abs(x)-.76)/.24; return(np.sign(x)*(min(abs(x),.76)/.76*w/2+.03*e+.02*sn(z*9+a)*e),.525+.014*sn(z*8+x*4+b)-e*(.20+.03*sn(z*7)),z)
    k.grid(f,12,8,'fab',col=col); return [(-w/2-.04,w/2+.04,-l/2-.05,l/2+.05,.60)]
HEX=[(-.24,-1.03),(.24,-1.03),(.39,-.52),(.21,1.03),(-.21,1.03),(-.39,-.52)]
def coffin(k,lid='off',base=.34,mat='wood',inn='#7a1420',seed=0):
    O=[(x,z) for x,z in HEX]; I=[(x*.88,z*.955) for x,z in HEX]; n=6; y0,y1=base,base+.50
    for i in range(n):
        a,b=O[i],O[(i+1)%n]; c,d=I[i],I[(i+1)%n]; k.add(mat,[(a[0],y0,a[1]),(b[0],y0,b[1]),(b[0],y1,b[1]),(a[0],y1,a[1])],[[3,2,1,0]]); k.add(mat,[(a[0],y1,a[1]),(b[0],y1,b[1]),(d[0],y1,d[1]),(c[0],y1,c[1])],[[0,3,2,1]],bits=WET)
        q=lambda s,o:((a[0]+(b[0]-a[0])*s)+o*((b[1]-a[1])),(a[1]+(b[1]-a[1])*s)-o*(b[0]-a[0]))
        if lid!='closed': k.add('btn',[(c[0],y0+.14,c[1]),(d[0],y0+.14,d[1]),(d[0],y1-.01,d[1]),(c[0],y1-.01,c[1])],[[0,1,2,3]],col=inn)
    if lid!='closed': k.add('btn',[(x,y0+.15,z) for x,z in I],[[5,4,3,2,1,0]],col=inn); k.pillow(0,y0+.21,-.76,.36,.13,.28,'fab',col='#c9bfa8')
    if base>.1: [k.bbox(x0,x1,0,base,z-.045,z+.045,'woodd',b=.01) for z in(-.62,.62) for x0,x1 in((-.30,-.22),(.22,.30))]; [k.bbox(-.34,.34,base-.07,base,z-.05,z+.05,'woodd',b=.01) for z in(-.62,.62)]
    for x,z in((.31,-.1),(.255,.42),(-.31,-.1),(-.255,.42)): sg=1 if x>0 else -1; k.tube([(x+sg*.02,y0+.27,z-.09),(x+sg*.065,y0+.25,z-.07),(x+sg*.065,y0+.25,z+.07),(x+sg*.02,y0+.27,z+.09)],.011,'brass',n=5)
    n0=len(k.P); L=[(x*1.04,z*1.02) for x,z in HEX]; M_=[(x*.72,z*.84) for x,z in HEX]
    for i in range(n):
        a,b=L[i],L[(i+1)%n]; c,d=M_[i],M_[(i+1)%n]; k.add(mat,[(a[0],0,a[1]),(b[0],0,b[1]),(b[0],.045,b[1]),(a[0],.045,a[1])],[[3,2,1,0]]); k.add(mat,[(a[0],.045,a[1]),(b[0],.045,b[1]),(d[0],.115,d[1]),(c[0],.115,c[1])],[[0,3,2,1]],bits=WET)
    k.add(mat,[(x,.115,z) for x,z in M_],[[5,4,3,2,1,0]],bits=WET); k.add('btn',[(x,0,z) for x,z in L],[[0,1,2,3,4,5]],col=inn)
    # a small brass bat on the lid
    B=[(0,-.06),(.05,-.02),(.10,-.09),(.21,-.05),(.16,.03),(.09,.02),(.04,.08),(0,.12),(-.04,.08),(-.09,.02),(-.16,.03),(-.21,-.05),(-.10,-.09),(-.05,-.02)]; k.add('brass',[(x,.121,z-.35) for x,z in B],[[i,0,j] for i,j in()] or [list(range(len(B)))[::-1]]) if False else k.add('brass',[(0,.122,-.33)]+[(x,.119,z-.35) for x,z in B],[[0,(i+1)%14+1,i+1] for i in range(14)])
    h=[]
    if lid=='closed': k.move(n0,(0,y1,0))
    elif lid=='ajar': k.spin(n0,np.zeros(3),ry=.30); k.move(n0,(.20,y1,.10))
    elif lid=='lean': k.spin(n0,np.zeros(3),rx=math.pi/2-.16); k.move(n0,(.02,1.03,-1.30)); h=[(-.42,.42,-1.42,-1.1,1.9)]
    elif lid=='off': k.spin(n0,np.zeros(3),ry=.12); k.move(n0,(.92,.0,.08)); h=[(.50,1.34,-.95,1.1,.14)]
    elif lid=='none':
        del k.P[n0:]
    return [(-.42,.42,-1.05,1.05,y1)]+h
def wardrobe(k,w=1.3,h=2.15,d=.62,open_=False):
    k.bbox(-w/2,w/2,.08,h,-d/2,d/2,'woodv',b=.012); k.bbox(-w/2-.05,w/2+.05,h,h+.09,-d/2,d/2+.05,'wood',b=.02); k.bbox(-w/2-.02,w/2+.02,0,.10,-d/2,d/2+.02,'woodd',b=.01); k.pic(-w/2+.05,w/2-.05,.14,h-.05,d/2+.006,'bits2',(322,640,634,1024)); return [(-w/2-.03,w/2+.03,-d/2,d/2+.04,h)]
def drawers(k,w=1.05,h=.92,d=.48,mat='wood'):
    k.bbox(-w/2,w/2,.08,h,-d/2,d/2,mat,b=.01); k.bbox(-w/2-.03,w/2+.03,h,h+.035,-d/2,d/2+.03,mat,b=.008,bits=WET); legs(k,w/2-.05,d/2-.05,.10,.03); k.pic(-w/2+.03,w/2-.03,.11,h-.02,d/2+.005,'bits2',(0,640,316,1024)); return [(-w/2,w/2,-d/2,d/2+.02,h)]
def stand(k): # night table
    k.bbox(-.24,.24,.16,.56,-.19,.19,'wood',b=.01); k.bbox(-.27,.27,.56,.59,-.21,.21,'wood',b=.008,bits=WET); legs(k,.20,.15,.18,.022); k.pic(-.21,.21,.20,.54,.194,'bits2',(0,640,316,826)); return [(-.27,.27,-.21,.21,.6)]
def table(k,w=1.6,d=.85,h=.76,mat='wood',cloth=None):
    k.bbox(-w/2,w/2,h-.04,h,-d/2,d/2,mat,b=.01,skipb=False,bits=WET); k.bbox(-w/2+.07,w/2-.07,h-.12,h-.04,-d/2+.06,d/2-.06,mat,b=0); legs(k,w/2-.10,d/2-.09,h-.04,.036,mat)
    if cloth:
        def f(u,v): x=(u-.5)*2; z=(v-.5)*2; ex=max(0,abs(x)-.80)/.2; ez=max(0,abs(z)-.74)/.26; return(np.sign(x)*(min(abs(x),.80)/.80*(w/2+.012)+.03*ex),h+.008-(ex+ez-ex*ez*.3)*.21-.012*sn(x*22+z*17)*(ex+ez),np.sign(z)*(min(abs(z),.74)/.74*(d/2+.012)+.03*ez))
        k.grid(lambda u,v:f(u,1-v),20,10,'fab',col=cloth)
    return [(-w/2,w/2,-d/2,d/2,h)]
def round_table(k,r=.52,h=.74,cloth=None):
    k.lathe([(.0001,h-.035),(r,h-.035),(r+.012,h-.017),(r,h),(.0001,h)],0,0,'wood',n=20,bits=WET); k.lathe([(.20,0),(.17,.03),(.05,.07),(.04,.30),(.065,.42),(.035,.55),(.10,h-.03)],0,0,'wood',n=10); return [(-r*.8,r*.8,-r*.8,r*.8,h)]
def chair(k,col=None,tip=False):
    k.bbox(-.21,.21,.43,.465,-.21,.21,'wood',b=.012,skipb=False); [k.bar((x,0,.185),(x,.44,.18),.017,'wood',n=5) for x in(-.185,.185)]; [k.tube([(x,0,-.21),(x,.45,-.19),(x,.95,-.25)],.017,'wood',n=5) for x in(-.185,.185)]; k.bbox(-.20,.20,.84,.95,-.262,-.235,'wood',b=.008,skipb=False); [k.bar((x,.46,-.19),(x,.85,-.245),.010,'wood',n=4) for x in(-.09,0,.09)]
    if col: k.pillow(0,.485,0,.40,.07,.40,'fab',col=col,e=.3)
    return [(-.22,.22,-.26,.22,.5)]
def sofa(k,w=1.95,col='#5a2a2c',back='btn'):
    D=.86; k.bbox(-w/2,w/2,.10,.34,-D/2,D/2-.04,'fab',b=.03,col=col); n=max(1,round((w-.36)/.72)); cw=(w-.40)/n; [k.pillow(-w/2+.20+cw*(i+.5),.415,.05,cw-.01,.19,.70,'fab',e=.22,col=col,nu=12) for i in range(n)]
    def bk(u,v): a=v*1.15; return((u-.5)*(w-.26),.36+.56*v,-D/2+.30-.17*v-.05*sn(v*3)+.0) # leaning back
    k.grid(bk,2,3,back,col=col); k.tube([(-w/2+.11,.93,-D/2+.09),(0,.965,-D/2+.09),(w/2-.11,.93,-D/2+.09)],.075,'fab',n=8,col=col); k.bbox(-w/2+.05,w/2-.05,.30,.92,-D/2,-D/2+.06,'fab',b=.02,col=col)
    for x in(-1,1): k.bbox(x*(w/2-.11)-.10,x*(w/2-.11)+.10,.10,.56,-D/2+.02,D/2-.04,'fab',b=.03,col=col); k.tube([(x*(w/2-.11),.57,-D/2+.02),(x*(w/2-.11),.57,D/2-.02)],.115,'fab',n=8,col=col)
    legs(k,w/2-.10,D/2-.12,.11,.03); return [(-w/2,w/2,-D/2,D/2,.62)]
def armchair(k,col='#3c4a34'): return sofa(k,.98,col)
def bookcase(k,w=1.2,h=2.1,d=.30,seed=1,full=1.):
    r=np.random.default_rng(seed); k.bbox(-w/2,-w/2+.03,0,h,-d/2,d/2,'woodv',b=0); k.bbox(w/2-.03,w/2,0,h,-d/2,d/2,'woodv',b=0); k.add('woodd',[(-w/2,0,-d/2+.01),(w/2,0,-d/2+.01),(w/2,h,-d/2+.01),(-w/2,h,-d/2+.01)],[[0,1,2,3]]); k.bbox(-w/2-.03,w/2+.03,h,h+.06,-d/2,d/2+.03,'wood',b=.012); n=int((h-.1)/.36); 
    for i in range(n+1):
        y=.08+i*(h-.10)/n; k.bbox(-w/2+.03,w/2-.03,y-.025,y,-d/2+.01,d/2,'wood',b=0,skipb=False) if i<n+1 else 0
        if i<n and r.random()<full: a=r.uniform(0,.25)*1024; e=min(w-.06,.97)*r.uniform(.72,1.); m=r.integers(2); px=(a,2 if m==0 else 202,a+e/1.33*1024*.98,199 if m==0 else 399); x=-w/2+.03+r.uniform(0,w-.06-e); hh=min(.26,(h-.1)/n-.05); k.pic(x,x+e,y,y+hh,d/2-.05,'bits',px); k.add('dark',[(x,y+hh*.86,d/2-.055),(x+e,y+hh*.86,d/2-.055),(x+e,y+hh*.86,-d/2+.02),(x,y+hh*.86,-d/2+.02)],[[0,1,2,3]])
    return [(-w/2,w/2,-d/2,d/2,h)]
def tv(k,on=True):
    k.bbox(-.62,.62,.12,.52,-.23,.23,'wood',b=.012,bits=WET); legs(k,.54,.17,.14,.024); k.pic(-.58,.58,.15,.50,.236,'bits2',(322,640,634,1024)); k.bbox(-.36,.36,.52,1.02,-.24,.20,'woodd',b=.025); k.pic(-.355,.355,.53,1.01,.206,'bits',(706,404,1022,622)); [k.bar((0,1.02,0),(x,1.42,-.05),.005,'steel',n=3) for x in(-.26,.30)]
    if on: k.light(-.05,.78,.62,'#a8c8ff',16,.22,tv=1); k.add('glow',[(-.30,.59,.216),(.115,.59,.216),(.115,.955,.216),(-.30,.955,.216)],[[0,1,2,3]],col='#90b4e0',glow=.55)
    return [(-.62,.62,-.23,.23,1.0)]
def radio(k): k.bbox(-.27,.27,0,.31,-.11,.11,'wood',b=.04,bits=WET); k.pic(-.255,.255,.012,.300,.1115,'bits',(326,406,700,620)); return []
def piano(k):
    k.bbox(-.74,.74,.0,1.18,-.30,.02,'woodd',b=.012,bits=WET); k.bbox(-.76,.76,1.18,1.22,-.32,.04,'woodd',b=.01,bits=WET); k.bbox(-.74,.74,.58,.70,.02,.32,'woodd',b=.01,bits=WET,skipb=False); [k.bbox(x-.045,x+.045,0,.60,.22,.31,'woodd',b=.01,bits=WET) for x in(-.69,.69)]; [k.bbox(x-.06,x+.06,.70,.80,.02,.32,'woodd',b=.012,bits=WET) for x in(-.68,.68)]
    for i in(0,1): V=[(-.615+.615*i,.725,.29),(.615*i,.725,.29),(.615*i,.735,.15),(-.615+.615*i,.735,.15)]; k.add('bits' if 'bits' in MAT else 'fab',V,[[0,1,2,3]],uv=[(600/1024,1-920/1024),(1022/1024,1-920/1024),(1022/1024,1-828/1024),(600/1024,1-828/1024)])
    k.add('paper',[(-.24,.86,.055),(.24,.86,.055),(.24,1.14,.025),(-.24,1.14,.025)],[[0,1,2,3]],col='#b8a888'); [k.bbox(x-.12,x+.12,.10,.16,.02,.10,'brass',b=.01) for x in()]; k.lathe([(.03,1.22),(.03,1.24),(.012,1.26),(.012,1.36),(.02,1.37)],-.6,-.12,'brass',n=7); return [(-.76,.76,-.32,.33,1.2)]
def stool(k,col='#4a2024'): k.lathe([(.0001,.46),(.19,.45),(.20,.50),(.17,.55),(.0001,.56)],0,0,'fab',n=14,col=col); k.lathe([(.16,0),(.03,.06),(.03,.46)],0,0,'woodd',n=8); return [(-.17,.17,-.17,.17,.5)]
def bag(k,x,y,z,ry=0.,s=1.,lie=False): # one blood bag, standing or lying
    n=len(k.P); w,h=.115*s,.18*s
    for sg,px in((1,(640,0,830,300)),(-1,(832,0,1022,300))):
        nu,nv=4,4; V=[];U=[]
        for j in range(nv+1):
            for i in range(nu+1): u,v=i/nu,j/nv; X=(u-.5)*w*sg; V.append((X,v*h,sg*(.004+.021*s*(sn(u*math.pi)*sn(min(v*1.25,1)*math.pi))**.6))); U.append(((px[0]+(px[2]-px[0])*u)/1024,1-(px[3]-(px[3]-px[1])*v)/1024))
        k.add('bits2' if 'bits2' in MAT else 'fab',V,[[j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i] for j in range(nv) for i in range(nu)],uv=U,bits=WET)
    if lie: k.spin(n,np.zeros(3),rx=-math.pi/2); k.move(n,(0,.022,h/2))
    k.spin(n,np.zeros(3),ry=ry); k.move(n,(x,y,z))
for q in('pics1','pics2','bits','bits2'): MAT[q]=(q,(1,1,1),0)
def fridge(k,open_=True):
    w,h,d=.68,1.62,.62
    if not open_: k.bbox(-w/2,w/2,.05,h,-d/2,d/2,'enam',b=.04); k.pic(-.22,.16,.86,1.28,d/2+.004,'bits',(842,626,1022,822)); k.bbox(-w/2+.05,-w/2+.08,.95,1.25,d/2,d/2+.05,'steel',b=.008,skipb=False); k.bbox(-w/2,w/2,.60,.62,d/2-.005,d/2+.006,'dark',b=0); return [(-w/2,w/2,-d/2,d/2,h)]
    t=.05; k.bbox(-w/2,-w/2+t,.05,h,-d/2,d/2,'enam',b=.012); k.bbox(w/2-t,w/2,.05,h,-d/2,d/2,'enam',b=.012); k.bbox(-w/2,w/2,h-t,h,-d/2,d/2,'enam',b=.012,skipb=False); k.bbox(-w/2+t,w/2-t,.05,.16,-d/2,d/2,'enam',b=0); k.add('glow',[(-w/2+t,.16,-d/2+.05),(w/2-t,.16,-d/2+.05),(w/2-t,h-t,-d/2+.05),(-w/2+t,h-t,-d/2+.05)],[[0,1,2,3]],col='#b8c8c8',glow=.45)
    for i,y in enumerate((.52,.86,1.20)): k.bbox(-w/2+t,w/2-t,y-.012,y,-d/2+.05,d/2-.05,'steel',b=0,skipb=False); [bag(k,x,y,-.02+.05*((i+j)%2),.12*(j-1),1.18) for j,x in enumerate((-.19,-.06,.07,.20)) if (i*4+j)%5!=3]
    [bag(k,x,.162,.0,.1,1.18) for x in(-.16,.02,.17)]
    n=len(k.P); k.bbox(0,w,.05,h,0,.07,'enam',b=.025,skipb=False); k.pic(.14,.52,.86,1.28,.0745,'bits',(842,626,1022,822)); k.bbox(w-.09,w-.06,.95,1.25,.07,.12,'steel',b=.008,skipb=False); [k.bbox(.06,w-.06,y,y+.07,-.08,.0,'enam',b=.008,skipb=False) for y in(.35,.75,1.15)]; k.spin(n,np.zeros(3),ry=-1.9); k.move(n,(-w/2,0,d/2+.005)); k.light(0,1.15,.05,COLD,14,.12); return [(-w/2,w/2,-d/2,d/2,h),(-w/2-.26,-w/2+.02,d/2,d/2+.66,h)]
def counter(k,w=1.8,sink=True,seed=1):
    k.bbox(-w/2,w/2,.10,.86,-.29,.27,'creamv',b=0); k.bbox(-w/2,w/2,0,.10,-.29,.21,'dark',b=0); k.bbox(-w/2-.01,w/2+.01,.86,.90,-.30,.31,'stoned',b=.008,skipb=False,bits=WET); n=max(1,round(w/.6))
    for i in range(n): x=-w/2+(i+.5)*w/n; q=w/n/2-.012; k.bbox(x-q,x+q,.13,.66,.27,.288,'creamv',b=.006); k.bbox(x-q,x+q,.68,.84,.27,.288,'cream',b=.006); [k.lathe([(.012,0),(.016,.012),(.0001,.02)],0,0,'brass',n=6) or (k.spin(len(k.P)-1,np.zeros(3),rx=-math.pi/2) if False else k.move(len(k.P)-1,(x,y,.295))) for y in(.76,.60)]
    if sink: x=-w/2+.42; k.grid(lambda u,v:(x+(u-.5)*.50,.902-.15*min(1,min(u,1-u)*9)*min(1,min(v,1-v)*7),(.5-v)*.38+.0),12,10,'porc'); k.tube([(x,.90,-.22),(x,1.14,-.22),(x,1.18,-.17),(x,1.16,-.07),(x,1.12,-.06)],.012,'steel',n=6); [k.lathe([(.018,.90),(.022,.95),(.010,.96)],x+q,-.22,'brass',n=6) for q in(-.09,.09)]
    return [(-w/2,w/2,-.30,.31,.9)]
def cooker(k): k.bbox(-.30,.30,.0,.88,-.29,.29,'enam',b=.012); k.pic(-.295,.295,.06,.87,.293,'bits',(2,802,318,1022)); [k.lathe([(.085,.885),(.085,.895),(.03,.90),(.0001,.895)],x,z,'iron',n=10) for x in(-.14,.14) for z in(-.13,.13)]; k.bbox(-.30,.30,.88,1.02,-.29,-.27,'enam',b=.006); return [(-.30,.30,-.29,.29,.9)]
def pot(k,r=.12,h=.15,mat='copper'): k.lathe([(.0001,0),(r*.95,0),(r,h),(r*1.05,h+.008),(r*.96,h),(r*.9,.02),(.0001,.02)],0,0,mat,n=14); k.bbox(r,r+.17,h-.03,h-.012,-.014,.014,mat,b=0,skipb=False); return []
def cupboard(k,w=1.2,h=.72,d=.33): k.bbox(-w/2,w/2,0,h,-d/2,d/2,'creamv',b=.01,skipb=False); n=max(1,round(w/.5)); [k.bbox(-w/2+i*w/n+.012,-w/2+(i+1)*w/n-.012,.02,h-.02,d/2,d/2+.018,'creamv',b=.007,skipb=False) for i in range(n)]; [k.lathe([(.011,0),(.015,.012),(.0001,.018)],-w/2+(i+(.86 if i%2==0 else .14))*w/n,d/2+.026,'brass',n=6,cap=0) if False else k.bbox(-w/2+(i+(.86 if i%2==0 else .14))*w/n-.010,-w/2+(i+(.86 if i%2==0 else .14))*w/n+.010,.09,.11,d/2+.018,d/2+.036,'brass',b=.004,skipb=False) for i in range(n)]; return []
def tub(k):
    def f(u,v,o=0.): a=2*math.pi*u; r=.52+.48*(v**.42); y=.16+.44*v+.03*v*abs(cs(a))**3; return(cs(a)*.36*r*(1+o),y-o*.35,sn(a)*.82*r*(1+o*.45))
    k.grid(lambda u,v:f(1-u,v,.07),24,6,'enam'); k.grid(lambda u,v:f(u,v),24,6,'porc'); k.grid(lambda u,v:(lambda a,b:tuple(a[i]*(1-v)+b[i]*v for i in range(3)))(f(u,1.,0),(cs(2*math.pi*u)*.36*1.12,.645+.03*abs(cs(2*math.pi*u))**3,sn(2*math.pi*u)*.82*1.05)),24,1,'porc'); k.add('red',[(cs(2*math.pi*i/20)*.31,.44,sn(2*math.pi*i/20)*.72) for i in range(20)],[list(range(20))[::-1]],col='#3a0206')
    k.add('porc',[(cs(2*math.pi*i/16)*.21,.17,sn(2*math.pi*i/16)*.45) for i in range(16)],[list(range(16))[::-1]])
    for x in(-.22,.22):
        for z in(-.50,.50): k.pillow(x,.09,z,.09,.18,.11,'brass',e=.7,nu=8,nv=4)
    k.tube([(0,.0,-.92),(0,.80,-.92),(0,.86,-.88),(0,.84,-.76)],.016,'brass',n=6); return [(-.40,.40,-.96,.86,.62)]
def basin(k): k.lathe([(.14,0),(.09,.08),(.07,.60),(.12,.72)],0,-.03,'porc',n=10); k.grid(lambda u,v:((u-.5)*.58,.86-.13*min(1,min(u,1-u)*6)*min(1,min(v,1-v)*6),(.5-v)*.42),12,10,'porc'); k.bbox(-.29,.29,.72,.855,-.21,.21,'porc',b=.03,skipb=False) if False else None; k.grid(lambda u,v:(cs(2*math.pi*(1-u))*(.13+.17*v),.70+.158*v,sn(2*math.pi*(1-u))*(.10+.115*v)),18,3,'porc'); k.tube([(0,.86,-.17),(0,.98,-.17),(0,.98,-.07)],.011,'brass',n=5); return [(-.29,.29,-.21,.21,.86)]
def mirror(k,w=.6,h=.8,cloth=True): k.bbox(-w/2,w/2,0,h,0,.03,'brass',b=.012,skipb=False); k.add('plain',[(-w/2+.05,.05,.032),(w/2-.05,.05,.032),(w/2-.05,h-.05,.032),(-w/2+.05,h-.05,.032)],[[0,1,2,3]],col='#20262c',bits=FLAT|WET); (k.grid(lambda u,v:((u-.5)*(w+.10),h+.03-(h*.92)*(1-v)-.04*sn(u*7)*(1-v),.055+.018*sn(u*31)*(1-v*.8)+.02*(1-v)),18,5,'fab',col='#9a9078') if cloth else None); return []
def crate(k,s=.62,h=.52): k.bbox(-s/2,s/2,0,h,-s/2,s/2,'woodl',b=.006); [(k.pic(-s/2,s/2,0,h,s/2+.003,'bits2',(836,566,1022,790)),k.spin(len(k.P)-1,np.zeros(3),ry=a)) for a in(0,math.pi/2,math.pi,-math.pi/2)]; return [(-s/2,s/2,-s/2,s/2,h)]
def boxc(k,w=.46,h=.36,d=.36): k.bbox(-w/2,w/2,0,h,-d/2,d/2,'plain',b=0,col='#6a4c2c'); k.pic(-w/2,w/2,0,h,d/2+.002,'bits2',(640,566,830,790)); k.add('plain',[(-w/2,h+.002,.03),(w/2,h+.002,.03),(w/2,h+.002,-.03),(-w/2,h+.002,-.03)],[[0,1,2,3]],col='#9a7c50'); return [(-w/2,w/2,-d/2,d/2,h)]
def barrel(k,h=.86): k.lathe([(.27,0),(.33,h*.28),(.345,h*.5),(.33,h*.72),(.27,h),(.24,h-.02),(.0001,h-.02)],0,0,'woodv',n=16); [k.lathe([(r+.004,y-.022),(r+.008,y),(r+.004,y+.022)],0,0,'iron',n=16) for r,y in((.292,.08),(.340,h*.36),(.340,h*.64),(.292,h-.08))]; return [(-.29,.29,-.29,.29,h)]
def bottle(k,c=0,h=.29): k.lathe([(.0001,0),(.036,.0),(.037,h*.58),(.013,h*.76),(.013,h),(.0001,h)],0,0,('glassg','glassb','red')[c%3],n=8); return []
def plate(k): k.lathe([(.0001,.004),(.07,.004),(.115,.018),(.112,.022),(.07,.010),(.0001,.010)],0,0,'enam',n=14); return []
def glass(k): k.lathe([(.032,0),(.004,.012),(.004,.075),(.030,.105),(.036,.165),(.030,.13),(.0001,.105)],0,0,'red',n=9); return []
def newspaper(k): k.add('bits',[(-.17,.006,.12),(.17,.006,.12),(.17,.006,-.12),(-.17,.006,-.12)],[[0,1,2,3]],uv=[(328/1024,1-1018/1024),(594/1024,1-1018/1024),(594/1024,1-830/1024),(328/1024,1-830/1024)]); return []
def papers(k,seed=1,n=7,R_=.7):
    r=np.random.default_rng(seed)
    for i in range(n):
        x,z=r.uniform(-R_,R_,2); a=r.uniform(0,6.28); c,s=cs(a),sn(a); y=.004+.0015*i; V=[(x+c*u-s*v,y+.012*r.random()*(j in(1,)),z+s*u+c*v) for j,(u,v) in enumerate(((-.105,.148),(.105,.148),(.105,-.148),(-.105,-.148)))]
        if i%3==0: k.add('bits',V,[[0,1,2,3]],uv=[(328/1024,1-1018/1024),(594/1024,1-1018/1024),(594/1024,1-830/1024),(328/1024,1-830/1024)])
        else: k.add('paper',V,[[0,1,2,3]])
    return []
def shards(k,seed=1,n=16,R_=.42,col='#5a7a78'): # broken glass on the floor: loud
    r=np.random.default_rng(seed)
    for i in range(n): x,z=r.normal(0,R_*.5,2); a=r.uniform(0,6.28,1)[0]; q=r.uniform(.025,.075); V=[(x+q*cs(a+t)*f,.004+r.uniform(0,.018),z+q*sn(a+t)*f) for t,f in((0,1.4),(2.2,.8),(4.1,1.))]; k.add('plain',V,[[2,1,0]],col=col,bits=FLAT|WET)
    return []
def rubble(k,seed=1,n=14,R_=.7,mat='brick'):
    r=np.random.default_rng(seed)
    for i in range(n):
        m=len(k.P); a,b,c=r.uniform(.05,.12),r.uniform(.03,.07),r.uniform(.04,.09); k.bbox(-a,a,0,b*2,-c,c,mat if i%3 else 'plast',b=.008,skipb=False); k.spin(m,np.zeros(3),ry=r.uniform(0,6),rx=r.uniform(-.4,.4),rz=r.uniform(-.4,.4)); d=abs(r.normal(0,R_*.5)); t=r.uniform(0,6.28); k.move(m,(d*cs(t),.0,d*sn(t)))
    return []
def planks(k,seed=1,n=6,L=1.5):
    r=np.random.default_rng(seed)
    for i in range(n): m=len(k.P); k.bbox(-L/2*r.uniform(.6,1),L/2*r.uniform(.6,1),0,.022,-.055,.055,'woodd',b=.004,skipb=False); k.spin(m,np.zeros(3),ry=r.uniform(-.5,.5)+(1.2 if i%4==3 else 0),rx=r.uniform(-.06,.06),rz=r.uniform(-.05,.05)); k.move(m,(r.uniform(-.25,.25),.02+i*.026,r.uniform(-.3,.3)))
    return []
# ---- lamps
def candle(k,h=.14,r=.022,w=3.2,lit=True,l=True): k.lathe([(r*1.25,0),(r*1.1,.01),(r,h),(r*.7,h+.004),(.0001,h-.004)],0,0,'wax',n=8,glow=0.); k.bar((0,h-.004,0),(0,h+.012,0),.002,'dark',n=3); (k.flame(0,h+.012,0,.085) or (k.light(0,h+.07,0,CAND,w,.035) if l else None)) if lit else None; return []
def candles(k,n=5,R_=.22,seed=1,w=2.4): # a group that burns down
    r=np.random.default_rng(seed); 
    for i in range(n): t=i/n*6.28+r.uniform(-.4,.4); d=R_*r.uniform(.3,1.); h=r.uniform(.07,.26); m=len(k.P); f0=len(k.flames); candle(k,h,r.uniform(.022,.034),0,l=False); k.move(m,(d*cs(t),0,d*sn(t))); k.flames[f0][0]+=d*cs(t); k.flames[f0][2]+=d*sn(t)
    k.light(0,.34,0,CAND,w*n*.7,.07); k.lathe([(R_*1.25,.0),(R_*1.1,.010),(.0001,.012)],0,0,'wax',n=12); return []
def candelabra(k,h=.42,arms=3,w=2.8): # on a table
    k.lathe([(.075,0),(.06,.018),(.016,.04),(.012,h*.5),(.022,h*.55),(.012,h*.62),(.012,h)],0,0,'brass',n=8,bits=WET); P=[(0,h)]
    for i in range(arms-1): a=math.pi*i*2/(arms-1); x=.14*cs(a); z=.14*sn(a); k.tube([(0,h*.55,0),(x*.55,h*.50,z*.55),(x,h*.62,z),(x,h*.80,z)],.007,'brass',n=5,bits=WET); P.append((x,h*.80,z))
    for p in P: x,y,z=(p[0],p[1],0) if len(p)==2 else p; m=len(k.P); f0=len(k.flames); k.lathe([(.024,0),(.028,.012),(.012,.012)],0,0,'brass',n=7); candle(k,.13,.013,0,l=False); k.move(m,(x,y,z)); k.flames[f0][0]+=x; k.flames[f0][1]+=y; k.flames[f0][2]+=z
    k.light(0,h+.20,0,CAND,w*arms,.07); return []
def standcandle(k,h=1.45,w=3.2): # tall iron candle stand on the floor
    k.lathe([(.18,0),(.16,.02),(.03,.06),(.018,.12),(.018,h*.55),(.035,h*.58),(.018,h*.62),(.018,h-.05),(.07,h-.02),(.08,h)],0,0,'iron',n=8); m=len(k.P); f0=len(k.flames); candle(k,.22,.034,0,l=False); k.move(m,(0,h,0)); k.flames[f0][1]+=h; k.light(0,h+.32,0,CAND,w*2,.05); return [(-.13,.13,-.13,.13,h)]
def sconce(k,w=9.,col=WARM,lit=True,room=None): # on a wall: back at z=0
    k.lathe([(.0001,-.012),(.055,-.012),(.055,.0),(.03,.012),(.0001,.014)],0,0,'brass',n=10,bits=WET); k.spin(len(k.P)-1,np.zeros(3),rx=-math.pi/2) if False else None; k.tube([(0,0,0),(0,-.05,.07),(0,-.02,.12),(0,.03,.12)],.009,'brass',n=5,bits=WET); k.lathe([(.022,.03),(.05,.05),(.075,.11),(.085,.17),(.078,.17),(.045,.055),(.0001,.045)],0,.12,'plain',n=12,col='#e8c890' if lit else '#6a5a44',glow=1.6 if lit else 0,bits=FLAT|(GLOW if lit else WET)); 
    if lit: k.light(0,.24,.14,col,w,.06)
    return []
def bulb(k,y=2.45,h=3.4,w=22.,col=WARM,shade=True,lit=True): # hangs from the ceiling
    k.bar((0,y+.10,0),(0,h,0),.006,'dark',n=3); k.lathe([(.05,h-.03),(.06,h),(.0001,h)][::-1],0,0,'iron',n=8,cap=False)
    if shade: k.lathe([(.03,y+.13),(.05,y+.12),(.20,y+.02),(.21,y+.01)],0,0,'enam',n=14,col='#2a4a3a'); k.lathe([(.205,y+.012),(.048,y+.112),(.0001,y+.115)][::1],0,0,'enam',n=14)
    k.lathe([(.0001,y-.045),(.022,y-.035),(.030,y-.005),(.022,y+.03),(.014,y+.06),(.0001,y+.07)],0,0,'plain',n=8,col='#ffd9a0' if lit else '#3a3a36',glow=6. if lit else 0,bits=FLAT|(GLOW if lit else WET)); 
    if lit: k.light(0,y-.07,0,col,w,.045)
    return []
def chandelier(k,y=2.35,h=3.4,n=6,R_=.42,w=2.2,lit=1.):
    k.bar((0,y+.30,0),(0,h,0),.008,'brass',n=4); k.lathe([(.0001,h-.05),(.09,h-.04),(.10,h),(.0001,h)][:3],0,0,'brass',n=10); k.lathe([(.0001,y-.10),(.03,y-.07),(.06,y),(.03,y+.05),(.02,y+.16),(.05,y+.22),(.015,y+.30)],0,0,'brass',n=10,bits=WET); r=np.random.default_rng(int(y*100)+n)
    for i in range(n):
        a=2*math.pi*i/n; c,s=cs(a),sn(a); k.tube([(c*.04,y+.02,s*.04),(c*R_*.5,y-.09,s*R_*.5),(c*R_*.92,y-.05,s*R_*.92),(c*R_,y+.05,s*R_)],.008,'brass',n=5,bits=WET); m=len(k.P); f0=len(k.flames); on=r.random()<lit; k.lathe([(.024,0),(.032,.014),(.012,.014)],0,0,'brass',n=7); candle(k,.11,.013,0,lit=on,l=False); k.move(m,(c*R_,y+.05,s*R_)); 
        if on: k.flames[f0][0]+=c*R_; k.flames[f0][1]+=y+.05; k.flames[f0][2]+=s*R_
    k.light(0,y+.30,0,CAND,w*n*lit,.22); return []
def floorlamp(k,h=1.62,w=20.,col=WARM,shade='#c88a50'): k.lathe([(.15,0),(.14,.02),(.02,.05),(.013,.08),(.013,h-.22)],0,0,'brass',n=8,bits=WET); k.lathe([(.20,h-.28),(.12,h)],0,0,'fab',n=16,cap=False,col=shade,glow=.75,bits=GLOW); k.lathe([(.118,h),(.198,h-.28)],0,0,'fab',n=16,cap=False,col=shade,glow=1.1,bits=GLOW); k.light(0,h-.14,0,col,w,.07); return [(-.10,.10,-.10,.10,h)]
def tablelamp(k,h=.44,w=12.,shade='#a86a3a'): k.lathe([(.07,0),(.075,.02),(.02,.05),(.05,.13),(.02,.20),(.010,.24),(.010,h-.12)],0,0,'brass',n=8,bits=WET); k.lathe([(.15,h-.19),(.08,h)],0,0,'fab',n=14,cap=False,col=shade,glow=.8,bits=GLOW); k.lathe([(.078,h),(.148,h-.19)],0,0,'fab',n=14,cap=False,col=shade,glow=1.2,bits=GLOW); k.light(0,h-.10,0,WARM,w,.05); return []
def lantern(k,w=7.,col=REDL): # red lantern with bars
    k.lathe([(.07,0),(.075,.02),(.05,.03)],0,0,'iron',n=8); k.lathe([(.048,.03),(.056,.10),(.048,.19)],0,0,'plain',n=10,cap=False,col=col,glow=2.2,bits=FLAT|GLOW); k.lathe([(.06,.19),(.065,.21),(.02,.26),(.0001,.27)],0,0,'iron',n=8); [k.bar((cs(a)*.064,.02,sn(a)*.064),(cs(a)*.060,.20,sn(a)*.060),.004,'iron',n=3) for a in(0,math.pi/2,math.pi,-math.pi/2)]; k.tube([(-.05,.21,0),(-.045,.31,0),(.045,.31,0),(.05,.21,0)],.004,'iron',n=3); k.light(0,.30,0,col,w,.07); return []
def tube_(k,y=3.05,L=1.25,w=34.,col=GREEN,lit=True): k.bbox(-L/2-.04,L/2+.04,y,y+.06,-.06,.06,'enam',b=.008,skipb=False); k.tube([(-L/2,y-.03,0),(L/2,y-.03,0)],.018,'plain',n=7,col='#e0ffe8' if lit else '#4a5450',glow=5.5 if lit else 0,bits=FLAT|(GLOW if lit else WET)); [k.bbox(x-.02,x+.02,y-.05,y,-.022,.022,'enam',b=0,skipb=False) for x in(-L/2,L/2)]; (k.light(0,y-.06,0,col,w,.03,kind='tube',L=L) if lit else None); return []
# ---- walls and windows
def picture(k,cell,w=.62,h=None): # hangs flat on a wall, cell: (sheet, points)
    lay,px=cell; h=h or w*(px[3]-px[1])/(px[2]-px[0]); k.bbox(-w/2,w/2,-h/2,h/2,0,.032,'woodd',b=.004,skipb=False); k.pic(-w/2,w/2,-h/2,h/2,.0335,lay,px,bits=WET if lay.startswith('pics') else 0); return []
LORD={'nero':('pics1',(0,0,512,512)),'vesper':('pics1',(512,0,1024,512)),'grigore':('pics1',(0,512,512,1024)),'varga':('pics1',(512,512,1024,1024)),'drac':('pics2',(0,0,512,512)),'torn':('pics2',(512,0,1024,512)),'castle':('pics2',(0,512,512,1024)),'wanted':('pics2',(520,516,1016,1020)),'rules':('bits',(0,402,320,800)),'plan':('bits2',(2,2,638,638)),'keys':('bits2',(836,304,1022,560)),'stairs':('bits2',(836,796,1022,1022)),'cal':('bits2',(640,304,830,560)),'clock':('bits',(322,626,518,822))}
def sheet(k,cell,w=.4,h=None): lay,px=cell; h=h or w*(px[3]-px[1])/(px[2]-px[0]); k.pic(-w/2,w/2,-h/2,h/2,.006,lay,px); return []
def clock(k,r=.17): 
    px=LORD['clock'][1]; k.add('bits',[(r*cs(2*math.pi*i/20),r*sn(2*math.pi*i/20),.035) for i in range(20)],[list(range(20))],uv=[((420+97*cs(2*math.pi*i/20))/1024,1-(724-97*sn(2*math.pi*i/20))/1024) for i in range(20)]); k.add('brass',[(r*cs(2*math.pi*i/20)*1.02,r*sn(2*math.pi*i/20)*1.02,z) for z in(0,.035) for i in range(20)],[[i,(i+1)%20,(i+1)%20+20,i+20] for i in range(20)]); return []
def curtain(k,w=1.3,h=2.3,col='#6a1a20',open_=.42,y0=.06,seed=1): # two halves on a rod, hangs at z=.10 in front of the wall
    k.bar((-w/2-.14,y0+h+.03,.10),(w/2+.14,y0+h+.03,.10),.014,'brass',n=6); [k.ball((x,y0+h+.03,.10),.030,'brass',n=7) for x in(-w/2-.15,w/2+.15)]; r=np.random.default_rng(seed)
    for sg in(-1,1):
        a,b=r.uniform(0,6,2); W=(w/2+.10); q=W*(1-open_)
        def f(u,v): x=sg*(W-q*u*(1-.10*sn(v*3.1))); amp=.040+.012*(1-v); z=.10+amp*sn(u*(q/.13)*2*math.pi*.5+a)+.010*sn(v*5+b+u*9); return(x,y0+h*v+.012*sn(u*20+a)*(1-v),z)
        g=(lambda u,v:f(1-u,v)) if sg>0 else f; k.grid(g,max(8,int(q/.13*3)),5,'fab',both=True,col=col)
    return []
def boards(k,w=1.2,h=1.6,n=3,seed=1): # planks nailed over a window: z=0 is the wall
    r=np.random.default_rng(seed)
    for i in range(n): m=len(k.P); y=h*(i+.5)/n; k.bbox(-w/2-.16,w/2+.16,-.075,.075,.0,.026,'woodd',b=.005,skipb=False); k.spin(m,np.zeros(3),rz=r.uniform(-.16,.16)); k.move(m,(r.uniform(-.05,.05),y,.002*i))
    return []
def radiator(k,n=9): [k.bbox(-n*.03+i*.06,-n*.03+i*.06+.046,.12,.68,.05,.16,'enam',b=.018,skipb=False) for i in range(n)]; [k.tube([(-n*.03-.03,y,.105),(n*.03+.02,y,.105)],.016,'enam',n=6) for y in(.18,.62)]; [k.bar((x,0,.105),(x,.18,.105),.013,'enam',n=5) for x in(-n*.03-.02,n*.03)]; return [(-n*.03,n*.03,.0,.17,.7)]
def leaf(k,w=.98,h=2.4,a=1.9,side=1): # room door that stands open: hinge at (0,0), closed it would reach to +x*side
    n=len(k.P); t=.042; k.bbox(0,w,.01,h,-t/2,t/2,'creamv',b=.004,skipb=False)
    for sg in(1,-1): k.pic(0 if sg>0 else -w,w if sg>0 else 0,.01,h,t/2+.002,'doors',(4,4,508,1020)); (k.spin(len(k.P)-1,np.zeros(3),ry=math.pi) if sg<0 else None)
    for z in(.055,-.055): k.tube([(w-.07,h*.44,z*.4),(w-.07,h*.44,z),(w-.17,h*.44,z)],.009,'brass',n=5,bits=WET)
    if side<0: [p.update(V=p['V']*np.array([-1,1,1]),F=[f[::-1] for f in p['F']],UV=[u[::-1] for u in p['UV']]) for p in k.P[n:]]
    k.spin(n,np.zeros(3),ry=a*-side); c,s=cs(a),sn(a); R_=[]; m=4
    for i in range(m): d=(i+.6)/m*w; R_.append((side*c*d-.03,side*c*d+.03,s*d-.03,s*d+.03,h))
    return R_
def flatdoor(k,num=1,w=1.0,h=2.25): # closed door of a flat in a wall: z=0 is the wall
    k.bbox(-w/2,w/2,0,h,-.0,.030,'woodd',b=0); k.pic(-w/2,w/2,0,h,.0315,'doors',(512,4,1020,1020)); [k.bbox(a,b,0,h+.12,0,.05,'woodv',b=.008) for a,b in((-w/2-.12,-w/2),(w/2,w/2+.12))]; k.bbox(-w/2-.12,w/2+.12,h,h+.12,0,.05,'wood',b=.008); k.bbox(-w/2-.16,w/2+.16,h+.12,h+.17,0,.08,'wood',b=.01); k.tube([(w/2-.10,1.02,.03),(w/2-.10,1.02,.085),(w/2-.20,1.02,.085)],.010,'brass',n=5,bits=WET); x0=602+(num-1)*70; k.pic(-.07,.07,h+.0-.36,h-.17,.034,'bits',(x0,928,x0+66,1020)); k.bbox(-w/2-.02,w/2+.02,0,.018,.03,.45,'fab',b=.004,col='#4a3a2a'); return []
def mailboxes(k,nx=4,ny=3): [k.bbox(-nx*.15+i*.30+.005,-nx*.15+(i+1)*.30-.005,j*.36+.005,(j+1)*.36-.005,0,.14,'enam',b=.006,skipb=False,col='#3c4a40') for i in range(nx) for j in range(ny)]; [k.pic(-nx*.15+i*.30+.01,-nx*.15+(i+1)*.30-.01,j*.36+.01,(j+1)*.36-.01,.1412,'bits',(522,626,678,822)) for i in range(nx) for j in range(ny)]; return []
def rug(k,w=3.,d=2.): k.add('rug',[(-w/2,.012,d/2),(w/2,.012,d/2),(w/2,.012,-d/2),(-w/2,.012,-d/2)],[[0,1,2,3]],uv=[(0,0),(1,0),(1,1),(0,1)]); k.add('fab',[(-w/2,.0,d/2),(w/2,.0,d/2),(w/2,.012,d/2),(-w/2,.012,d/2),(w/2,0,-d/2),(-w/2,0,-d/2),(-w/2,.012,-d/2),(w/2,.012,-d/2)],[[0,1,2,3],[1,4,7,2],[4,5,6,7],[5,0,3,6]],col='#4a2a20'); return []
def runner(k,L=8.,w=1.7): # carpet along x
    n=max(1,int(round(L/w/8))); 
    for i in range(n): a,b=-L/2+L*i/n,-L/2+L*(i+1)/n; k.add('runner',[(a,.012,w/2),(b,.012,w/2),(b,.012,-w/2),(a,.012,-w/2)],[[0,1,2,3]],uv=[(0,(a+L/2)/w),(0,(b+L/2)/w),(1,(b+L/2)/w),(1,(a+L/2)/w)])
    for sg in(-1,1): V=[(-L/2,0,sg*w/2),(L/2,0,sg*w/2),(L/2,.012,sg*w/2),(-L/2,.012,sg*w/2)]; k.add('fab',V,[[0,1,2,3] if sg>0 else [3,2,1,0]],col='#4a1418')
    return []
def plant(k,seed=1,h=1.15,dead=True):
    r=np.random.default_rng(seed); k.lathe([(.0001,0),(.13,0),(.19,.34),(.21,.35),(.21,.38),(.18,.38),(.17,.33),(.0001,.33)],0,0,'plain',n=14,col='#7a3c24'); k.add('dark',[(.17*cs(t),.335,-.17*sn(t)) for t in np.linspace(0,6.28,10)[:-1]],[list(range(9))])
    for i in range(7):
        a=r.uniform(0,6.28); l=h*r.uniform(.55,1.); b=r.uniform(.12,.42); P=[(0,.33,0),(cs(a)*b*.35,.33+l*.4,sn(a)*b*.35),(cs(a)*b,.33+l*.82,sn(a)*b),(cs(a)*b*1.5,.33+l*(.78 if dead else 1.),sn(a)*b*1.5)]; k.tube(P,[.010,.007,.005,.002],'woodd',n=4)
        for j in range(4): q=np.array(P[1+j%3])+r.uniform(-.03,.03,3); t=r.uniform(0,6.28); L=r.uniform(.10,.19); d=np.array([cs(t),-.9 if dead else .3,sn(t)])*L; w=np.array([-sn(t),0,cs(t)])*L*.22; o=np.cross(d,w); o=o/np.linalg.norm(o)*.003; V=[q,q+d*.5+w,q+d,q+d*.5-w,q-o,q+d*.5+w-o,q+d-o,q+d*.5-w-o]; V=V if np.dot(normal(np.array(V),[0,1,2,3]),o)>0 else V[4:]+V[:4]; k.add('plain',V,[[0,1,2,3],[7,6,5,4]],col='#4a3c1c' if dead else '#2c4a24')
    return [(-.19,.19,-.19,.19,.8)]
def coatrack(k,col='#17141c'):
    k.lathe([(.22,0),(.20,.03),(.03,.07),(.022,.12),(.022,1.72),(.035,1.78),(.0001,1.82)],0,0,'wood',n=8); [k.tube([(0,1.62,0),(cs(a)*.14,1.60,sn(a)*.14),(cs(a)*.17,1.68,sn(a)*.17)],.010,'wood',n=4) for a in np.linspace(0,6.28,6)[:-1]]
    for i,(a,c) in enumerate(((.4,col),(2.6,'#5a1820'))):
        def f(u,v): t=a+(u-.5)*(1.5+.5*(1-v)); r=.10+.13*(1-v)+.02*sn(u*26+i); return(cs(t)*r+cs(a)*.05,.52+1.10*v,sn(t)*r+sn(a)*.05)
        k.grid(lambda u,v:f(1-u,v),14,5,'fab',both=True,col=c)
    return [(-.2,.2,-.2,.2,1.7)]
def rack(k,w=1.8,n=11,seed=1): # rail full of capes
    [k.bar((x,0,z),(x,1.62,0),.016,'iron',n=5) for x in(-w/2,w/2) for z in(-.24,.24)]; k.bar((-w/2,1.62,0),(w/2,1.62,0),.016,'iron',n=6); r=np.random.default_rng(seed); C=['#141018','#5e1018','#1c1a2c','#2a0c12','#3a1c40','#141018']
    for i in range(n):
        x=-w/2+.12+(w-.24)*i/(n-1)+r.uniform(-.02,.02); a=r.uniform(-.25,.25); q=r.uniform(0,6); c=C[r.integers(len(C))]; L=r.uniform(1.05,1.30); W=r.uniform(.20,.25)
        def f(u,v): t=(u-.5)*2; return(x+.030*sn(t*7+q)*(1.2-v)+a*.1*t,1.58-L*(1-v)-.09*abs(t)**1.6*v,t*W*(1.25-.45*v**3))
        k.grid(f,10,4,'fab',both=True,col=c); k.tube([(x,1.58,0),(x,1.66,0),(x+.02,1.68,0)],.005,'steel',n=3)
    return [(-w/2-.05,w/2+.05,-.28,.28,1.7)]
def sheets(k,w=1.9,h=1.55,col='#b8b2a4',seed=1,y=2.12): # a wet sheet on a line
    r=np.random.default_rng(seed); a,b=r.uniform(0,6,2)
    def f(u,v): return((u-.5)*w,y-h*(1-v)-.05*sn(u*math.pi)*v+.02*sn(u*9+a)*(1-v),.055*sn(u*11+a)*(1.1-v)+.03*sn(u*23+b)*(1-v)+.04*sn(v*4+a))
    k.grid(f,18,7,'fab',both=True,col=col); [k.bbox(x-.008,x+.008,y-.03,y+.045,-.012,.012,'woodl',b=0,skipb=False) for x in(-w/2+.06,0,w/2-.06)]; return []
def rope(k,a,b,sag=.06): k.tube([tuple(np.array(a)*(1-t)+np.array(b)*t-np.array([0,sag*4*t*(1-t),0])) for t in np.linspace(0,1,7)],.006,'plain',n=3,col='#8a7a5c'); return []
def washer(k): k.bbox(-.32,.32,.04,.90,-.31,.29,'enam',b=.03); k.lathe([(.20,0),(.20,.03),(.16,.035),(.15,.01),(.0001,.0)],0,0,'steel',n=18); m=len(k.P)-1; k.spin(m,np.zeros(3),rx=math.pi/2) if False else k.P[m].update(V=np.array([(x,z*-1+.44,y+.29) for x,y,z in k.P[m]['V']])); k.bbox(-.30,.30,.76,.86,.29,.30,'enam',b=0,col='#4a5a5a'); return [(-.32,.32,-.31,.31,.9)]
def basket(k,seed=1): k.lathe([(.0001,.0),(.22,.0),(.28,.36),(.29,.38),(.26,.36),(.21,.02)],0,0,'woodl',n=14); k.pillow(0,.34,0,.48,.20,.48,'fab',col='#a8a090',e=.8,nu=10); return [(-.26,.26,-.26,.26,.4)]
def ivstand(k,b=True,h=1.9): k.bar((0,.06,0),(0,h,0),.011,'steel',n=6); [k.bar((0,.08,0),(cs(a)*.26,.03,sn(a)*.26),.010,'steel',n=4) for a in np.linspace(0,6.28,6)[:-1]]; k.tube([(-.13,h+.03,0),(-.11,h-.02,0),(.11,h-.02,0),(.13,h+.03,0)],.007,'steel',n=4); [bag(k,x,h-.02-.245,0,.1,1.3) for x in((-.12,.12) if b else ())]; k.tube([(-.12,h-.26,0),(-.10,h-.55,.05),(-.02,h-.8,.09),(.05,h-1.05,.06)],.0045,'red',n=4) if b else None; return [(-.12,.12,-.12,.12,1.6)]
def steeltable(k,w=1.7,d=.68,h=.84): k.bbox(-w/2,w/2,h-.03,h,-d/2,d/2,'steel',b=.008,skipb=False,bits=WET); k.bbox(-w/2+.03,w/2-.03,.22,.24,-d/2+.03,d/2-.03,'steel',b=0,skipb=False); [k.bar((x,0,z),(x,h-.03,z),.018,'steel',n=6) for x in(-w/2+.05,w/2-.05) for z in(-d/2+.05,d/2-.05)]; return [(-w/2,w/2,-d/2,d/2,h)]
def shelf(k,w=1.5,h=1.95,d=.42,n=4,fill='bags',seed=1): # iron shelf
    r=np.random.default_rng(seed); [k.bar((x,0,z),(x,h,z),.014,'iron',n=4) for x in(-w/2,w/2) for z in(-d/2,d/2)]
    for i in range(n):
        y=.18+i*(h-.24)/(n-1); k.bbox(-w/2,w/2,y-.02,y,-d/2,d/2,'steel',b=0,skipb=False)
        if i==n-1 and fill=='bags': continue
        x=-w/2+.10
        while x<w/2-.08:
            if fill=='bags': 
                if r.random()<.78: bag(k,x,y,r.uniform(-.04,.10),r.uniform(-.2,.2),1.2)
                x+=.145
            elif fill=='jars': q=r.uniform(.035,.06); hh=r.uniform(.09,.2); m=len(k.P); k.lathe([(q,0),(q,hh*.8),(q*.7,hh*.9),(q*.75,hh),(.0001,hh)],0,0,('glassg','glassb','red')[r.integers(3)],n=8); k.move(m,(x,y,r.uniform(-.08,.10))); x+=q*2+.05
            else: q=r.uniform(.12,.22); m=len(k.P); boxc(k,q*1.8,q*1.2,.30); k.move(m,(x+q*.9,y,0)); x+=q*1.8+.05
    return [(-w/2-.02,w/2+.02,-d/2-.02,d/2+.02,h)]
def coldcase(k,w=1.5,h=1.95,d=.55): # glass cabinet full of bags, lit inside
    k.bbox(-w/2,w/2,0,.22,-d/2,d/2,'enam',b=.01); k.bbox(-w/2,w/2,h-.16,h,-d/2,d/2,'enam',b=.01,skipb=False); [k.bbox(a,b,.22,h-.16,-d/2,d/2,'enam',b=0) for a,b in((-w/2,-w/2+.04),(w/2-.04,w/2))]; k.add('glow',[(-w/2+.04,.22,-d/2+.04),(w/2-.04,.22,-d/2+.04),(w/2-.04,h-.16,-d/2+.04),(-w/2+.04,h-.16,-d/2+.04)],[[0,1,2,3]],col='#9ac0b0',glow=.5); r=np.random.default_rng(3)
    for i in range(4):
        y=.22+i*.385; k.bbox(-w/2+.04,w/2-.04,y-.012,y+.004,-d/2+.04,d/2-.04,'steel',b=0,skipb=False); [bag(k,x,y+.004,.02+r.uniform(-.03,.05),r.uniform(-.15,.15),1.35) for x in np.arange(-w/2+.14,w/2-.10,.165) if r.random()<.88]
    k.bbox(-.02,.02,.22,h-.16,d/2-.03,d/2,'steel',b=.005); k.light(0,h-.30,.05,GREEN,14,.10); k.light(0,1.0,d/2+.25,'#ff9a90',5,.25); return [(-w/2,w/2,-d/2,d/2,h)]
def workbench(k,w=2.0): 
    k.bbox(-w/2,w/2,.80,.87,-.34,.34,'woodl',b=.01,skipb=False); [k.bbox(x-.045,x+.045,0,.80,z-.045,z+.045,'woodl',b=.006) for x in(-w/2+.08,w/2-.08) for z in(-.26,.26)]; k.bbox(-w/2+.08,w/2-.08,.18,.22,-.28,.28,'woodl',b=0,skipb=False); k.bbox(w/2-.44,w/2-.24,.87,1.02,.10,.30,'iron',b=.012); k.bbox(w/2-.46,w/2-.22,.95,1.04,.30,.36,'iron',b=.008,skipb=False); k.bar((w/2-.34,.99,.36),(w/2-.34,.99,.50),.014,'steel',n=6); k.bar((w/2-.44,.99,.49),(w/2-.24,.99,.49),.008,'steel',n=5); [k.bbox(x,x+.20,.87,.90,-.10,-.06,'steel',b=0) for x in(-.7,-.35)]; return [(-w/2,w/2,-.34,.36,.9)]
def tools(k,w=1.5): # board with tools on a wall
    k.bbox(-w/2,w/2,0,.85,0,.02,'woodl',b=.004,skipb=False)
    for i,x in enumerate(np.linspace(-w/2+.14,w/2-.14,6)):
        if i%3==0: k.bbox(x-.012,x+.012,.18,.62,.02,.04,'woodl',b=.004,skipb=False); k.bbox(x-.06,x+.06,.60,.67,.02,.055,'iron',b=.006,skipb=False)
        elif i%3==1: k.add('steel',[(x-.05,.20,.03),(x+.05,.20,.03),(x+.02,.62,.03),(x-.02,.62,.03)],[[0,1,2,3]]); k.bbox(x-.03,x+.03,.62,.74,.02,.045,'wood',b=.006,skipb=False)
        else: k.tube([(x,.25,.03),(x,.60,.03),(x-.03,.66,.03),(x+.03,.66,.03)],.010,'steel',n=5)
    return []
# ---- staircase and hall
def pillar(k,h=6.6,r=.36): 
    k.bbox(-r*1.5,r*1.5,0,.30,-r*1.5,r*1.5,'stone',b=.03); k.lathe([(r*1.35,.30),(r*1.40,.38),(r*1.18,.46),(r*1.22,.52),(r,.60),(r*.94,h-1.0),(r*1.05,h-.92),(r*1.0,h-.84),(r*1.35,h-.42),(r*1.45,h-.36)],0,0,'stone',n=16,cap=False,crease=30.); k.bbox(-r*1.6,r*1.6,h-.36,h,-r*1.6,r*1.6,'stone',b=.03,skipb=False); return [(-r*1.45,r*1.45,-r*1.45,r*1.45,h)]
def baluster(k,x,y,z,h=.86,mat='iron'): k.lathe([(.012,y),(.012,y+h*.35),(.026,y+h*.42),(.026,y+h*.5),(.012,y+h*.58),(.012,y+h)],x,z,mat,n=5,cap=False)
def flight(k,x0,x1,z0,z1,y0,y1,n): # steps that rise from z0 to z1
    dz=(z1-z0)/n; dy=(y1-y0)/n; sg=1 if dz>0 else -1
    for i in range(n):
        a,b=z0+dz*i,z0+dz*(i+1); ya=y0+dy*i; yb=ya+dy; q0,q1=sorted((a-sg*.035,b)); k.bbox(x0,x1,yb-.045,yb,q0,q1,'stone',b=.010,skipb=False); f=[(x0,ya,a),(x1,ya,a),(x1,yb-.045,a),(x0,yb-.045,a)]; k.add('stone',f if sg<0 else f[::-1],[[0,1,2,3]] if sg<0 else [[3,2,1,0]] if False else [[0,1,2,3]])
        c0,c1=sorted((a,b)); 
        for x,s_ in((x0,-1),(x1,1)): V=[(x,max(0,ya-.9),c0),(x,max(0,ya-.9),c1),(x,yb,c1),(x,yb,c0)]; k.add('stone',V,[[0,1,2,3]] if s_<0 else [[3,2,1,0]])
def rail(k,P,mat='iron',h=.92,step=.24): # hand rail over the points, with balusters
    P=[np.array(p,float) for p in P]; k.tube([p+[0,h,0] for p in P],.030,'wood',n=8,bits=WET)
    for a,b in zip(P,P[1:]):
        L=math.hypot(b[0]-a[0],b[2]-a[2]); m=max(1,int(L/step)); [baluster(k,*(a+(b-a)*(i+.5)/m),h=h-.02,mat=mat) for i in range(m)]
    for p in(P[0],P[-1]): k.lathe([(.055,p[1]),(.045,p[1]+.1),(.05,p[1]+h),(.075,p[1]+h+.05),(.05,p[1]+h+.12),(.0001,p[1]+h+.15)],p[0],p[2],'wood',n=8)
def cage(k,w=1.7,d=1.7,h=6.4,front=1): # lift shaft of iron lattice; the cabin hangs inside
    for x in(-w/2,w/2):
        for z in(-d/2,d/2): k.bbox(x-.035,x+.035,0,h,z-.035,z+.035,'iron',b=.006)
    for y in(.08,1.05,2.25,3.35,4.5,h-.05): 
        for z in(-d/2,d/2): k.bbox(-w/2,w/2,y-.03,y+.03,z-.018,z+.018,'iron',b=0,skipb=False)
        for x in(-w/2,w/2): k.bbox(x-.018,x+.018,y-.03,y+.03,-d/2,d/2,'iron',b=0,skipb=False)
    for q,(ax,s_) in enumerate((('z',1),('z',-1),('x',1),('x',-1))):
        for i in range(1,8): 
            t=-w/2+w*i/8; p=(t,s_*d/2) if ax=='z' else (s_*w/2,t); k.bar((p[0],.08,p[1]),(p[0],3.35,p[1]),.009,'iron',n=4)
        for i in range(4): t=-w/2+w*(i+.5)/4; c=[(t+.10*cs(a),1.65+.10*sn(a)) for a in np.linspace(0,6.28,9)]; k.tube([(u,v,s_*d/2) if ax=='z' else (s_*w/2,v,u) for u,v in c],.008,'brass',n=4,caps=False)
    k.bbox(-w/2+.10,w/2-.10,.02,.10,-d/2+.10,d/2-.10,'wood',b=0); k.bbox(-w/2+.10,w/2-.10,2.30,2.42,-d/2+.10,d/2-.10,'woodd',b=.01,skipb=False); k.bbox(-w/2+.10,w/2-.10,.10,2.30,-d/2+.10,-d/2+.14,'woodv',b=0); [k.bbox(a,b,.10,2.30,-d/2+.10,d/2-.10,'woodv',b=0) for a,b in((-w/2+.10,-w/2+.14),(w/2-.14,w/2-.10))]; k.add('plain',[(-.42,.95,-d/2+.142),(.42,.95,-d/2+.142),(.42,2.0,-d/2+.142),(-.42,2.0,-d/2+.142)],[[0,1,2,3]],col='#181c20',bits=FLAT|WET); k.bar((0,2.42,0),(0,h,0),.014,'iron',n=5); return [(-w/2,w/2,-d/2,d/2,h)]
def gate(k,w=3.0,h=2.75,arch=.84,z=0.): # iron gate of two wings, closed: it is its own part of the game
    for sg in(-1,1):
        x0,x1=(0.02,w/2-.03); [k.bbox(sg*x-.022 if sg>0 else sg*x-.022,sg*x+.022,.04,h*.70,z-.022,z+.022,'iron',b=.004,skipb=False) for x in(x0+.02,x1)]; [k.bbox(min(sg*x0,sg*x1),max(sg*x0,sg*x1),y-.022,y+.022,z-.018,z+.018,'iron',b=0,skipb=False) for y in(.12,.95,h*.62)]
        for i in range(1,9): x=x0+(x1-x0)*i/9; t=h*.70+ (h*.22)*math.sqrt(max(0,1-(x/(w/2))**2)); k.bar((sg*x,.12,z),(sg*x,t,z),.011,'iron',n=5); k.lathe([(.022,t-.02),(.0001,t+.09)],sg*x,z,'brass',n=5,cap=False)
        k.tube([(sg*(.75+.17*cs(a)),.53+.17*sn(a),z) for a in np.linspace(0,6.28,13)],.010,'brass',n=4,caps=False)
    k.bbox(-.09,.09,.98,1.24,z-.035,z+.045,'iron',b=.012,skipb=False); k.bbox(-.018,.018,1.06,1.13,z+.045,z+.052,'dark',b=0); return []
def key(k,s=1.,mat='brass',flat=False): # flat: only the front, for the many keys on a wall
    if flat:
        a=np.linspace(0,2*math.pi,8)[:-1]; o=[(.0225*s*cs(q),.0225*s*sn(q),.0) for q in a]; i=[(.0135*s*cs(q),.0135*s*sn(q),.0) for q in a]; n=len(a); k.add(mat,o+i,[[q,(q+1)%n,n+(q+1)%n,n+q] for q in range(n)])
        w=.0050*s; V=[(-w,-.019*s,.0),(w,-.019*s,0),(w,-.085*s,0),(-w,-.085*s,0),(w,-.085*s,0),(.019*s,-.085*s,0),(.019*s,-.071*s,0),(w,-.071*s,0),(w,-.066*s,0),(.015*s,-.066*s,0),(.015*s,-.057*s,0),(w,-.057*s,0)]; k.add(mat,V,[[3,2,1,0],[4,5,6,7],[8,9,10,11]]); return []
    c=[(.018*s*cs(a),.018*s*sn(a),0) for a in np.linspace(0,2*math.pi,8)]; k.tube(c,.0045*s,mat,n=3,caps=False); k.bar((0,-.018*s,0),(0,-.085*s,0),.0045*s,mat,n=3); k.bbox(0,.018*s,-.085*s,-.070*s,-.003*s,.003*s,mat,b=0,skipb=False); k.bbox(0,.014*s,-.066*s,-.056*s,-.003*s,.003*s,mat,b=0,skipb=False); return []
def hangkeys(k,n=9,w=1.2,d=1.2,h=3.4,seed=1,lo=1.45):
    r=np.random.default_rng(seed)
    for i in range(n): x,z=r.uniform(-w/2,w/2),r.uniform(-d/2,d/2); y=r.uniform(lo,lo+.75); k.bar((x,y+.04,z),(x+r.uniform(-.02,.02),h,z),.0022,'plain',n=3,col='#6a5a44'); m=len(k.P); key(k,r.uniform(1.5,2.6)); k.spin(m,np.zeros(3),ry=r.uniform(0,3.1)); k.move(m,(x,y,z))
    return []
def keywall(k,w=2.2,h=2.2,seed=1): # wall of keys
    r=np.random.default_rng(seed); k.bbox(-w/2,w/2,0,h,0,.03,'woodd',b=.006,skipb=False)
    for j in range(int(h/.24)-1):
        y=h-.14-j*.24; k.bbox(-w/2+.05,w/2-.05,y-.012,y+.012,.03,.055,'wood',b=0,skipb=False)
        for x in np.arange(-w/2+.12,w/2-.08,.115):
            if r.random()<.80: m=len(k.P); key(k,r.uniform(1.1,1.7),'brass' if r.random()<.7 else 'steel',True); k.spin(m,np.zeros(3),rz=r.uniform(-.12,.12)); k.move(m,(x+r.uniform(-.01,.01),y-.035,.062))
    return []
def crank(k,s=1.): # iron wheel with a handle on a wall box
    k.bbox(-.22*s,.22*s,-.30*s,.30*s,0,.10*s,'iron',b=.015,skipb=False); k.tube([(.24*s*cs(a),.24*s*sn(a),.17*s) for a in np.linspace(0,6.28,17)],.018*s,'iron',n=6,caps=False); [k.bar((0,0,.17*s),(.24*s*cs(a),.24*s*sn(a),.17*s),.012*s,'iron',n=5) for a in(0,2.09,4.19)]; k.lathe([(.045*s,0),(.045*s,.09*s)],0,0,'brass',n=8); m=len(k.P)-1; k.P[m].update(V=np.array([(x,-z,y+.10*s) for x,y,z in k.P[m]['V']])); return []
def throne(k): # the Keeper's chair
    k.bbox(-.42,.42,.0,.44,-.36,.36,'woodv',b=.02); k.pillow(0,.47,.02,.74,.12,.66,'fab',e=.3,col='#4a1a1c'); k.bbox(-.44,.44,.44,1.95,-.42,-.30,'woodv',b=.02); k.add('btn',[(-.32,.56,-.295),(.32,.56,-.295),(.32,1.75,-.295),(-.32,1.75,-.295)],[[0,1,2,3]],col='#4a1a1c'); [k.bbox(x-.06,x+.06,.44,.72,-.30,.34,'woodv',b=.02) for x in(-.40,.40)]; k.add('woodv',[(-.44,1.95,-.31),(.44,1.95,-.31),(0,2.30,-.31),(-.44,1.95,-.41),(.44,1.95,-.41),(0,2.30,-.41)],[[0,1,2],[5,4,3],[1,4,5,2],[3,0,2,5]]); [k.lathe([(.05,1.95),(.03,2.02),(.055,2.10),(.0001,2.18)],x,-.36,'brass',n=8) for x in(-.42,.42)]; return [(-.46,.46,-.44,.38,1.9)]
def beam(k,L=8.,y=3.05,s=.22): k.bbox(-L/2,L/2,y,y+s,-s/2,s/2,'woodd',b=.012,skipb=False); return []
def cobweb(k,s=.7): pass

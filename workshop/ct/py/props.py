# the street things.  props.py [name...]
from propkit import *
def ring(n,r,y=0.,a0=0.): return [(r*math.sin(a0+2*PI*i/n),y,r*math.cos(a0+2*PI*i/n)) for i in range(n)]
@part()
def lamp(k):
    P=[(.20,0),(.20,.10),(.155,.15),(.165,.42),(.085,.56),(.10,.62),(.06,.70),(.06,1.15),(.085,1.19),(.053,1.26),(.048,3.05),(.07,3.10),(.042,3.16),(.036,5.25),(.07,5.30),(.036,5.40),(.0,5.70)]
    k.lathe(P if not k.far else [(.18,0),(.058,.72),(.042,5.65)],0,0,'irond',n=k.pick(7,3)); A=[(0,5.42,0),(0,5.88,.14),(0,6.22,.55),(0,6.33,1.05),(0,6.29,1.5),(0,6.19,1.7)]; k.tube(A if not k.far else [A[0],A[2],A[5]],k.pick(.030,.038),'irond',n=k.pick(5,3),caps=False)
    if not k.far:
        k.tube([(0,4.95,.02),(0,5.05,.42),(0,5.42,.72),(0,5.82,.74),(0,6.02,.52),(0,5.92,.32),(0,5.74,.36)],[.022,.022,.02,.018,.016,.014,.02],'irond',n=4,caps=False); k.ball((0,5.72,.37),.045,'irond',n=5); k.box(-.045,.045,1.55,1.95,.045,.075,'iron')
    L=[(.05,6.24),(.07,6.14),(.22,6.03),(.245,5.985),(.20,5.965)]; k.lathe(L if not k.far else [(.04,6.2),(.25,5.97)],0,1.7,'irond',n=k.pick(7,4))
    for p in k.P[-1:]: p['F']=[f[::-1] for f in p['F']]
    if not k.far:
        for i in range(6): a=2*PI*i/6; s,c=math.sin(a),math.cos(a); k.tube([(s*.195,5.97,1.7+c*.195),(s*.10,5.70,1.7+c*.10)],.012,'irond',n=3,caps=False)
        k.lathe([(0,5.60),(.03,5.65),(.115,5.69),(.10,5.715)],0,1.7,'irond',n=6)
@part()
def lampglass(k):
    if k.far: k.lathe([(.10,5.71),(.185,5.955)],0,1.7,'glowt',n=4); k.quad((-.08,5.71,1.62),(.08,5.71,1.62),(.08,5.71,1.78),(-.08,5.71,1.78),'glowt'); return
    k.lathe([(.0,5.695),(.095,5.71),(.185,5.955)],0,1.7,'glowt',n=7)
def slat(k,x0,x1,y,z,w,t,mat,a=0.): n=len(k.P); k.bbox(x0,x1,-t/2,t/2,-w/2,w/2,mat,.008,skipb=False); k.spin(n,np.zeros(3),rx=a); k.move(n,(0,y,z))
@part()
def bench(k):
    if k.far: k.cube(-.9,.9,.42,.47,-.26,.24,'wood',False); k.quad((-.9,.55,-.27),(.9,.55,-.27),(.9,.93,-.34),(-.9,.93,-.34),'wood',True); [k.cube(s*.75-.03,s*.75+.03,0,.42,-.24,.22,'irond') for s in(-1,1)]; return
    for i in range(4): slat(k,-.92,.92,.455,-.17+i*.125,.10,.034,'wood',.0)
    for i in range(3): slat(k,-.92,.92,.60+i*.135,-.285-i*.028,.105,.030,'wood',1.36)
    for s in(-.75,.75): k.tube([(s,0,.25),(s,.12,.22),(s,.28,.12),(s,.42,.20),(s,.43,-.22),(s,.70,-.31),(s,.96,-.37)],[.026,.022,.02,.024,.024,.022,.018],'irond',n=5); k.tube([(s,0,-.33),(s,.14,-.27),(s,.42,-.20)],.022,'irond',n=5); k.tube([(s,.42,.21),(s,.60,.27),(s,.66,.10),(s,.64,-.26)],.018,'irond',n=5)
@part(R=.9)
def dumpster(k):
    zf=lambda y:.40+(y-.18)*.15
    def body(x0,x1,y0,y1): k.add('tint',[(x0,y0,zf(y0)),(x1,y0,zf(y0)),(x1,y1,zf(y1)),(x0,y1,zf(y1)),(x0,y0,-zf(y0)),(x1,y0,-zf(y0)),(x1,y1,-zf(y1)),(x0,y1,-zf(y1))],[[0,1,2,3],[1,5,6,2],[5,4,7,6],[4,0,3,7],[4,5,1,0]])
    body(-1.,1.,.18,1.18)
    if k.far: k.cube(-1.05,1.05,1.18,1.30,-.60,.60,'irond'); return
    for x in(-.98,-.5,0,.5,.98): # ribs
        for s in(1,-1): k.add('tint',[(x-.035,.2,s*(zf(.2)-.01)),(x+.035,.2,s*(zf(.2)-.01)),(x+.035,1.16,s*(zf(1.16)-.01)),(x-.035,1.16,s*(zf(1.16)-.01)),(x-.025,.2,s*(zf(.2)+.045)),(x+.025,.2,s*(zf(.2)+.045)),(x+.025,1.16,s*(zf(1.16)+.045)),(x-.025,1.16,s*(zf(1.16)+.045))],[f if s>0 else f[::-1] for f in([4,5,6,7],[1,2,6,5],[0,4,7,3])])
    k.bbox(-1.04,1.04,1.14,1.22,-.60,.60,'tint',.012,False); [k.bbox(s*1.03-.05,s*1.03+.05,.62,.78,-.34,.34,'tint',.012,False) for s in(-1,1)]; n=len(k.P); k.bbox(-1.03,-.02,0,.045,0,1.22,'irond',.012,False); [k.bbox(-.90+i*.25,-.84+i*.25,.045,.065,.05,1.17,'irond',0) for i in range(4)]; k.spin(n,np.zeros(3),rx=-.045); k.move(n,(0,1.225,-.61)); n=len(k.P); k.bbox(.02,1.03,0,.045,0,1.22,'irond',.012,False); [k.bbox(.15+i*.25,.21+i*.25,.045,.065,.05,1.17,'irond',0) for i in range(4)]; k.spin(n,np.zeros(3),rx=-.30); k.move(n,(0,1.225,-.61))
    for x in(-.82,.82):
        for z in(-.34,.34): n=len(k.P); k.lathe([(0,-.035),(.09,-.035),(.09,.035),(0,.035)],0,0,'rubber',n=9); k.spin(n,np.zeros(3),rz=PI/2); k.move(n,(x,.09,z)); k.box(x-.05,x+.05,.12,.19,z-.04,z+.04,'irond')
    k.box(-.30,.30,.55,.95,zf(.75)-.02,zf(.75)+.012,'tint')
def sack(k,seed,h,r):
    n=k.pick(14,5); m=k.pick(7,4); rr=np.random.default_rng(seed); ph=rr.uniform(0,6,4); Pn=[(0,0),(.66,.0),(.90,.07),(1.0,.24),(.99,.44),(.84,.64),(.58,.80),(.30,.90),(.13,.95),(.10,.985)] if not k.far else [(.85,0),(1,.36),(.22,.93)]; V=[];F=[]
    for y,(q,yy) in enumerate(Pn):
        for i in range(n): a=2*PI*i/n; w=1+.10*math.sin(3*a+ph[0]+yy*4)+.05*math.sin(5*a+ph[1]-yy*7)+(.035*math.sin(8*a+ph[2])*yy if not k.far else 0); V.append((r*q*w*math.sin(a)*1.05,h*yy,r*q*w*math.cos(a)))
    m=len(Pn); F=[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(m-1) for i in range(n)]
    if not k.far:
        b=len(V); 
        for i in range(n): a=2*PI*i/n; q=.20 if i%2 else .30; V.append((r*q*math.sin(a),h*(1.13+.05*math.sin(i*2.1)),r*q*math.cos(a)))
        F+=[[(m-1)*n+i,(m-1)*n+(i+1)%n,b+(i+1)%n,b+i] for i in range(n)]+[[(m-1)*n+(i+1)%n,(m-1)*n+i,b+i,b+(i+1)%n] for i in range(n)]
    k.add('bag',V,F,smooth=True)
@part(crease=80)
def bag(k): sack(k,3,.50,.30)
@part(crease=80)
def bag2(k): sack(k,8,.42,.36)
@part(R=.6)
def barrel(k):
    if k.far: k.lathe([(.32,0),(.32,.95),(.27,.95),(.27,.5)],0,0,'tint',n=7); return
    n=len(k.P); k.lathe([(.315,0),(.33,.02),(.315,.04),(.315,.29),(.335,.31),(.315,.33),(.315,.61),(.335,.63),(.315,.65),(.315,.91),(.335,.93),(.325,.955),(.295,.95),(.290,.60),(.0,.60)],0,0,'tint',n=16); k.warp(n,lambda x,y,z:(x*(1-.10*math.exp(-((y-.47)/.14)**2)*(1 if z>.1 and x>0 else 0)),y,z*(1-.12*math.exp(-((y-.78)/.10)**2)*(1 if x<-.05 else 0))))
    for i in range(5): a=i*1.257+.3; s,c=math.sin(a),math.cos(a); n=len(k.P); k.box(-.035,.035,-.055,.055,0,.004,'glow',col='#ff6a1a'); k.spin(n,np.zeros(3),ry=a); k.move(n,(s*.318,.17+.03*(i%2),c*.318))
@part()
def coals(k):
    if k.far: k.quad((-.24,.80,.24),(.24,.80,.24),(.24,.80,-.24),(-.24,.80,-.24),'glowt'); return
    r=np.random.default_rng(2); k.lathe([(.29,.70),(.0,.72)],0,0,'glowt',n=9)
    for i in range(11): a=r.uniform(0,6.28); d=r.uniform(0,.20); n=len(k.P); rock(k,i,'glowt' if i%3 else 'char',8,.12,.09,.10); k.move(n,(math.sin(a)*d,.77+r.uniform(-.02,.07),math.cos(a)*d))
@part(ground=None)
def log(k): 
    if k.far: k.cube(-.7,.7,-.09,.09,-.10,.10,'char',False); return
    k.tube([(-.72,0,0),(-.3,.02,.02),(.25,-.01,-.02),(.70,.01,.01)],[.085,.11,.105,.08],'char',n=7); k.tube([(.1,.05,0),(.28,.22,.10)],[.045,.03],'char',n=5)
@part(ground=None)
def embers(k):
    r=np.random.default_rng(4)
    if k.far: k.lathe([(.75,.02),(0,.12)],0,0,'glowt',n=6); return
    k.lathe([(1.05,.012),(.6,.05),(0,.08)],0,0,'char',n=12)
    for i in range(16): a=r.uniform(0,6.28); d=r.uniform(.05,.75); n=len(k.P); rock(k,i+30,'glowt' if i%2 else 'char',7,.17,.10,.14); k.move(n,(math.sin(a)*d,.10,math.cos(a)*d))
@part(R=.8)
def barrier(k):
    P=[(0,.31),(.09,.31),(.34,.155),(.80,.105),(.86,.075)]; prof=P+[(y,-z) for y,z in P[::-1]]
    if k.far: k.sweep([(0,.31),(.34,.155),(.86,.08),(.86,-.08),(.34,-.155),(0,-.31)],-1.25,1.25,'conc'); return
    k.sweep(prof,-1.25,1.25,'conc'); [k.tube([(s*1.24,y,0),(s*1.32,y,.05),(s*1.33,y,-.05),(s*1.24,y,-.02)],.012,'iron',n=4,caps=False) for s in(-1,1) for y in(.25,.60)]; [k.quad((x-.13,.42,.149),(x+.13,.42,.149),(x+.07,.76,.112),(x-.19,.76,.112),'red' if i%2 else 'cream') for i,x in enumerate((-.9,-.54,-.18,.18,.54,.9))]; [k.quad((x+.13,.42,-.149),(x-.13,.42,-.149),(x-.19,.76,-.112),(x+.07,.76,-.112),'red' if i%2 else 'cream') for i,x in enumerate((-.9,-.54,-.18,.18,.54,.9))]; [k.box(x-.16,x+.16,-.01,.055,-.312,.312,'dark') for x in(-.62,.62)]
@part(ground=None,R=.5,ao=.6)
def chunk0(k): k.cube(-.5,.5,-.5,.5,-.5,.5,'stonep',False) if k.far else rock(k,11,'stonep',18,1.05,1.05,1.05,.45)
@part(ground=None,R=.5,ao=.6)
def chunk1(k): k.cube(-.45,.45,-.45,.45,-.45,.45,'conc',False) if k.far else rock(k,12,'conc',15,1.1,1.0,1.1,.30)
@part(ground=None,R=.4)
def chunk2(k):
    if k.far: k.cube(-.5,.5,-.4,.4,-.45,.45,'brick',False,col='#ffffff'); return
    r=np.random.default_rng(6)
    for i in range(9): n=len(k.P); w,h,d=.40,.24,.36; x,y,z=(i%3-1)*.36+r.uniform(-.05,.05),((i//3)-1)*.26,r.uniform(-.16,.16); k.bbox(-w/2,w/2,-h/2,h/2,-d,d,'brick',.02,False); k.spin(n,np.zeros(3),ry=r.uniform(-.25,.25),rz=r.uniform(-.12,.12)); k.move(n,(x,y,z))
@part(far=False)
def debris(k):
    r=np.random.default_rng(9)
    for i in range(34): a=r.uniform(0,6.28); d=(.25+1.15*r.random()); s=r.uniform(.035,.10); n=len(k.P); (rock(k,i,'conc' if i%3 else 'stonep',8,s*2,s*1.4,s*2,.2) if i%2 else k.cube(-s,s,-s*.4,s*.4,-s*.55,s*.55,'brick')); k.spin(n,np.zeros(3),ry=a*3,rx=r.uniform(-.4,.4)); k.move(n,(math.sin(a)*d,s*.4,math.cos(a)*d))
def fpost(k,x,h,mat='irond'):
    if k.far: k.cube(x-.045,x+.045,0,h+.1,-.045,.045,mat); return
    k.bbox(x-.05,x+.05,0,h,-.05,.05,mat,.01); k.bbox(x-.065,x+.065,h,h+.035,-.065,.065,mat,.01,False); k.ball((x,h+.09,0),.055,mat,n=8); k.bbox(x-.075,x+.075,0,.22,-.075,.075,mat,.015)
@part(mid=2.2)
def fence(k):
    fpost(k,0,2.1)
    if k.far: return
    for y in(.36,1.82): k.box(0,2.2,y,y+.045,-.014,.014,'irond')
    for i in range(1,14):
        x=i*2.2/14; tall=2.02 if i%2 else 1.92; k.tube([(x,.10,0),(x,tall,0)],.0115,'irond',n=4,caps=False); k.lathe([(.012,tall),(.030,tall+.035),(.0,tall+.17)],x,0,'irond',n=4)
        if i%2: k.lathe([(.013,1.08),(.026,1.11),(.013,1.14)],x,0,'irond',n=4)
@part()
def fenceend(k): fpost(k,0,2.1)
@part(mid=3.)
def mesh(k): k.tube([(0,0,0),(0,3.05,0)],.035,'steel',n=k.pick(8,3)); (None if k.far else (k.tube([(0,2.98,0),(3,2.98,0)],.022,'steel',n=6,caps=False),k.ball((0,3.06,0),.045,'steel',n=7)))
@part()
def meshend(k): k.tube([(0,0,0),(0,3.05,0)],.035,'steel',n=k.pick(8,3))
def slabstone(k,pts,z0,z1,mat='stat',inset=.05):
    k.prism(pts,z0,z1,mat,smooth=False)
@part()
def stoneA(k):
    a=lambda n:[(.36*math.cos(t),.62+.33*math.sin(t)) for t in np.linspace(0,PI,n)]; pts=[(-.36,0),(.36,0)]+a(k.pick(13,5))
    slabstone(k,pts,-.075,.075); 
    if k.far: return
    k.bbox(-.46,.46,0,.14,-.17,.17,'stat',.02); q=[(-.29,.22),(.29,.22)]+[(.29*math.cos(t),.62+.26*math.sin(t)) for t in np.linspace(0,PI,11)]; k.path([(0,.074),(0,.092),(.03,.092),(.03,.074)],q,'stat',closed=True); k.box(-.028,.028,.42,.80,.07,.096,'stat'); k.box(-.12,.12,.64,.695,.07,.096,'stat'); [k.box(-.20,.20-.06*(i%2),.36-i*.055,.375-i*.055,.07,.082,'char') for i in range(3)]
@part()
def stoneB(k):
    pts=[(-.34,0),(.34,0),(.34,.72),(.27,.78),(.23,.92),(.0,1.14),(-.23,.92),(-.27,.78),(-.34,.72)] if not k.far else [(-.34,0),(.34,0),(.34,.75),(0,1.14),(-.34,.75)]; slabstone(k,pts,-.08,.08)
    if k.far: return
    k.bbox(-.44,.44,0,.17,-.19,.19,'stat',.02); k.bbox(-.40,.40,.17,.25,-.15,.15,'stat',.02); k.lathe([(0,.075),(.10,.075),(.12,.10),(.09,.105),(0,.09)],0,0,'stat',n=12)
    p=k.P[-1]; V=p['V'].copy(); p['V']=np.c_[V[:,0],.84+V[:,2]*-1,V[:,1]]; k.box(-.21,.21,.32,.62,.07,.094,'stat'); [k.box(-.15,.15,.55-i*.06,.565-i*.06,.092,.10,'char') for i in range(4)]
@part()
def stoneC(k): # broken: the upper part lies in front
    pts=[(-.37,0),(.37,0),(.37,.55),(.18,.46),(.05,.58),(-.14,.50),(-.37,.68)] if not k.far else [(-.37,0),(.37,0),(.37,.55),(-.37,.66)]; slabstone(k,pts,-.075,.075); n=len(k.P); up=[(-.37,.68),(-.14,.50),(.05,.58),(.18,.46),(.37,.55),(.37,.80),(.20,.98),(-.20,.98),(-.37,.80)] if not k.far else [(-.37,.6),(.37,.5),(.37,.8),(-.37,.95)]; slabstone(k,up,-.075,.075); k.spin(n,np.array([0,.7,0]),rx=-1.42,ry=.35); k.move(n,(.05,-.60,.55))
    if not k.far: k.bbox(-.47,.47,0,.13,-.18,.18,'stat',.02)
def cross(k,w,h,t,arm,ay,mat='stat',b=.018): k.bbox(-w/2,w/2,0,h,-t/2,t/2,mat,b); k.bbox(-arm,arm,ay-w/2,ay+w/2,-t/2-.002,t/2+.002,mat,b,False)
@part()
def crossA(k):
    if k.far: k.cube(-.085,.085,.2,1.42,-.07,.07,'stat'); k.cube(-.38,.38,.93,1.09,-.07,.07,'stat',False); k.cube(-.28,.28,0,.28,-.24,.24,'stat'); return
    k.bbox(-.40,.40,0,.14,-.30,.30,'stat',.02); k.bbox(-.29,.29,.14,.28,-.21,.21,'stat',.02); n=len(k.P); cross(k,.17,1.18,.15,.39,.77); k.move(n,(0,.28,0)); [k.bbox(a,a+.05,.95,1.15,-.095,.095,'stat',.014,False) for a in(-.40,.35)]; k.bbox(-.105,.105,1.40,1.48,-.095,.095,'stat',.014,False); k.ball((0,1.05,.085),(.06,.06,.03),'stat',n=8)
@part()
def crossB(k):
    if k.far: k.cube(-.09,.09,.1,1.5,-.07,.07,'stat'); k.cube(-.36,.36,1.0,1.17,-.07,.07,'stat',False); k.cube(-.3,.3,0,.22,-.22,.22,'stat'); return
    k.add('stat',[(-.34,0,.26),(.34,0,.26),(.34,0,-.26),(-.34,0,-.26),(-.20,.30,.15),(.20,.30,.15),(.20,.30,-.15),(-.20,.30,-.15)],[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7]]); n=len(k.P); cross(k,.18,1.28,.14,.37,.80); k.move(n,(0,.28,0)); c=[(.245*math.cos(t),1.08+.245*math.sin(t)) for t in np.linspace(0,2*PI,17)[:-1]]; k.path([(-.035,-.05),(-.035,.05),(.035,.05),(.035,-.05)],c,'stat',closed=True); k.ball((0,1.08,.07),(.085,.085,.04),'stat',n=9); [k.box(-.035,.035,.45+i*.15,.53+i*.15,.06,.082,'stat') for i in range(3)]
@part()
def obelisk(k):
    f=lambda w0,w1,y0,y1:k.add('stat',[(-w0,y0,w0),(w0,y0,w0),(w0,y0,-w0),(-w0,y0,-w0),(-w1,y1,w1),(w1,y1,w1),(w1,y1,-w1),(-w1,y1,-w1)],[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7]])
    f(.21,.13,.62,2.05); f(.13,.0,2.05,2.30)
    if k.far: k.cube(-.42,.42,0,.6,-.42,.42,'stat'); return
    k.bbox(-.47,.47,0,.16,-.47,.47,'stat',.025); k.bbox(-.36,.36,.16,.50,-.36,.36,'stat',.02); k.bbox(-.41,.41,.50,.58,-.41,.41,'stat',.02,False); k.bbox(-.28,.28,.58,.64,-.28,.28,'stat',.02); [k.box(-.24,.24,.23,.44,.35,.372,'stat')]; [k.box(-.17,.17,.385-i*.05,.40-i*.05,.37,.378,'char') for i in range(3)]; k.lathe([(0,.0),(.09,.0),(.075,.02),(0,.02)],0,0,'gold',n=12); p=k.P[-1]; V=p['V'].copy(); p['V']=np.c_[V[:,0],1.05-V[:,2],V[:,1]+.175]
@part()
def urn(k):
    k.bbox(-.36,.36,0,.18,-.36,.36,'stat',.02); k.lathe([(.27,.18),(.27,.24),(.20,.30),(.185,1.10),(.24,1.16),(.25,1.22),(.0,1.22)] if not k.far else [(.24,.18),(.2,.3),(.19,1.1),(.25,1.2),(0,1.2)],0,0,'stat',n=k.pick(12,6)); k.lathe([(.12,1.22),(.05,1.27),(.06,1.31),(.17,1.42),(.20,1.55),(.165,1.66),(.10,1.70),(.13,1.74),(.12,1.77),(.04,1.83),(.05,1.87),(.0,1.92)] if not k.far else [(.1,1.22),(.19,1.5),(.1,1.72),(0,1.9)],0,0,'stat',n=k.pick(12,6))
    if not k.far: k.tube([(-.21,1.60,.02),(-.10,1.72,.12),(.08,1.70,.15),(.20,1.52,.10),(.21,1.25,.12),(.23,1.0,.10)],[.03,.045,.05,.055,.06,.02],'stat',n=6)
@part(R=.5)
def mound(k):
    n=k.pick(12,6); R=k.pick([(1.,0),(.86,.10),(.5,.17),(0,.19)],[(1.,0),(.6,.15),(0,.18)]); V=[];F=[]
    for q,y in R:
        for i in range(n): a=2*PI*i/n; sx=abs(math.sin(a))**.6*np.sign(math.sin(a)); sz=abs(math.cos(a))**.6*np.sign(math.cos(a)); V.append((.46*q*sx,y,.88*q*sz))
    F=[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(len(R)-1) for i in range(n)]; k.add('dirt',V,F,smooth=True)
    if not k.far: [(lambda q:(rock(k,i,'stonep',8,.14,.10,.12),k.move(q,(math.sin(i*2.4)*.44,.03,math.cos(i*2.4)*.86))))(len(k.P)) for i in range(9)]
@part(R=1.6)
def tomb(k):
    k.bbox(-1.95,1.95,0,.16,-2.15,2.45,'stonep',.03); k.bbox(-1.8,1.8,.16,.32,-2.05,2.3,'stonep',.03)
    x0,x1,z0,z1=-1.55,1.55,-1.9,1.75; D=.62; k.cube(x0,x1,.32,2.95,z0,z1-.5,'stonep'); [k.cube(a,b,.32,2.95,z1-.5,z1,'stonep') for a,b in((x0,-D),(D,x1))]; k.cube(-D,D,2.35,2.95,z1-.5,z1,'stonep',False); k.quad((-D,.32,z1-.45),(D,.32,z1-.45),(D,2.35,z1-.45),(-D,2.35,z1-.45),'dark')
    k.bbox(-1.80,1.80,2.95,3.22,-2.05,2.35,'stonep',.03,False); k.prism([(-1.78,3.22),(1.78,3.22),(0,3.98)],-2.0,2.3,'stonep'); 
    for s in(-1,1): k.lathe([(.22,.32),(.22,.42),(.165,.50),(.15,2.70),(.21,2.80),(.23,2.95)] if not k.far else [(.18,.32),(.16,2.95)],s*1.25,2.05,'stonep',n=k.pick(12,5))
    if k.far: return
    k.path([(0,2.30),(0,2.42),(.10,2.42),(.10,2.30)],[(-1.70,3.26),(1.70,3.26),(0,3.92)],'stonep',closed=True); k.lathe([(0,0),(.22,0),(.24,.03),(.18,.06),(0,.05)],0,0,'bronzed',n=14); p=k.P[-1]; V=p['V'].copy(); p['V']=np.c_[V[:,0],3.50-V[:,2],V[:,1]+2.30]
    for s,a in((-1,0.),(1,-.55)): # bronze doors, one ajar
        n=len(k.P); k.bbox(0,.60,0,2.0,-.03,.03,'bronzed',.01); [k.bbox(.07,.53,y,y+.52,.028,.05,'bronzed',.012,False) for y in(.12,.74,1.36)]; k.ball((.52,1.05,.07),.035,'brass',n=7)
        if s<0: k.spin(n,np.zeros(3),ry=a); k.move(n,(-D+.01,.33,z1-.30))
        else:
            for p in k.P[n:]: p['V']=p['V']*[-1,1,1]; p['F']=[f[::-1] for f in p['F']]
            k.spin(n,np.zeros(3),ry=-a); k.move(n,(D-.01,.33,z1-.30))
    k.box(-.80,-D,.32,2.50,z1-.02,z1+.07,'stonep'); k.box(D,.80,.32,2.50,z1-.02,z1+.07,'stonep'); k.bbox(-.92,.92,2.42,2.62,z1-.02,z1+.14,'stonep',.02,False)
    for s in(-1,1):
        for z in(-1.72,-.55,.62): k.bbox(s*1.55-.09,s*1.55+.09,.32,2.90,z-.16,z+.16,'stonep',.02)
    n=len(k.P); cross(k,.12,.85,.11,.27,.56,'stonep'); k.move(n,(0,3.94,2.05)); [k.bbox(s*1.25-.28,s*1.25+.28,2.92,2.98,1.77,2.33,'stonep',.015,False) for s in(-1,1)]
@part(R=1.4)
def fountain(k):
    n=k.pick(28,12); k.lathe([(4.05,0),(4.05,.10),(3.95,.16),(4.0,.46),(4.12,.52),(4.18,.60),(4.12,.67),(3.62,.67),(3.56,.60),(3.56,.30)] if not k.far else [(4.1,0),(4.15,.66),(3.6,.66),(3.56,.40)],0,0,'stonep',n=n); k.lathe([(3.60,.43),(.0,.43)],0,0,'water',n=k.pick(24,12))
    k.lathe([(.95,.30),(.95,.62),(.78,.70),(.42,.86),(.34,1.20),(.40,1.62),(.55,1.72),(1.40,1.98),(1.72,2.16),(1.74,2.24),(1.60,2.24),(1.30,2.10),(.0,2.06)] if not k.far else [(.95,.3),(.8,.7),(.36,1.0),(.45,1.7),(1.72,2.2),(1.5,2.2),(0,2.06)],0,0,'stonep',n=k.pick(20,8)); k.lathe([(1.45,2.15),(0,2.15)],0,0,'water',n=k.pick(16,8)); k.lathe([(.24,2.1),(.20,2.35),(.17,2.75),(.26,2.86),(.66,3.02),(.78,3.14),(.70,3.15),(.0,3.06)] if not k.far else [(.2,2.1),(.18,2.8),(.76,3.12),(0,3.08)],0,0,'stonep',n=k.pick(16,7)); k.lathe([(.12,3.06),(.10,3.2),(.17,3.32),(.13,3.46),(.05,3.56),(.0,3.70)] if not k.far else [(.12,3.06),(.15,3.35),(0,3.7)],0,0,'stonep',n=k.pick(12,5))
    if not k.far:
        for i in range(8): a=2*PI*i/8+.2; m=len(k.P); k.bbox(-.16,.16,0,.60,-.10,.10,'stonep',.03); k.spin(m,np.zeros(3),ry=a); k.move(m,(math.sin(a)*4.02,0,math.cos(a)*4.02))
        for i in range(4): a=2*PI*i/4+.4; s,c=math.sin(a),math.cos(a); k.ball((s*.44,1.36,c*.44),(.13,.16,.13),'stonep',n=9)
@part(R=.8)
def gaspost(k): k.lathe([(.26,0),(.26,.35),(.13,.40),(.12,4.75),(.22,4.85)] if not k.far else [(.18,0),(.13,4.85)],0,0,'white',n=k.pick(12,5)); (None if k.far else k.lathe([(.135,1.2),(.135,1.6)],0,0,'red',n=12))
@part(R=1.2,ground=None)
def gasroof(k):
    w,d=8.5,5.0
    if k.far: k.cube(-w,w,4.85,5.6,-d,d,'red',False); k.cube(-w-.03,w+.03,5.08,5.30,-d-.03,d+.03,'white',False); return
    k.bbox(-w,w,4.92,5.55,-d,d,'red',.06,False); k.bbox(-w-.05,w+.05,5.10,5.32,-d-.05,d+.05,'white',.02,False); k.bbox(-w-.08,w+.08,5.52,5.62,-d-.08,d+.08,'steel',.02,False); [k.box(x-.9,x+.9,4.86,4.93,z-.28,z+.28,'glow' if (i+j)%3 else 'steel',col='#ffe2b0' if (i+j)%3 else None) for i,x in enumerate((-6.4,-2.2,2.2,6.4)) for j,z in enumerate((-2.6,2.6))]; [k.box(x-.03,x+.03,4.89,4.93,-d+.2,d-.2,'steel') for x in(-4.3,0,4.3)]
@part(R=.7)
def pump(k):
    k.bbox(-.62,.62,-.02,.12,-.42,.42,'conc',.03)
    if k.far: k.cube(-.42,.42,.12,1.75,-.27,.27,'tint'); return
    k.bbox(-.40,.40,.12,1.62,-.25,.25,'tint',.05); k.bbox(-.44,.44,1.60,1.70,-.29,.29,'cream',.03,False); k.bbox(-.28,.28,1.70,2.02,-.10,.10,'cream',.05)
    for s in(1,-1): k.box(-.30,.30,1.12,1.50,s*.25-.012,s*.25+.012,'dark'); [k.box(-.24,.24,1.36-i*.12,1.44-i*.12,s*.262-.004,s*.262+.004,'cream') for i in range(2)]; k.box(-.30,.30,.25,.95,s*.25-.01,s*.25+.01,'cream')
    for s in(-1,1): k.bbox(s*.43-.05,s*.43+.05,.85,1.12,-.10,.10,'irond',.015,False); k.tube([(s*.45,1.0,.05),(s*.60,.62,.12),(s*.55,.28,.10),(s*.46,.45,.0),(s*.41,.55,-.05)],.022,'rubber',n=5)
def trail(k,a,b,r,mat,n): k.tube([a,b],r,mat,n=n,caps=False)
@part(R=1.,ground=None,ao=.4,mid=0.)
def wheel(k):
    Kn=20; wr=16.5; P=lambda t,r,z:(math.cos(t)*r,math.sin(t)*r,z)
    for s in(-1.3,1.3):
        for i in range(Kn):
            a,b=2*PI*i/Kn,2*PI*(i+1)/Kn; m=(a+b)/2; trail(k,P(a,wr,s),P(b,wr,s),.12,'steel',k.pick(6,3)); 
            if not k.far: trail(k,P(a,wr-1.5,s),P(b,wr-1.5,s),.08,'steel',5); trail(k,P(a,wr-1.5,s),P(m,wr*.988,s),.045,'steel',4); trail(k,P(m,wr*.988,s),P(b,wr-1.5,s),.045,'steel',4)
            if i%2==0: trail(k,(0,0,s),P(a,wr,s),.07,'steel',k.pick(5,3))
    for i in range(Kn):
        a=2*PI*i/Kn; trail(k,P(a,wr,-1.3),P(a,wr,1.3),.07,'steel',k.pick(5,3))
        if not k.far: trail(k,P(a,wr-1.5,-1.3),P(a+PI/Kn*2,wr-1.5,1.3),.04,'steel',4)
    n=len(k.P); k.lathe([(.0,-1.75),(.55,-1.75),(.95,-1.55),(.95,-1.15),(.45,-1.0),(.45,1.0),(.95,1.15),(.95,1.55),(.55,1.75),(0,1.75)] if not k.far else [(0,-1.7),(.9,-1.6),(.9,1.6),(0,1.7)],0,0,'red',n=k.pick(16,7)); k.spin(n,np.zeros(3),rx=PI/2)
    if not k.far:
        for s in(-1.45,1.45):
            for i in range(0,Kn): a=2*PI*(i+.5)/Kn; k.ball(P(a,wr*.988,s),.11,'cream',n=5)
@part(R=1.5)
def wheelfoot(k):
    for s in(-1.,1.):
        for q in(-9,9): trail(k,(q,0,s*2.9),(0,19,s*1.75),.30,'iron',k.pick(8,4)); k.bbox(q-.9,q+.9,0,.45,s*2.9-.7,s*2.9+.7,'conc',.05)
        if not k.far: [trail(k,(-9*(1-t),19*t,s*(2.9-1.15*t)),(9*(1-u),19*u,s*(2.9-1.15*u)),.10,'iron',5) for t,u in((.25,.25),(.5,.5),(.72,.72),(.02,.25),(.25,.02),(.25,.5),(.5,.25))]
@part(ground=None,R=.9)
def gondola(k):
    n=k.pick(12,6); k.lathe([(0,-.68),(.72,-.68),(.95,-.52),(1.0,.0),(1.02,.10),(.95,.12),(.90,.0),(.86,-.45),(0,-.5)] if not k.far else [(0,-.65),(.9,-.6),(1.,.1),(.9,.1),(0,-.5)],0,0,'tint',n=n); k.lathe([(1.12,1.62),(.98,1.80),(.45,2.02),(.10,2.10),(0,2.12)] if not k.far else [(1.1,1.65),(0,2.1)],0,0,'tint',n=n); k.lathe([(1.10,1.62),(.0,1.66)],0,0,'dark',n=n); p=k.P[-1]; p['F']=[f[::-1] for f in p['F']]
    for i in range(k.pick(6,3)): a=2*PI*i/k.pick(6,3); s,c=math.sin(a)*.95,math.cos(a)*.95; trail(k,(s,.1,c),(s,1.68,c),.035,'cream',k.pick(5,3))
    if not k.far:
        k.lathe([(1.13,1.52),(1.15,1.62)],0,0,'cream',n=12); k.lathe([(1.04,-.08),(1.06,-.02),(1.04,.04)],0,0,'cream',n=12); trail(k,(0,2.1,0),(0,2.6,0),.06,'steel',6); k.lathe([(.86,-.22),(.52,-.20),(.52,-.5)],0,0,'red',n=12)
@part(ground=None)
def bulb(k): k.ball((0,0,0),.22,'glowt',n=k.pick(9,4))
@part(R=1.3)
def tent(k):
    n=k.pick(24,12); r0,r1=3.4,4.1; P=lambda i,r,y:(math.sin(2*PI*i/n)*r,y,math.cos(2*PI*i/n)*r); mt=lambda i:'canvast' if (i//(n//12))%2 else 'canvas'
    for i in range(n):
        if i not in((0,n-1) if not k.far else (0,)): k.quad(P(i,r0,0),P(i+1,r0,0),P(i+1,r0-.06,2.9),P(i,r0-.06,2.9),mt(i))
        k.quad(P(i,r1,2.72),P(i+1,r1,2.72),P(i+1,r1*.52,4.05 if not k.far else 4.2),P(i,r1*.52,4.05 if not k.far else 4.2),mt(i)); k.add(mt(i),[P(i,r1*.52,4.05 if not k.far else 4.2),P(i+1,r1*.52,4.05 if not k.far else 4.2),(0,5.9,0)],[[0,1,2]])
        if not k.far: a,b=P(i,r1,2.74),P(i+1,r1,2.74); m=P(i+.5,r1*1.004,2.40); k.add(mt(i),[a,b,(b[0]*1.004,2.52,b[2]*1.004),m,(a[0]*1.004,2.52,a[2]*1.004)],[[4,3,2,1,0],[0,1,2,3,4]])
    k.quad(P(-1.3,r0-.4,0),P(1.3,r0-.4,0),P(1.3,r0-.4,2.9),P(-1.3,r0-.4,2.9),'dark')
    if not k.far:
        trail(k,(0,5.8,0),(0,7.1,0),.04,'wood',6); k.ball((0,7.12,0),.08,'gold',n=7); k.quad((0,6.65,0),(.85,6.78,.12),(.80,7.0,.12),(0,7.05,0),'canvast',True); [k.tube([P(i,r1-.02,2.74),P(i,r1+1.3,.02)],.012,'cream',n=3,caps=False) for i in range(0,n,4)]
        for s in(-1,1): q=len(k.P); k.tube([P(s*1.02,r0+.02,2.85),P(s*1.3,r0+.10,1.5),P(s*1.75,r0+.05,1.1),P(s*1.5,r0+.12,.05)],[.10,.18,.09,.16],'canvas',n=7)
@part(R=.9)
def tank(k):
    for x in(-.85,.85):
        for z in(-.85,.85): k.box(x-.06,x+.06,0,1.75,z-.06,z+.06,'woodvd') if not k.far else trail(k,(x,0,z),(x,1.75,z),.085,'woodvd',3)
    n=k.pick(16,7); k.lathe([(1.28,1.72),(1.24,3.75)],0,0,'woodv',n=n); k.lathe([(1.42,3.70),(.0,4.70)],0,0,'slate',n=n)
    if k.far: return
    k.box(-1.15,1.15,1.62,1.74,-1.15,1.15,'woodd'); [k.lathe([(1.30,y),(1.315,y+.03),(1.30,y+.06)],0,0,'irond',n=18) for y in(1.85,2.2,2.6,3.0,3.45)]; k.lathe([(1.42,3.70),(1.20,3.72)],0,0,'woodd',n=18); k.ball((0,4.72,0),.09,'irond',n=7)
    for s in(-.85,.85): trail(k,(-.85,.15,s),(.85,1.5,s),.03,'irond',4); trail(k,(.85,.15,s),(-.85,1.5,s),.03,'irond',4); trail(k,(s,.15,-.85),(s,1.5,.85),.03,'irond',4); trail(k,(s,.15,.85),(s,1.5,-.85),.03,'irond',4)
    trail(k,(0,0,1.0),(0,1.75,1.0),.05,'iron',6); [k.box(-.17,.17,.3+i*.28,.325+i*.28,1.30,1.325,'iron') for i in range(13)]; [trail(k,(s*.18,.1,1.31),(s*.18,4.0,1.31),.018,'iron',4) for s in(-1,1)]
@part(R=.9)
def stairbox(k):
    k.add('brick',[(-.75,0,.65),(.75,0,.65),(.75,2.15,.65),(-.75,2.15,.65),(-.75,0,-.65),(.75,0,-.65),(.75,1.75,-.65),(-.75,1.75,-.65)],[[0,1,2,3],[1,5,6,2],[5,4,7,6],[4,0,3,7]]); k.add('roofg',[(-.9,2.2,.85),(.9,2.2,.85),(.9,1.74,-.8),(-.9,1.74,-.8),(-.9,2.30,.85),(.9,2.30,.85),(.9,1.84,-.8),(-.9,1.84,-.8)],[[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[3,2,1,0]]); k.box(-.42,.42,.05,1.95,.64,.68,'steel') if not k.far else k.quad((-.42,.05,.66),(.42,.05,.66),(.42,1.95,.66),(-.42,1.95,.66),'steel')
    if not k.far: [k.box(a,b,0,2.03,.64,.71,'stone') for a,b in((-.52,-.42),(.42,.52))]; k.box(-.52,.52,1.95,2.05,.64,.71,'stone'); k.ball((.33,1.0,.71),.03,'brass',n=6); k.box(-.30,.30,1.35,1.75,.675,.69,'glassd'); k.tube([(.60,2.2,-.3),(.60,2.75,-.3),(.75,2.85,-.3)],.05,'iron',n=7)
@part(R=.8)
def cooler(k):
    if k.far: k.cube(-.85,.85,.12,1.2,-.7,.7,'steel'); trail(k,(1.2,0,0),(1.2,4.4,0),.03,'irond',3); return
    [k.box(x-.05,x+.05,0,.14,-.6,.6,'irond') for x in(-.65,.65)]; k.bbox(-.85,.85,.14,1.12,-.70,.70,'steel',.02); k.bbox(-.88,.88,1.10,1.17,-.73,.73,'steel',.015,False)
    for x in(-.42,.42): k.lathe([(.36,1.17),(.36,1.25),(.33,1.25),(.33,1.18)],x,0,'iron',n=14); k.lathe([(.33,1.19),(0,1.19)],x,0,'dark',n=14); [(lambda n,a:(k.quad((-.06,1.215,.05),(.06,1.205,.05),(.075,1.205,.32),(-.05,1.215,.32),'iron'),k.spin(n,np.zeros(3),ry=a),k.move(n,(x,0,0))))(len(k.P),2*PI*i/5) for i in range(5)]; k.lathe([(.07,1.19),(.07,1.25),(0,1.26)],x,0,'iron',n=8)
    [k.quad((-.78,.24+i*.09,.71),(.78,.24+i*.09,.71),(.78,.30+i*.09,.735),(-.78,.30+i*.09,.735),'iron') for i in range(9)]; k.tube([(-.85,.4,.2),(-1.1,.4,.2),(-1.15,.1,.2),(-1.15,.02,.9)],.05,'iron',n=6); trail(k,(1.2,0,0),(1.2,4.5,0),.028,'irond',6); [trail(k,(1.2-w,y,0),(1.2+w,y,0),.012,'irond',4) for y,w in((4.3,.35),(3.95,.5),(3.6,.65))]; k.bbox(1.08,1.32,0,.08,-.12,.12,'irond',.01)
@part(R=.8)
def chimney(k):
    if k.far: k.cube(-.5,.5,0,1.75,-.32,.32,'brick'); return
    k.bbox(-.48,.48,0,1.50,-.30,.30,'brick',.0); k.bbox(-.56,.56,1.50,1.62,-.38,.38,'stone',.02,False); k.bbox(-.50,.50,1.62,1.72,-.32,.32,'brick',.01,False)
    for x,h in((-.27,.55),(.05,.42),(.32,.60)): k.lathe([(.12,1.70),(.095,1.78),(.09,1.72+h),(.12,1.74+h),(.12,1.80+h),(.08,1.80+h),(.075,1.6)],x,0,'red',n=9,col='#b0644a')
@part(R=.7)
def skylight(k):
    pr=[(-.8,0),(.8,0),(.8,.35),(0,.85),(-.8,.35)]; k.prism(pr,-1.0,1.0,'white' if False else 'iron'); [k.add('glasst',[(s*.74,.40,-.92),(s*.74,.40,.92),(s*.04,.84,.92),(s*.04,.84,-.92)],[[3,2,1,0] if s>0 else [0,1,2,3]]) for s in(-1,1)]
    for p in k.P[1:]: p['V']=p['V']+[0,.012,0]
    if not k.far: [trail(k,(s*.8,.375,z),(0,.875,z),.018,'iron',4) for s in(-1,1) for z in(-.95,-.48,0,.48,.95)]
STR=[(.34,3.42),(.80,3.22),(1.36,2.86)]
@part(ground=None,R=.8,mid=3.)
def awning(k):
    P=[(z,y) for z,y in STR]; N=10; mt=lambda i:'canvast' if i%2==0 else 'canvas'
    if k.far: # with the same stripes, so that nothing changes when somebody comes closer
        a,b=P[0],P[2]; k.quad((3,b[1],b[0]),(0,b[1],b[0]),(0,a[1],a[0]),(3,a[1],a[0]),'canvast')
        for i in range(N): x0,x1=i*3/N,(i+1)*3/N; k.quad((x0,b[1],b[0]),(x1,b[1],b[0]),(x1,a[1],a[0]),(x0,a[1],a[0]),mt(i)); k.quad((x0,b[1]-.25,b[0]+.005),(x1,b[1]-.25,b[0]+.005),(x1,b[1],b[0]+.005),(x0,b[1],b[0]+.005),mt(i))
        return
    for i in range(N):
        x0,x1=i*3/N,(i+1)*3/N; sag=.0
        for a,b in zip(P,P[1:]): k.quad((x0,b[1],b[0]),(x1,b[1],b[0]),(x1,a[1],a[0]),(x0,a[1],a[0]),mt(i),True)
        z,y=P[-1]; k.add(mt(i),[(x0,y,z+.004),(x1,y,z+.004),(x1,y-.20,z+.02),((x0+x1)/2,y-.30,z+.026),(x0,y-.20,z+.02)],[[4,3,2,1,0],[0,1,2,3,4]])
    trail(k,(0,P[-1][1],P[-1][0]),(3,P[-1][1],P[-1][0]),.02,'iron',5); [trail(k,(x,2.55,.30),(x,P[-1][1]-.01,P[-1][0]-.02),.018,'iron',5) for x in(.06,2.94)]; k.box(0,3,3.36,3.50,.24,.40,'iron')
@part(ground=None,R=.5)
def signbox(k):
    k.bbox(-.115,.115,-.04,1.94,.18,1.92,'irond',.025,False)
    if k.far: trail(k,(0,1.2,0),(0,1.2,.2),.05,'irond',3); return
    for y in(.35,1.55): k.box(-.035,.035,y-.035,y+.035,-.02,.20,'iron'); k.box(-.12,.12,y-.10,y+.10,.0,.03,'iron')
    trail(k,(0,2.75,.03),(0,1.95,1.5),.012,'iron',4); [k.path([(0,0),(0,0)],[(0,0),(1,0)],'iron') for _ in range(0)]
def rail_(k,x0,x1,z,y0,h,n):
    for y in(h,.12): k.box(x0,x1,y0+y-.018,y0+y+.018,z-.016,z+.016,'irond')
    for i in range(n+1): x=x0+(x1-x0)*i/n; trail(k,(x,y0+.1,z),(x,y0+h,z),.014,'irond',3)
def esc(k,top):
    d=1.10
    if k.far:
        k.cube(.12,2.88,-.05,.03,.05,d,'irond',False); [k.quad((.12,y,d),(2.88,y,d),(2.88,y+.06,d),(.12,y+.06,d),'irond') for y in(.45,.92)]; [k.quad((x,0,d),(x+.06,0,d),(x+.06,.98,d),(x,.98,d),'irond') for x in(.12,1.47,2.82)]
        if not top: k.add('irond',[(.45,.0,.55),(.65,.0,.55),(2.75,3.2,.55),(2.55,3.2,.55),(.45,.0,.85),(.65,.0,.85),(2.75,3.2,.85),(2.55,3.2,.85)],[[4,5,6,7],[1,0,3,2],[0,4,7,3],[5,1,2,6]])
        return
    for z in(.06,d-.06): k.box(.12,2.88,-.07,.0,z-.025,z+.025,'irond')
    for x in(.14,2.86): k.box(x-.025,x+.025,-.07,0,.05,d,'irond')
    [k.quad((.14,.012,z+.036),(2.86,.012,z+.036),(2.86,.012,z),(.14,.012,z),'irond',True) for z in np.arange(11)*.093+.10]; rail_(k,.12,2.88,d-.02,0,.98,13)
    for x in(.14,2.86):
        for y in(.98,.12): k.box(x-.016,x+.016,y-.018,y+.018,.0,d,'irond')
        [trail(k,(x,.1,z),(x,.98,z),.014,'irond',3) for z in np.linspace(.18,d-.2,4)]
    [trail(k,(x,-.05,d-.08),(x,-.75,.02),.022,'irond',4) for x in(.35,2.65)]
    if top: [k.box(x-.02,x+.02,0,3.4,.10,.14,'irond') for x in(1.3,1.7)]; [trail(k,(1.3,.315+i*.3,.12),(1.7,.315+i*.3,.12),.018,'irond',3) for i in range(10)]; return
    for z in(.50,.92): k.add('irond',[(.40,.02,z-.012),(.62,.02,z-.012),(2.72,3.2,z-.012),(2.50,3.2,z-.012),(.40,.02,z+.012),(.62,.02,z+.012),(2.72,3.2,z+.012),(2.50,3.2,z+.012)],[[4,5,6,7],[1,0,3,2],[0,4,7,3],[5,1,2,6]])
    [(k.quad((.42+i*.191,.285+i*.265,.92),(.66+i*.191,.285+i*.265,.92),(.66+i*.191,.285+i*.265,.50),(.42+i*.191,.285+i*.265,.50),'irond',True),k.quad((.42+i*.191,.26+i*.265,.921),(.66+i*.191,.26+i*.265,.921),(.66+i*.191,.285+i*.265,.921),(.42+i*.191,.285+i*.265,.921),'irond')) for i in range(11)]; trail(k,(.5,.95,.92),(2.6,4.12,.92),.016,'irond',4); [trail(k,(.6+i*.42,.25+i*.64,.92),(.6+i*.42,1.10+i*.64,.92),.014,'irond',3) for i in range(5)]
@part(ground=None,R=.6,mid=3.)
def escape(k): esc(k,False)
@part(ground=None,R=.6,mid=3.)
def escapeTop(k): esc(k,True)
@part(ground=None,R=.5)
def pipe(k): # a rain pipe, one floor high
    if k.far: k.add('tint',[(-.055,0,.05),(0,0,.17),(.055,0,.05),(-.055,3.2,.05),(0,3.2,.17),(.055,3.2,.05)],[[0,1,4,3],[1,2,5,4]]); return
    n=len(k.P); k.lathe([(.050,0),(.050,3.2)],0,0,'tint',n=7); k.lathe([(.066,2.62),(.066,2.76),(.050,2.77)],0,0,'tint',n=7); k.lathe([(.060,.92),(.060,.98)],0,0,'irond',n=7); k.move(n,(0,0,.11)); k.box(-.075,.075,.92,.98,0,.05,'irond')
def boards(k,seed):
    r=np.random.default_rng(seed); n=5
    for i in range(n):
        y=.12+i*.31+r.uniform(-.04,.04); a=r.uniform(-.10,.10); w=.19+r.uniform(-.02,.03); L=.72+r.uniform(-.05,.10); m=len(k.P)
        if i==seed%5: a*=3.2
        (k.quad((-L,-w/2,0),(L,-w/2,0),(L,w/2,0),(-L,w/2,0),'wood') if k.far else (k.box(-L,L,-w/2,w/2,-.016,.016,'wood'),[k.quad((s*(L-.07)-.012,q-.012,.018),(s*(L-.07)+.012,q-.012,.018),(s*(L-.07)+.012,q+.012,.018),(s*(L-.07)-.012,q+.012,.018),'irond') for s in(-1,1) for q in(-.045,.045)])); k.spin(m,np.zeros(3),rz=a); k.move(m,(1.5,y,.105+(i%2)*.030))
for i_ in range(3): exec(f"@part(ground=None,R=.3,ao=.7,mid=3.)\ndef boards{i_}(k): boards(k,{i_}+4)")
def crumble(k,seed):
    r=np.random.default_rng(seed); 
    if k.far: h=r.uniform(.25,1.2,4); pts=[(0,0),(3,0),(3,h[0]),(2.,h[1]),(1.,h[2]),(0,h[3])]; k.prism(pts,-.34,.0,'brick',skip=(0,)); return
    pts=[(0,0),(3,0)]; x=3.; hh=np.random.default_rng(seed).uniform(.25,1.2,4)
    while x>0.02:
        t=(3-x); h=np.interp(t,[0,1,2,3],hh)+r.uniform(-.16,.16); h=max(.09,round(h/.082)*.082); w=min(x,r.choice([.24,.24,.36,.12])); pts+=[(x,h),(x-w,h)]; x-=w
    pts=[p for i,p in enumerate(pts) if i<2 or p!=pts[i-1]]; k.prism(pts,-.34,.0,'brick',skip=(0,))
    for i in range(5): m=len(k.P); k.cube(-.12,.12,-.035,.035,-.055,.055,'brick',False); k.spin(m,np.zeros(3),ry=r.uniform(0,6),rx=r.uniform(-.5,.5)); k.move(m,(r.uniform(.2,2.8),.05,-.34-r.uniform(.1,.7)))
for i_ in range(4): exec(f"@part(ground=None,R=.6,mid=3.)\ndef crumble{i_}(k): crumble(k,{i_}+2)")
@part(R=.5)
def crate(k):
    if k.far: k.cube(-.33,.33,0,.6,-.3,.3,'wood'); return
    k.cube(-.31,.31,.02,.58,-.28,.28,'woodd'); 
    for z,s in((.29,1),(-.29,-1)): [k.bbox(-.33,.33,y,y+.10,z-.012,z+.012,'wood',.005,False) for y in(.02,.15,.28,.41,.50)]; [k.bbox(x-.035,x+.035,.0,.61,z+s*.012-.012,z+s*.012+.012,'woodv',.005,False) for x in(-.29,.29)]
    for x in(-.32,.32): [k.bbox(x-.012,x+.012,y,y+.10,-.28,.28,'wood',.005,False) for y in(.02,.15,.28,.41,.50)]
    [k.bbox(-.33+i*.135,-.21+i*.135,.58,.605,-.30,.30,'woodv',.005,False) for i in range(5) if i!=3]
@part(R=.5)
def boxes(k):
    for x,y,z,w,h,d,a in((0,0,0,.55,.40,.42,.2),(-.42,0,.32,.38,.30,.34,-.5),(.05,.40,-.02,.40,.30,.34,.55)):
        n=len(k.P); (k.cube if k.far else k.bbox)(-w/2,w/2,0,h,-d/2,d/2,'card')
        if not k.far: k.box(-.03,.03,h-.002,h+.004,-d/2,d/2,'cream',col='#c8b48a'); q=len(k.P); k.quad((-w/2,0,0),(-w/2,0,-d*.0+d),(-w/2-.001,.0,d),(-w/2-.001,0,0),'card') if False else None
        if not k.far and y: k.quad((-w/2,h,d/2),(-w/2-.14,h+.12,d/2),(-w/2-.14,h+.12,-d/2),(-w/2,h,-d/2),'card',True); k.quad((w/2,h,-d/2),(w/2+.16,h+.06,-d/2),(w/2+.16,h+.06,d/2),(w/2,h,d/2),'card',True)
        k.spin(n,np.zeros(3),ry=a); k.move(n,(x,y,z))
@part(R=.5)
def bin(k):
    if k.far: k.lathe([(.27,0),(.30,.85),(.20,.98),(0,1.0)],0,0,'bronzed',n=7); return
    k.lathe([(.24,0),(.24,.06),(.225,.10),(.25,.72)],0,0,'dark',n=12); k.lathe([(.27,0),(.28,.05),(.26,.09)],0,0,'irond',n=14); k.lathe([(.295,.70),(.315,.74),(.30,.79),(.23,.80),(.22,.74)],0,0,'bronzed',n=14); k.lathe([(.315,.96),(.30,1.0),(.17,1.08),(.05,1.11),(0,1.12)],0,0,'bronzed',n=14); [(trail(k,(math.sin(a)*.27,.06,math.cos(a)*.27),(math.sin(a)*.295,.73,math.cos(a)*.295),.017,'bronzed',4)) for a in np.linspace(0,2*PI,19)[:-1]]; [trail(k,(math.sin(a)*.28,.76,math.cos(a)*.28),(math.sin(a)*.28,.98,math.cos(a)*.28),.018,'bronzed',4) for a in np.linspace(0,2*PI,5)[:-1]]
@part(R=.5)
def hydrant(k):
    if k.far: k.lathe([(.17,0),(.13,.1),(.13,.62),(.08,.80),(0,.84)],0,0,'red',n=7); k.cube(-.22,.22,.42,.54,-.05,.05,'red',False); return
    k.lathe([(.19,0),(.19,.05),(.14,.07),(.125,.12),(.12,.50),(.155,.53),(.155,.58),(.125,.61),(.115,.68),(.075,.76),(.05,.78),(.05,.83),(0,.85)],0,0,'red',n=14)
    for s,ax in((-1,0),(1,0),(1,1)): n=len(k.P); k.lathe([(.055,.10),(.06,.17),(.075,.18),(.075,.22),(.03,.23),(.03,.26),(0,.265)],0,0,'red',n=9); k.spin(n,np.zeros(3),**({'rz':-s*PI/2} if not ax else {'rx':PI/2})); k.move(n,(0,.42,0))
    k.tube([(.22,.44,0),(.27,.30,.05),(.18,.22,.12),(.13,.30,.05)],.008,'iron',n=4)
@part(R=.5)
def letterbox(k):
    if k.far: k.lathe([(.26,0),(.24,.1),(.24,1.05),(.28,1.1),(.1,1.25),(0,1.25)],0,0,'tint',n=8,col='#2f5f58'); return
    c='#2f5f58'; k.lathe([(.28,0),(.28,.08),(.245,.11),(.24,1.02),(.27,1.05),(.285,1.10),(.25,1.17),(.12,1.24),(0,1.26)],0,0,'copper',n=18,col=c); k.box(-.13,.13,.86,.90,.205,.246,'dark'); k.box(-.16,.16,.90,.94,.18,.275,'copper',col=c); k.box(-.14,.14,.30,.74,.18,.248,'copper',col=c); k.box(-.07,.07,.60,.69,.24,.254,'cream'); k.ball((.10,.48,.25),.014,'brass',n=5)
@part(far=False,R=.25,mid=3.)
def kerb(k):
    r=np.random.default_rng(3); x=0.
    for w in(.98,1.06,.96):
        d=r.uniform(-.006,.006); a,b=x+.006,x+w-.006; y=.146+d; k.add('stonep',[(a,-.02,.016+d),(b,-.02,.016+d),(b,y-.03,.012+d),(a,y-.03,.012+d),(a,y,-.018),(b,y,-.018),(b,y,-.17),(a,y,-.17)],[[0,1,2,3],[3,2,5,4],[4,5,6,7]]); x+=w
@part(R=.6)
def pew(k):
    if k.far: k.cube(-1.3,1.3,.42,.50,-.24,.24,'woodd',False); k.cube(-1.3,1.3,.45,1.15,-.30,-.24,'woodd',False); [k.cube(s*1.26-.04,s*1.26+.04,0,.7,-.28,.26,'woodd') for s in(-1,1)]; return
    k.bbox(-1.28,1.28,.43,.475,-.24,.24,'woodd',.01,False); n=len(k.P); k.bbox(-1.28,1.28,0,.62,-.02,.02,'woodd',.01,False); k.spin(n,np.zeros(3),rx=-.10); k.move(n,(0,.50,-.27)); k.bbox(-1.32,1.32,1.09,1.15,-.38,-.27,'woodd',.015,False); k.bbox(-1.25,1.25,.70,.74,-.52,-.32,'woodd',.01,False)
    for s in(-1,1): k.prism([(-.26,0),(.27,0),(.25,.12),(.16,.30),(.25,.46),(.25,.62),(.17,.70),(.02,.64),(-.16,.72),(-.24,1.22),(-.33,1.26),(-.40,1.18),(-.30,.55)],-.035,.035,'woodd'); p=k.P[-1]; V=p['V'].copy(); p['V']=np.c_[V[:,2]+s*1.29,V[:,1],V[:,0]]; p['F']=[f[::-1] for f in p['F']]
if __name__=='__main__':
    import time; t=time.time(); names=[a for a in sys.argv[1:] if a in PARTS_] or list(PARTS_)
    if len(sys.argv)>1 and sys.argv[1].startswith('/'): i,m=map(int,sys.argv[1][1:].split(':')); names=list(PARTS_)[i::m]
    build(names); print('PROPS %.1fs'%(time.time()-t))

# shops, shutters, doors, the tower, roof edges
from kit import *
SH=3.66 # height of the ground floor from the pavement
SHOP=dict(shop=('#6a211f','BAKERY','playfair-display-sc','A'),shopB=('#24462f','BOOKS','cinzel','B'),shopC=('#24375a','PHARMACY','fjalla-one','C'),shopD=('#57294f','FLOWERS','limelight','D'),shoplit=('#4b2c1b','CAFÉ','limelight','L'))
def panel(k,x0,x1,y0,y1,z,c,w=.035,d=.016,mat='woodp'):
    with k.fine():
        rects(k,x0,x1,y0,y1,.016,z-.004,z+.010,mat,col=c); k.box(x0+w,x1-w,y0+w,y1-w,z-.004,z+d,mat,col=c)
def leaf(k,x0,x1,y0,y1,z,c,glass_from=None,knob=1):
    "one door leaf with panels, or glass above"
    k.box(x0,x1,y0,y1,z-.05,z,'woodp',col=c,skip=(0,)) if glass_from is None else (k.box(x0,x1,y0,glass_from,z-.05,z,'woodp',col=c,skip=(0,)),rects(k,x0,x1,glass_from,y1,.075,z-.05,z,'woodp',col=c),glass(k,x0+.05,x1-.05,glass_from+.05,y1-.05,z-.025))
    t=glass_from or y1; h=t-y0; n=3 if glass_from is None else 1; ys=np.cumsum([0,.30,.42,.28]) if n==3 else [0,1.]
    for i in range(n): panel(k,x0+.07,x1-.07,y0+h*ys[i]+.05,y0+h*ys[i+1]-.05,z,c)
    if knob and k.hi:
        x=x1-.045 if knob>0 else x0+.045
        with k.fine(): k.lathe([(.0,-.02),(.016,-.02),(.016,.0),(.010,.012),(.026,.030),(.026,.048),(.0,.058)],0,0,'brass'); P=k.P[-1]; V=P['V'].copy(); P['V']=np.c_[V[:,0]+x,-V[:,2]+y0+.98,V[:,1]+z+.01]; k.box(x-.022,x+.022,y0+.88,y0+1.08,z-.002,z+.008,'brass')
def shop(k,name):
    c,text,font,kind=SHOP[name]; gold='#b8923e'
    k.box(0,3,0,.15,0,.13,'stoneG',skip=(1,3)); rx=(0,1.86) if kind=='L' else (1.14,3) if kind=='C' else (0,3); k.box(rx[0],rx[1],.15,.62,0,.05,'woodp',col=c,skip=(0,)+(() if kind in 'CL' else (1,3)))
    for a,b in ((0,.17),(2.83,3.)): # pilasters with brackets
        e=(3,) if a==0 else (1,); k.box(a,b,.15,2.88,0,.115,'woodp',col=c,skip=e+(0,2)); k.sweep([(2.88,0),(2.88,.13),(2.96,.155),(3.06,.165),(3.16,.215),(3.28,.29),(3.38,.30),(3.38,0)],a+(.0 if a==0 else .02),b-(.02 if a==0 else 0),'woodp',col=c,lo=[(2.88,0),(2.88,.13),(3.10,.18),(3.38,.30),(3.38,0)])
        with k.fine(): x0,x1=(-.13,.13); (panel(k,x0,x1,.34,1.10,.115,c),panel(k,x0,x1,1.16,2.56,.115,c)) if a==0 else None; k.box(a,b,.15,.30,.1,.14,'woodp',col=c); k.box(a,b,2.64,2.70,.1,.135,'woodp',col=c); k.box(a,b,2.78,2.88,.1,.15,'woodp',col=c)
    door=None; x0,x1=.17,2.83
    if kind=='C': door=(.24,1.10); x0=1.18
    if kind=='L': door=(1.90,2.76); x1=1.82
    y0,y1=.70,2.72; z=-.06; k.box(.17,2.83,2.72,2.88,0,.07,'woodp',col=c,skip=(1,3)); k.add('woodp',[[.17,y0,.05],[.17,2.72,.05],[.17,2.72,z-.04],[.17,y0,z-.04]],[[0,1,2,3][::-1]],col=c); k.add('woodp',[[2.83,y0,.05],[2.83,2.72,.05],[2.83,2.72,z-.04],[2.83,y0,z-.04]],[[0,1,2,3]],col=c); k.add('woodp',[[.17,2.72,.05],[2.83,2.72,.05],[2.83,2.72,z-.04],[.17,2.72,z-.04]],[[0,1,2,3]],col=c)
    if door:
        a,b=door; k.box(a-.07,a,.15,2.72,-.10,.03,'woodp',col=c,skip=(0,2)); k.box(b,b+.08,.15,2.72,-.10,.03,'woodp',col=c,skip=(0,2)); leaf(k,a,b,.16,2.20,-.05,c,.95,1 if kind=='C' else -1); k.box(a,b,2.20,2.28,-.10,.0,'woodp',col=c,skip=(1,3)); glass(k,a,b,2.28,2.72,-.08)
        k.box(a-.07,b+.08,.13,.165,-.1,.16,'stoneG',skip=(0,))
    k.sweep([(.62,0),(.62,.10),(.66,.125),(.69,.125),(.70,z)],x0,x1,'woodp',col=c,caps=(1,1) if door else (0,0)); w=x1-x0
    n={'A':3,'B':6,'C':2,'D':1,'L':2}[kind]; tr=2.26; m=.045
    k.box(x0,x1,y0,y0+m,z-.03,z+.03,'woodp',col=c,skip=(0,1,3)); k.box(x0,x0+m,y0+m,y1,z-.03,z+.03,'woodp',col=c,skip=(0,2,3)); k.box(x1-m,x1,y0+m,y1,z-.03,z+.03,'woodp',col=c,skip=(0,2,1)); glass(k,x0,x1,y0+m,y1,z-.012)
    for i in range(1,n): k.box(x0+w*i/n-.022,x0+w*i/n+.022,y0+m,y1,z-.02,z+.045,'woodp',col=c,skip=(0,2))
    if kind=='B':
        for j in range(1,5): y=y0+(y1-y0)*j/5; k.box(x0+m,x1-m,y-.018,y+.018,z-.02,z+.03,'woodp',col=c,skip=(1,3))
    else:
        k.box(x0+m,x1-m,tr-.03,tr+.03,z-.02,z+.055,'woodp',col=c,skip=(1,3)); q=max(3,round(w/.44))
        for i in range(1,q):
            if abs((i*n/q)%1)>.01: k.box(x0+w*i/q-.012,x0+w*i/q+.012,tr+.03,y1,z-.02,z+.02,'woodp',col=c,skip=(0,2))
    if kind in 'AD': # round heads and brackets
        for i in range(n):
            a,b=x0+w*i/n+.02,x0+w*(i+1)/n-.02
            with k.fine():
                r=min(.34,(b-a)/2); 
                for s,cx in ((1,a+r),(-1,b-r)): 
                    P=[(cx-s*r,tr-.03),(cx-s*r,tr-.03-r)]+[(cx-s*r*math.cos(t),tr-.03-r+r*math.sin(t)) for t in np.linspace(0,PI/2,9)]; P=P if area2(np.array(P))>0 else P[::-1]; k.prism(P,z-.015,z+.03,'woodp',col=c); k.ball((cx-s*r*.72,tr-.03-r*.26,z+.03),(.035,.035,.012),'brass')
    # the board with the name
    k.box(.12,2.88,2.88,3.38,0,.10,'woodp',col=c,skip=(1,3)); 
    with k.fine(): rects(k,.24,2.76,2.94,3.32,.022,.09,.122,'gilt')
    k.add('sign:'+name,[[.27,2.965,.108],[2.73,2.965,.108],[2.73,3.295,.108],[.27,3.295,.108]],[[0,1,2,3]],front=True,uv=[(0,0),(1,0),(1,1),(0,1)],col=c) if k.hi else None
    k.sweep(cym(3.38,3.60,.34),0,3,'woodp',col=c,caps=(0,0),lo=cymL(3.38,3.60,.34)); k.sweep([(3.60,.34),(3.615,.35),(SH,.0)],0,3,'leadc',caps=(0,0))
    with k.fine(): [k.box(.03+i*.10,.03+i*.10+.05,3.365,3.415,0,.15,'woodp',col=c) for i in range(30)]
def shutter(k,name):
    for a,b in ((0,.20),(2.80,3.)): k.box(a,b,0,3.02,0,.10,'stoneG',skip=(0,2,3 if a==0 else 1)); 
    with k.fine():
        for a,b in ((0,.20),(2.80,3.)): k.box(a,b,0,.26,.09,.13,'stoneG'); [k.box(a,b,.62+i*.46,.632+i*.46,.092,.103,'iron') for i in range(5)] if 0 else None
    k.box(0,3,3.02,3.50,0,.12,'stoneG',skip=(1,3)); k.sweep([(3.50,0),(3.50,.16),(3.56,.20),(3.62,.20),(SH,0)],0,3,'stoneG',caps=(0,0)); k.box(.20,2.80,2.72,3.02,-.10,.06,'steelp',col='#5f6266',skip=(1,3,2))
    c='#737a80' if name=='shutter' else '#6d7a78'; n=36; h=2.72/n; z=-.06
    if k.hi:
        P=[]
        for i in range(n): P+= [(i*h+h*t,z+.026*math.sin(PI*min(1,t*1.12))**.7) for t in (.0,.08,.2,.4,.6,.8,.92)]
        k.sweep(P,.20,2.80,'steelp',caps=(0,0),col=c); k.box(.20,2.80,0,.10,z,z+.05,'steelp',col=c); k.box(1.42,1.58,.03,.075,z+.05,z+.075,'iron'); [k.box(x-.03,x+.03,0,2.72,z,z+.055,'steelp',col='#4e5256') for x in (.23,2.77)]
    else: k.add('steelp',[[.20,0,z+.02],[2.80,0,z+.02],[2.80,2.72,z+.02],[.20,2.72,z+.02]],[[0,1,2,3]],front=True)
    for x,s in ((.20,1),(2.80,-1)): f=[0,1,2,3] if s<0 else [3,2,1,0]; k.add('stoneG',[[x,0,.10],[x,2.72,.10],[x,2.72,z],[x,0,z]],[f])
# doors stand in front of any wall: box x 0..1.9, y 0..3.3
DW,DH=1.9,3.30
def door0(k):
    c='#5b211d'; k.box(0,DW,0,.075,0,.52,'stoneG'); k.box(.10,DW-.10,.075,.15,0,.32,'stoneG')
    for a,b in ((0,.27),(DW-.27,DW)):
        k.box(a,b,.0 if 0 else .15,2.72,0,.17,'stoneG',skip=(0,2)); 
        with k.fine(): k.box(a-.0,b,.15,.36,.16,.20,'stoneG'); rects(k,a+.05,b-.05,.46,2.50,.018,.165,.18,'stoneG'); k.box(a,b,2.56,2.61,.16,.19,'stoneG'); k.box(a,b,2.65,2.72,.16,.21,'stoneG')
    k.box(0,DW,2.72,2.98,0,.18,'stoneG',skip=(0,)); k.sweep(cym(2.98,3.24,.34),0,DW,'stoneG',lo=cymL(2.98,3.24,.34)); k.sweep([(3.24,.34),(DH,0)],0,DW,'leadc',caps=(0,0)); k.box(.27,DW-.27,.15,2.72,0,.012,'woodp',col=c,skip=(0,1,2,3))
    with k.fine(): [k.box(.03+i*.115,.09+i*.115,2.97,3.03,0,.22,'stoneG') for i in range(16)]; k.box(.55,DW-.55,2.77,2.93,.17,.195,'stoneG'); k.ball((DW/2,2.85,.19),(.06,.06,.03),'stoneG')
    for x,s in ((.27,1),(DW-.27,-1)): k.add('stoneG',[[x,.15,.17],[x,2.72,.17],[x,2.72,.01],[x,.15,.01]],[[3,2,1,0] if s>0 else [0,1,2,3]])
    k.add('stoneG',[[.27,2.72,.18],[DW-.27,2.72,.18],[DW-.27,2.72,.01],[.27,2.72,.01]],[[0,1,2,3]]); a,b=.27,DW-.27; m=DW/2; k.box(a,b,2.24,2.32,.01,.07,'woodp',col=c,skip=(1,3)); glass(k,a,b,2.32,2.72,.03)
    with k.fine(): rects(k,a,b,2.32,2.72,.04,.02,.055,'woodp',col=c); [k.tube([(m,2.34,.05),(m+.52*math.sin(t),2.34+.36*math.cos(t),.05)],.010,'iron') for t in np.linspace(-1.35,1.35,7)]; k.path([(-.012,.04),(-.012,.062),(.012,.062),(.012,.04)],arc(m,2.34,.16,0,PI,14),'iron')
    leaf(k,a,m-.006,.15,2.24,.045,c,knob=1); leaf(k,m+.006,b,.15,2.24,.045,c,knob=-1)
def door1(k):
    k.box(0,DW,0,.08,0,.50,'stoneD'); k.box(.10,DW-.10,.08,.15,0,.30,'stoneD'); x0,x1=.30,DW-.30; ys=1.45; T=pointed(x0,x1,ys,.86,k.n(16,5)); H=(x0,x1,.15,T); top=3.06; k.wall('stoneD',top,H,x0=0,x1=DW,y0=.15,z=.17); k.reveal('stoneD',H,.0+.14,z=.17,sill=False)
    k.add('stoneD',[[0,.15,.17],[0,top,.17],[0,top,0],[0,.15,0]],[[0,1,2,3]]); k.add('stoneD',[[DW,.15,.17],[DW,top,.17],[DW,top,0],[DW,.15,0]],[[3,2,1,0]]); k.sweep([(top,0),(top,.19),(top+.06,.26),(top+.14,.27),(DH,0)],0,DW,'stoneD')
    L=[(x1,.15)]+[tuple(p) for p in T[::-1]]+[(x0,.15)]
    with k.fine():
        for d,r,z in ((.045,.040,.165),(-.055,.036,.175)): k.path([(d-r,z-.02),(d-r*.7,z+r*.7),(d,z+r),(d+r*.7,z+r*.7),(d+r,z-.02)],L,'stoneD')
        for s in(0,1): cx=.24 if s==0 else DW-.24; k.path([(-.014,.165),(-.010,.190),(.010,.190),(.014,.165)],arc(cx,2.80,.125,0,2*PI,24)[:-1],'stoneD',closed=True); [k.ball((cx+.06*math.cos(t),2.80+.06*math.sin(t),.17),(.040,.040,.022),'stoneD') for t in (0,PI/2,PI,1.5*PI)]
        for x in (.12,DW-.12): k.lathe([(.075,.15),(.075,.24),(.055,.27),(.055,1.30),(.075,1.34),(.095,1.46),(.095,1.50)],x,.17,'stoneD')
    P=[(x0,.15),(x1,.15)]+[tuple(p) for p in T[::-1]]; P=[p for i,p in enumerate(P) if i==0 or np.hypot(p[0]-P[i-1][0],p[1]-P[i-1][1])>1e-6]
    if k.hi:
        n=8; w=(x1-x0)/n
        for i in range(n): a,b=x0+i*w+.004,x0+(i+1)*w-.004; f=lambda x: ys+math.sqrt(max(0,(.86*(x1-x0))**2-(.86*(x1-x0)-min(x-x0,x1-x))**2)); k.prism([(a,.15),(b,.15),(b,f(b)),((a+b)/2,f((a+b)/2)),(a,f(a))],0,.045+.004*(i%2),'oak')
        for y in (.55,1.40,2.05):
            for s in (1,-1): m=DW/2; k.tube([(m+s*.63,y,.058),(m+s*.35,y,.062),(m+s*.12,y,.060)],[.030,.024,.012],'iron',n=6); [k.ball((m+s*(.16+q*.13),y,.075),(.014,.014,.010),'iron') for q in range(4)]
        k.box(DW/2-.004,DW/2+.004,.15,2.55,.0,.052,'iron'); [k.path([(-.010,.05),(-.010,.075),(.010,.075),(.010,.05)],arc(DW/2+s*.12,1.06,.055,0,2*PI,18)[:-1],'iron',closed=True) for s in (-1,1)]
    else: k.add('oak',[[*p,.045] for p in P],ear(P),front=True)
def tower(k):
    for a,b in ((0,.27),(2.73,3.)): k.box(a,b,0,3.2,0,.24,'conc2',skip=(0,2,3 if a==0 else 1))
    with k.fine(): [k.box(x-.022,x+.022,0,3.2,.235,.262,'conc2') for x in (.05,.14,.23,2.77,2.86,2.95)]
    k.box(1.38,1.62,0,3.2,0,.13,'conc2',skip=(0,2)); 
    for a,b in ((.27,1.38),(1.62,2.73)):
        k.wall('conc2',3.2,(a+.07,b-.07,1.0,[(a+.07,3.0),(b-.07,3.0)]),x0=a,x1=b); H=(a+.07,b-.07,1.0,[(a+.07,3.0),(b-.07,3.0)]); k.reveal('conc2',H,.16); k.box(a+.07,b-.07,.10,.92,0,.03,'bronze'); m=(a+b)/2
        with k.fine():
            for i in range(5): y=.16+i*.15; k.prism([(a+.12,y),(m,y+.20),(b-.12,y),(b-.12,y+.05),(m,y+.25),(a+.12,y+.05)],.025,.055,'bronze') if y+.25<.92 else None
            k.sweep([(.92,0),(.92,.05),(.97,.05),(1.0,-.1)],a+.05,b-.05,'conc2')
        rects(k,a+.07,b-.07,1.0,3.0,.045,-.19,-.12,'steelp',col='#2e2b2b'); k.box(m-.018,m+.018,1.04,2.96,-.18,-.115,'steelp',col='#2e2b2b',skip=(0,2)); [k.box(a+.11,b-.11,y-.015,y+.015,-.18,-.12,'steelp',col='#2e2b2b',skip=(1,3)) for y in (1.5,2.0,2.5)]; glass(k,a+.09,b-.09,1.02,2.98,-.16)
# roof edges: 3 m long, y 0 = 36 cm below the roof, top at .78; the back faces the roof
def top_(k,z,mat='stone',y=.78,back=.25): k.sweep([(y,z),(y,-back),(.36,-back)],0,3,mat,caps=(0,0),uv='cell') if not k.hi else None
def edge0(k):
    k.box(0,3,0,.60,-.02,.05,'wall:b0',skip=(0,1,2,3)); n=6; w=3/n
    for i in range(n):
        a=i*w; T=arc(a+w/2,.20,w/2-.055,PI,0,k.n(12,2)); k.wall('wall:b0',.46,(a+.055,a+w-.055,.03,T),x0=a,x1=a+w,y0=.03,z=.13) if k.hi else None
        if k.hi: k.reveal('b0r',(a+.055,a+w-.055,.03,T),.08,z=.13,sill=False); k.prism([(a-.055,-.02),(a+.055,-.02),(a+.055,.04),(a-.055,.04)],0,.13,'stone')
    if not k.hi: k.box(0,3,.16,.46,.05,.13,'wall:b0',skip=(1,3))
    k.sweep([(.46,.05),(.46,.17),(.53,.17),(.53,.21),(.60,.21)],0,3,'wall:b0',caps=(0,0)); k.sweep([(.60,.21),(.60,.30),(.66,.33),(.74,.33),(.78,.27)],0,3,'stone',caps=(0,0)); top_(k,.27)
def edge1(k):
    k.sweep([(0,0),(0,.05),(.05,.07),(.10,.07),(.10,.09),(.20,.09)],0,3,'stoneG',caps=(0,0)); k.sweep([(.20,.09),(.20,.13),(.30,.13)],0,3,'stoneG',caps=(0,0))
    with k.fine(): [k.box(.02+i*.0938,.02+i*.0938+.055,.115,.20,.08,.13,'stoneG') for i in range(32)]
    for i in range(7 if not k.hi else 8): x=.10+i*.4; k.box(x,x+.17,.30,.41,.1,.36,'stoneG') if i<7 or k.hi else None
    k.sweep([(.30,.13),(.41,.14),(.41,.38),(.47,.40),(.52,.45),(.57,.45),(.60,.30)],0,3,'stoneG',caps=(0,0),lo=[(.30,.13),(.41,.14),(.41,.38),(.55,.45),(.60,.30)]); k.box(0,3,.60,.78,-.05,.16,'stoneG',skip=(0,1,3)); top_(k,.16,'stoneG')
def edge2(k):
    k.box(0,3,0,.42,0,.03,'stucco',skip=(0,1,2,3)); 
    for i in range(5 if not k.hi else 6): x=.22+i*.6; k.sweep([(.04,0),(.10,.05),(.22,.12),(.34,.26),(.40,.36),(.44,.36),(.44,0)],x,x+.13,'woodp',col='#5a4634',lo=[(.04,0),(.22,.12),(.40,.36),(.44,0)]) if i<5 or k.hi else None
    k.box(0,3,.44,.52,0,.42,'woodp',col='#5a4634',skip=(1,3)); 
    with k.fine(): [k.box(.02+i*.15,.02+i*.15+.14,.50,.525,0,.425,'woodp',col='#665039') for i in range(20)]
    k.sweep([(.52,.40)]+[(.62+.085*math.sin(t),.47+.085*math.cos(t)) for t in np.linspace(-1.75,1.4,9)]+[(.70,.36),(.78,.05)],0,3,'copper',caps=(0,0),lo=[(.52,.40),(.56,.55),(.66,.55),(.70,.36),(.78,.05)]); top_(k,.05,'copper')
def edge3(k):
    for i,(y0,y1,z) in enumerate(((0,.14,.03),(.14,.28,.07),(.28,.42,.12))): k.box(0,3,y0,y1,-.02,z,'wall:b3',skip=(1,3,0 if i else 9))
    with k.fine(): [k.box(.06+i*.25,.06+i*.25+.12,.30,.42,.1,.17,'b3') for i in range(12)]
    k.box(0,3,.42,.62,-.02,.17,'wall:b3',skip=(1,3)); k.sweep([(.62,.17),(.62,.22),(.70,.24),(.78,.20)],0,3,'concrete',caps=(0,0)); top_(k,.20,'concrete')
def edge4(k):
    k.box(0,3,0,.20,0,.06,'oak',skip=(1,3))
    for i in range(6 if k.hi else 5): x=.14+i*.6; k.sweep([(.16,0),(.18,.30),(.24,.44),(.32,.46),(.34,0)],x,x+.12,'oak') if x<2.9 else None
    k.box(0,3,.34,.39,0,.48,'oak',skip=(1,3)); 
    if k.hi:
        for r in range(3):
            for i in range(-1,14): g=math.sin(i*7.1+r*3.3); x=i*.23+(r%2)*.115; p=len(k.P); k.box(x+.004,x+.226,.39+r*.115-.02,.39+r*.115+.15,.50-r*.14,.52-r*.14+.004*g,'slate'); k.spin(p,np.array([x+.115,.39+r*.115,.51-r*.14]),rx=-.62)
    else: k.sweep([(.39,.54),(.78,.06)],0,3,'slate',caps=(0,0))
    top_(k,.06,'slate')
def edge5(k):
    k.box(0,3,0,.36,-.02,.03,'stoneD',skip=(0,1,2,3)); k.sweep([(-.0,0),(.0,.07),(.05,.09),(.08,.05)],0,3,'stoneD',caps=(0,0)); k.sweep([(.30,.03),(.33,.12),(.40,.15),(.44,.09)],0,3,'stoneD',caps=(0,0),lo=[(.30,.03),(.34,.14),(.40,.15),(.44,.09)])
    with k.fine():
        for i in range(12): cx=.125+i*.25; k.path([(-.012,.03),(-.009,.055),(.009,.055),(.012,.03)],[(cx+.10,.08)]+[tuple(p) for p in pointed(cx-.10,cx+.10,.16,.95,8)[::-1]]+[(cx-.10,.08)],'stoneD'); k.ball((cx,.17,.03),(.03,.045,.02),'stoneD')
        k.ball((1.5,.36,.16),(.13,.13,.12),'stoneD')
    k.box(0,3,.44,.52,-.25,.09,'stoneD',skip=(0,1,3) if k.hi else (0,1,3)); w=.75
    for i in range(4): x=.125+i*w; k.box(x,x+.5,.52,.72,-.25,.09,'stoneD',skip=(0,)); k.sweep([(.72,.13),(.78,-.08),(.72,-.29)],x-.03,x+.53,'stoneD') 
EDGE_=[edge0,edge1,edge2,edge3,edge4,edge5]
# ---- small things on the walls
def plinth(k,mat='stoneG'):
    k.box(0,3,0,.50,0,.09,mat,skip=(0,1,2,3)); 
    if k.hi: [k.box(i*1.0+.008,i*1.0+.992,.012,.49,.02,.10,mat) for i in range(3)]
    k.sweep([(.50,.10),(.56,.10),(.62,.0)],0,3,mat,caps=(0,0))
def door2(k): # steel back door, 1.2 x 2.45
    c='#4a5a52'; k.box(0,1.2,0,.06,0,.20,'concrete'); rects(k,0,1.2,.06,2.45,.09,0,.07,'steelp',col='#3c4442'); k.box(.09,1.11,.15 if 0 else .06,2.36,0,.03,'steelp',col=c,skip=(0,1,2,3))
    with k.fine():
        k.box(.12,1.08,.10,2.33,.02,.045,'steelp',col=c); k.box(.15,1.05,.13,.50,.045,.050,'iron'); [k.ball((.17+i*.143,.17+j*.29,.05),(.008,.008,.006),'iron') for i in range(7) for j in range(2)]
        k.box(.20,1.0,1.42,1.50,.045,.052,'steelp',col=c); k.box(.93,1.03,.98,1.18,.045,.062,'iron'); k.tube([(.98,1.10,.06),(.98,1.10,.10),(.84,1.10,.10)],.011,'iron'); rects(k,.40,.80,1.62,2.08,.04,.04,.06,'steelp',col='#38403c'); [k.box(.44+i*.07,.452+i*.07,1.66,2.04,.045,.058,'iron') for i in range(5)]; k.box(.44,.76,1.66,2.04,.040,.046,'glassd')
        [k.box(.10,.155,y,y+.14,.03,.062,'iron') for y in (.35,1.18,2.0)]
def grate(k): # barred cellar window, 1.2 x 1.05
    k.sweep([(0,0),(0,.07),(.05,.10),(.11,.10),(.13,-.02)],0,1.2,'stoneG',lo=[(0,0),(.02,.09),(.11,.10),(.13,-.02)]); rects(k,.04,1.16,.13,1.05,.12,0,.05,'stoneG'); k.box(.16,1.04,.25,.93,0,.006,'glassd',skip=(0,1,2,3))
    if k.hi:
        [k.tube([(.24+i*.12,.20,.06),(.24+i*.12,.98,.06)],.013,'iron',n=8) for i in range(7)]; [k.box(.13,1.07,y,y+.03,.045,.075,'iron') for y in (.36,.60,.82)]
    else: k.box(.16,1.04,.25,.93,.0,.055,'iron',skip=(0,1,2,3))
def acbox(k): # .86 x .60 x .42
    c='#a7a69e'; k.box(.02,.84,.06,.58,0,.40,'steelp',col=c); 
    with k.fine():
        k.lathe([(.23,0)],0,0,'iron') if 0 else None; k.path([(-.010,.395),(-.010,.42),(.010,.42),(.010,.395)],arc(.30,.32,.20,0,2*PI,32)[:-1],'steelp',closed=True,col=c); k.box(.12,.48,.14,.50,.398,.402,'dark'); [k.path([(-.004,.40),(-.004,.415),(.004,.415),(.004,.40)],arc(.30,.32,r,0,2*PI,26)[:-1],'steelp',closed=True,col='#8b8a84') for r in (.05,.09,.13,.17)]; [k.box(.10,.50,.32-.004+0,.32+.004,.41,.418,'steelp',col='#8b8a84')]; [k.box(.58,.80,.14+i*.05,.165+i*.05,.395,.412,'steelp',col='#8b8a84') for i in range(8)]
    for x in (.10,.72): k.box(x,x+.05,0,.06,0,.38,'iron')
def ebox(k): # meter box with pipe .5 x .8
    c='#6f7a6c'; k.box(.02,.48,.06,.74,0,.16,'steelp',col=c)
    with k.fine(): k.box(.05,.45,.10,.70,.155,.172,'steelp',col=c); k.box(.40,.43,.36,.44,.17,.19,'iron'); k.box(.10,.32,.50,.62,.170,.176,'brass'); [k.tube([(x,.74,.06),(x,.80,.06)],.018,'iron') for x in (.12,.20,.28)]; [k.tube([(x,.0,.06),(x,.06,.06)],.018,'iron') for x in (.16,.30)]
def vent(k): # .62 x .62
    rects(k,.02,.60,.02,.60,.05,0,.06,'steelp',col='#7f8280'); k.box(.07,.55,.07,.55,0,.01,'dark',skip=(0,1,2,3))
    with k.fine():
        for i in range(8): p=len(k.P); y=.10+i*.06; k.box(.07,.55,y-.026,y+.026,.025,.031,'steelp',col='#8b8e8b'); k.spin(p,np.array([0,y,.028]),rx=-.7)

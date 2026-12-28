from th1 import *; T={}; import th1
def thing(name,el=18,az=-26,paper=False,**k):
    def w(f): T[name]=(f,dict(el=el,az=az),paper,k); return f
    return w
def front(name,f,w=1.56,h=2.13,el=8,az=0,**k):
    kk={q:k.pop(q) for q in('amb','key','rim') if q in k}; T[name]=(lambda:page(sheet(name,f),w,h,**k),dict(el=el,az=az),True,kk)
def paper(name,f,**k): front(name,f,**{'el':12,'az':-16,**k})
# ---- night 4
def pad(w,h,t,mat,seed=1,wr=.02,x=0,y=0,z=0,n=60,r=.10): # a soft folded piece of cloth
    q=np.random.default_rng(seed); a=q.uniform(0,TAU,6); f=q.uniform(1.,3.,6)
    def F(u,v): X,Y=(u-.5)*w,(v-.5)*h; e=np.minimum(np.minimum(u,1-u)*w,np.minimum(v,1-v)*h); Z=t*np.clip(e/r,0,1)**.4; W=sum(np.sin(f[i]*(X*math.cos(a[i])+Y*math.sin(a[i]))*3+a[i]*3) for i in range(6))*wr*np.clip(e/.2,0,1); return X,Y,Z+W
    with at(x,y,z): grid(F,n,n,mat)
@thing('coat',el=26,az=-14)
def coat():
    with at(rx=-24):
        w=cloth('#eceae4',170.,.8,.3,.04,.18); [pad(1.72-.02*i,2.02,.16,w,seed=3+i,z=-.22+i*.11,wr=.010) for i in range(3)]; w2=cloth('#f4f2ec',170.,.8,.3,.03,.18); dk=solid('#2b4a78',.7)
        plate([(-.34,1.03),(.34,1.03),(.05,.18),(-.05,.18)],.02,dk,z=.165); plate([(-.34,1.03),(.34,1.03),(.0,.62)],.02,solid('#d9e6ee',.7),z=.178)
        for s in(-1,1): plate([(s*.30,1.06),(s*.62,.98),(s*.60,.62),(s*.42,.56),(s*.50,.48),(s*.04,.06),(s*.0,.16)],.035,w2,b=.015,z=.19); plate([(s*.0,1.10),(s*.34,1.12),(s*.64,.96),(s*.30,.80)],.05,w2,b=.02,z=.20)
        tube([(0,.10,.175),(.0,-.98,.175)],.008,solid('#b9b7b0',.8)); [cyl(.045,.02,solid('#d8d6cf',.35),axis='z',x=-.08,y=y,z=.185,seg=32) for y in(-.12,-.42,-.72)]
        plate([(.20,-.02),(.68,-.02),(.68,-.50),(.44,-.58),(.20,-.50)],.03,w2,b=.012,z=.185)
        def tag(): p=Pg(620,220,'#ffffff',clean=True); p.rect(0,0,620,56,c='#1f7f8c'); p.t(310,140,'Dr. Emil Novak',84,SANS,'#1c2a30','mm'); return p
        box(.60,.21,.03,plastic('#ffffff',.3),r=.01,x=.46,y=.20,z=.20); flatpic(sheet('emiltag',tag),.58,.195,x=.46,y=.20,z=.2165,rough=.3,bump=0)
        def nt(): p=Pg(420,420,'#f6e9a8',seed=4,age=.2); p.t(40,30,'I am behind\nDoor 4.',74,ILKA,'#23304e'); return p
        with at(.44,.0,.172,rz=6): page(sheet('emilnote',nt),.34,.34,curl=.01,wr=.003,corner=.02)
@thing('lens',el=16,az=-16)
def lens():
    with at(rz=-38): lens3()
def tiny(p,x,y,w,n,s=15,c='#2b2a33',seed=2): # lines of writing as small as ants
    r=np.random.default_rng(seed)
    def go(d,L):
        for i in range(n):
            X=x
            while X<x+w: q=r.uniform(14,60); pts=[(X+t*q,y+i*s*1.55+r.uniform(-.32,.32)*s) for t in np.linspace(0,1,max(3,int(q/5)))]; d.line(pts,fill=hexc(c)+(255,),width=2); X+=q+r.uniform(8,14)
    return p.lay(go,.4,.85)
def txt_visit(): p=Pg(760,1040,'#efe8d2',seed=51,age=.4); tiny(p,60,60,630,39); return p.folds(H=(.5,))
paper('visit',txt_visit,seed=15,folds=(.5,))
@thing('visitOn',el=12,az=-12,paper=True)
def visitOn():
    page(sheet('visit',txt_visit),1.7,2.32,seed=15,folds=(.5,),curl=.05)
    def big(): p=Pg(800,800,'#f4eedb',seed=5,age=.15); p.t(400,190,'VISITOR',84,TYPE,'#2b2a33','mm'); p.t(400,350,'You',190,ILKA,'#1f3f9a','mm',sw=2); p.t(400,520,'wants to',104,ILKA,'#1f3f9a','mm'); p.t(400,620,'help',120,ILKA,'#1f3f9a','mm'); a=np.asarray(p.im).copy(); y,x=np.mgrid[0:800,0:800]; a[...,3]=np.where(np.hypot(x-400,y-400)<396,255,0); p.im=Image.fromarray(a); return p
    with at(.12,.10,.42,rz=-36): lens3(.74,.80)
    with at(.12,.10,.40): flatpic(sheet('visitbig',big),1.44,1.44,rough=.3,alpha=True)
def txt_note(): p=Pg(900,760,'#f4e8b8',seed=53,age=.35); p.t(450,190,'3 - 1 - 2',230,ILKA,'#1f3f9a','mm',sw=3); p.t(450,440,'Do not forget it',112,ILKA,'#2a2a32','mm'); p.t(450,570,'again, Emil!',112,ILKA,'#2a2a32','mm'); p.line([(150,320),(750,306)],'#c01c1c',10,.85); return p.folds(V=(.25,.75))
front('note',txt_note,2.1,1.77,seed=16,curl=.05,wr=.014,vfolds=(.25,.75))
def dials(x,y,z,D=(3,1,2)):
    k=metal('#b9bec5',.3); box(.62,.26,.08,k,r=.03,x=x,y=y,z=z)
    for i,d in enumerate(D): cyl(.10,.13,solid('#15171b',.4),axis='x',x=x-.18+i*.18,y=y,z=z+.02,seg=32); text(str(d),.15,solid('#ffffff',.5),'fjalla-one',x=x-.18+i*.18,y=y,z=z+.124)
def suitcase(op):
    m=metal('#9aa0a8',.34,bump=.04,wear=0); e=metal('#c9ced5',.22); W,H,D=2.3,.36,1.5
    if not op:
        with at(rx=0): box(W,.62,D,m,r=.10,seg=5); box(W+.03,.05,D+.03,iron(.4),r=.01); [box(.18,.66,.18,e,r=.06,x=x,z=z) for x in(-W/2+.06,W/2-.06) for z in(-D/2+.06,D/2-.06)]; [box(.20,.24,.06,e,r=.02,x=x,y=.02,z=D/2+.02) for x in(-.70,.70)]; dials(0,.05,D/2+.03); tube([(-.34,-.16,D/2),(-.32,-.16,D/2+.22),(.32,-.16,D/2+.22),(.34,-.16,D/2)],.05,plastic('#17191d',.5)); [box(.06,.012,D-.3,e,r=.004,x=x,y=.312,seg=2) for x in(-.7,-.35,0,.35,.7)]
    else:
        box(W,.10,D,m,r=.04,y=-.18); [box(W,H,.07,m,r=.03,z=z) for z in(-D/2+.035,D/2-.035)]; [box(.07,H,D,m,r=.03,x=x) for x in(-W/2+.035,W/2-.035)]; box(W-.14,.04,D-.14,solid('#17181c',.95,bump=.4),r=.01,y=.0); [box(.18,.40,.18,e,r=.05,x=x,z=z) for x in(-W/2+.06,W/2-.06) for z in(-D/2+.06,D/2-.06)]; dials(0,0,D/2+.03)
        with at(0,.19,-D/2,rx=-108): box(W,.10,D,m,r=.04,y=.10,z=D/2); [box(W,.26,.06,m,r=.02,z=z) for z in(.03,D-.03)]; [box(.06,.26,D,m,r=.02,x=x,z=D/2) for x in(-W/2+.03,W/2-.03)]; box(W-.12,.03,D-.12,solid('#24262c',.95,bump=.4),r=.01,y=.04,z=D/2)
        r=np.random.default_rng(6)
        for i in range(44): syringe(r.uniform(-.82,.82),.10+i*.007,r.uniform(-.42,.42),rx=90+r.uniform(-14,14),ry=r.uniform(0,360),rz=0,k=r.uniform(.72,.86),red=r.choice([.0,.18,.45,.6]))
thing('case',el=24,az=-26)(lambda:suitcase(0)); thing('caseOn',el=32,az=-22)(lambda:suitcase(1))
def txt_env(to=''): 
    p=Pg(1000,640,'#e9dfc8',seed=57,age=.35); p.t(330,330,'To',96,HAND,'#23304e'); p.line([(440,430),(860,424)],'#23304e',4,.7); p.line([(440,520),(780,516)],'#23304e',4,.5); p.rect(806,46,946,226,c='#f7f1e2'); p.rect(820,60,932,212,c='#a83244'); p.oval(876,130,36,c='#f0d9b0'); p.poly([(846,200),(876,120),(906,200)],'#f0d9b0'); [p.oval(806+i*20,46,6,c='#e9dfc8') for i in range(8)]; [p.oval(806+i*20,226,6,c='#e9dfc8') for i in range(8)]; return p
def envelope(x=0,y=0,z=0,rz=0):
    with at(x,y,z,rz=rz): page(sheet('env',txt_env),2.2,1.41,seed=18,curl=.03,wr=.006,corner=.03,thick=.05,back='#e2d6bc')
@thing('env',el=14,az=-18,paper=True)
def env(): envelope()
def txt_env2(): p=Pg(760,1040,'#f3ecd8',seed=59,age=.3); p.para(66,70,640,'They take too much. I am so tired. But when I see the people get up again, I say yes once more.',86,HAND,lead=1.2,c='#23304e'); return p.folds(H=(.335,.665))
@thing('folded',el=26,az=-24,paper=True)
def folded():
    m=pmat(sheet('foldback',lambda:Pg(760,1040,'#f3ecd8',seed=59,age=.3).folds(H=(.335,.665))),rough=.8,trans=.1)
    prof=spline([(-.02,-.62),(.42,-.60),(.50,-.52),(.44,-.42),(-.30,-.10),(-.38,.0),(-.30,.08),(.30,.40),(.40,.52)],14); prof=np.array(prof)
    with at(rx=0): grid(lambda u,v:((u-.5)*2.0,np.interp(v,np.linspace(0,1,len(prof)),prof[:,1])*.72,np.interp(v,np.linspace(0,1,len(prof)),prof[:,0])*1.5),30,120,m,thick=.012)
@thing('envOn',el=12,az=-14,paper=True)
def envOn():
    with at(.10,.52,-.14,rz=-5): page(sheet('envletter',txt_env2),1.55,2.12,seed=19,folds=(.335,.665),curl=.04)
    envelope(-.06,-.62,.10,4)
def txt_bill():
    p=Pg(760,1040,'#eceade',seed=61,age=.35); p.t(60,54,'BILL',120,SANS,'#22242a'); p.t(700,76,'No. 0312',46,TYPE,'#22242a','ra'); p.line([(60,212),(700,212)],w=6); y=250
    for a,b in(('robot dogs','40'),('drones','25'),('voice','1')): p.t(70,y,b,104,SANS,'#a3202a'); p.t(250,y+22,a,74,TYPE,'#22242a'); y+=140; p.line([(60,y-14),(700,y-14)],w=2,al=.5)
    p.t(70,y+20,'to: City Hospital',52,TYPE,'#22242a'); p.stamp(500,880,130,'PAID','','#1f7a3c',-16,.75); return p.folds(H=(.5,))
paper('bill',txt_bill,seed=20,folds=(.5,))
def walkie(on):
    with at(rz=-8):
        b=plastic('#2f3a34',.5,bump=.15); k=plastic('#14171a',.5); box(1.05,1.75,.50,b,r=.13,seg=5); box(.90,.46,.52,k,r=.05,y=.46); flatpic(sheet('wk%d'%on,lambda:scr_wk(on)),.72,.30,y=.49,z=.262,glow=1.8 if on else 0,rough=.2,coat=.8,bump=0); [box(.62,.035,.02,k,r=.01,y=-.02-i*.085,z=.252,seg=2) for i in range(6)]
        cyl(.085,.24,k,x=-.36,y=.96); cyl(.075,.74,k,r2=.05,x=-.36,y=1.34); cyl(.07,.14,k,x=.06,y=.93); cyl(.09,.16,k,x=.36,y=.93); box(.07,.52,.30,solid('#c2562a',.5),r=.03,x=-.545,y=.30); cyl(.035,.02,glow('#42ff6a',9.) if on else solid('#1c3a22',.3),axis='z',x=.40,y=.78,z=.255)
        def tp(): p=Pg(640,200,'#efe6c4',seed=8,age=.3); p.t(320,96,'EMIL',150,MARK,'#1c2430','mm'); return p.tear('r',.985,.012).tear('l',.985,.012)
        with at(.0,-.66,.262,rz=4): flatpic(sheet('emiltape',tp),.86,.27,rough=.7,alpha=True)
def scr_wk(on): p=Pg(720,300,'#0c1512' if not on else '#123d22',clean=True); p.t(360,150,'CH 4' if on else '',190,SANS,'#7dffa0','mm'); return p
thing('walkie',el=12,az=-24)(lambda:walkie(0)); thing('walkieOn',el=12,az=-24)(lambda:walkie(1))
def twocells(c1,c2,tx):
    def lab(): p=Pg(420,760,c1,clean=True); p.rect(0,0,420,120,c=c2); p.t(210,400,tx,170,SANS,'#ffffff','mm',rot=0); p.t(210,60,'+',150,SANS,'#1a1a1e','mm'); return p
    im=sheet('cell'+tx.strip('.').replace('.','')+c1[1:],lab)
    with at(-.42,0,-.05,rz=-3,ry=-10): battery(.34,1.85,c1,c2,im)
    with at(.52,-.02,.18,rz=14,ry=14): battery(.34,1.85,c1,c2,im)
thing('batts',el=20,az=-18)(lambda:twocells('#1d3f7a','#d9a441','AA'))
@thing('sock',el=14,az=-14)
def sock():
    P=[(-.30,1.05,0),(-.30,.60,0),(-.29,.15,0),(-.24,-.30,0),(-.02,-.66,0),(.36,-.82,0),(.78,-.84,0),(1.02,-.80,0)]; tube(P,.36,cloth('#e9e2d6',90.,.95,.6,.06,.5,'#c23a4a',4.2),rad=[1.0,.92,.92,1.0,1.10,.95,.92,.55],res=12); k=cloth('#c23a4a',90.,.95,.6,.06,.5); torus(.355,.075,k,x=-.30,y=1.05,axis='y'); torus(.35,.07,k,x=-.30,y=.94,axis='y'); cyl(.33,.02,solid('#1a0d10',.95),x=-.30,y=1.075); ball(.31,k,x=.98,y=-.80,k=(1.,.98,1.)); ball(.32,k,x=-.16,y=-.62)
    with at(-.62,.18,.22,ry=0): plate(heart(.15),.02,k,x=.33,y=.18,z=.13)
# ---- night 5
@thing('stick',el=22,az=-28)
def stick():
    with at(rz=24): 
        b=metal('#b8262e',.34,wear=.4); box(.86,1.35,.26,b,r=.10,seg=5,y=-.35); m=metal('#d3d7dc',.2); box(.60,.62,.17,m,r=.02,y=.62); [box(.11,.11,.02,solid('#111215',.6),r=.01,x=x,y=.70,z=.082) for x in(-.13,.13)]; tube([(-.20,-.02,.135),(.0,-.52,.135)],.022,metal('#f1ede6',.35),smooth=False); tube([(.0,-.52,.135),(.24,.04,.135)],.022,metal('#f1ede6',.35),smooth=False); cyl(.09,.27,solid('#111215',.6),axis='z',y=-.86); torus(.24,.022,m,y=-1.08,z=0)
def scr_lap(on):
    p=Pg(1100,700,'#06080a' if not on else '#0b1420',clean=True)
    if on:
        p.rect(0,0,1100,84,c='#1c3350'); p.t(36,14,'PLAN OF THE VOICE',50,SANS,'#bfe0ff'); [p.oval(1060-i*44,42,12,c=c) for i,c in enumerate(('#ff5f56','#ffbd2e','#27c93f'))]
        for i,(a,b) in enumerate((('TASK 1','keep the ambulances full'),('TASK 2','keep the volunteer alive'),('TASK 3','there is no task 3'))): p.rect(36,122+i*184,1064,284+i*184,c='#132640',r=18); p.t(66,136+i*184,a,56,SANS,'#5cc8ff' if i<2 else '#ff5a66'); p.t(66,206+i*184,b,58,SANS,'#eef6ff')
    else: p.rect(480,330,640,372,o='#26323c',w=5,r=6); p.rect(640,342,650,360,c='#26323c'); p.rect(486,336,500,366,c='#a03038')
    return p
def laptop(on):
    m=metal('#868c95',.34,bump=.03); k=plastic('#17191d',.5); box(2.3,.10,1.55,m,r=.045,seg=4)
    for j in range(5):
        for i in range(13): box(.135,.03,.13,k,r=.012,seg=2,x=-.96+i*.16,y=.056,z=-.52+j*.155)
    box(.70,.012,.42,metal('#6f757e',.4),r=.02,y=.052,z=.50); cyl(.07,2.0,k,axis='x',y=.06,z=-.76)
    with at(0,.05,-.78,rx=-16): box(2.3,1.52,.07,m,r=.04,seg=4,y=.78); box(2.24,1.46,.012,k,r=.02,y=.78,z=.034); flatpic(sheet('scr_lap%d'%on,lambda:scr_lap(on)),2.10,1.336,y=.80,z=.043,glow=1.4 if on else 0.,rough=.30,coat=.12,bump=0)
thing('laptop',el=18,az=-20)(lambda:laptop(0)); thing('laptopOn',el=16,az=-16)(lambda:laptop(1))
@thing('radio',el=16,az=-24)
def radio():
    b=solid('#2a211c',.85,bump=.9,bs=16.,var=.5,dirt=.6); r=np.random.default_rng(4); box(2.2,1.25,.62,b,r=.12,seg=5); g=solid('#0c0a0a',.9,bump=.6,bs=30.); cyl(.46,.06,g,axis='z',x=-.56,y=-.02,z=.31); m=metal('#6a5a50',.5,wear=.6); torus(.47,.035,m,x=-.56,y=-.02,z=.33); [torus(.12+.10*i,.012,m,x=-.56,y=-.02,z=.345) for i in range(4)]
    def dial(): p=Pg(700,300,'#5a3a1c',seed=3,age=1.); [p.line([(40+i*44,60),(40+i*44,60+(110 if i%5==0 else 66))],'#ffcf7a',5) for i in range(15)]; [p.t(40+i*220,196,q,70,SANS,'#ffcf7a') for i,q in enumerate(('88','98','108'))]; p.line([(410,30),(410,270)],'#ff3a2a',9); return p
    flatpic(sheet('dial',dial),.92,.38,x=.48,y=.26,z=.316,glow=1.1,rough=.4); [cyl(.13,.12,m,axis='z',x=x,y=-.28,z=.34) for x in(.20,.76)]; tube([(.80,.60,-.1),(1.02,1.05,-.1),(.96,1.25,-.1),(1.22,1.62,-.1)],.022,metal('#b9b2a8',.35),smooth=False); [ball(.030+.02*r.random(),glow('#ff4a10',1.7),x=r.uniform(-1.02,1.02),y=r.choice([-.58,.58]),z=.28) for i in range(7)]; tube([(-.70,.60,0),(-.72,.86,0),(.30,.86,0),(.34,.60,0)],.045,g,smooth=False)
def txt_ticket():
    p=Pg(1400,680,'#f0d9a2',seed=63,age=.35); p.rect(26,26,1374,654,o='#a3202a',w=9,r=18); p.rect(26,26,1374,170,c='#a3202a',r=18); p.t(700,100,'CINEMA',120,ART,'#ffe9b8','mm',sp=30); p.t(330,290,'ROW 7',120,SANS,'#3a2420','mm'); p.t(330,480,'SEAT 1',150,SANS,'#a3202a','mm'); p.t(1070,290,'ROW 7',120,SANS,'#3a2420','mm'); p.t(1070,480,'SEAT 2',150,SANS,'#a3202a','mm'); p.line([(700,200),(700,640)],'#a3202a',4,.5); a=np.asarray(p.im).copy(); y,x=np.mgrid[0:680,0:1400]
    for i in range(9): a[...,3]=np.where((np.hypot(x-0,y-(40+i*75))<22)|(np.hypot(x-1400,y-(40+i*75))<22),0,a[...,3])
    p.im=Image.fromarray(a); return p
front('ticket',txt_ticket,2.3,1.117,seed=22,curl=.05,wr=.008,alpha=True)
@thing('notebook',el=24,az=-20,paper=True)
def notebook():
    def pg(): p=Pg(760,980,'#f4f2e6',seed=65,age=.3); [p.line([(0,130+i*66),(760,130+i*66)],'#6a9ac8',2,.5) for i in range(13)]; p.para(60,130,650,'It learned to sound worried.',110,ILKA,lead=1.2,c='#1f3f9a'); p.para(60,560,650,'I did not teach it that.',110,ILKA,lead=1.2,c='#c01c1c'); return p
    with at(rx=-16): box(1.72,2.2,.10,solid('#2b3f5a',.6,bump=.2),r=.03,z=-.10); box(1.64,2.1,.10,solid('#e4dcc6',.9,bump=.5,bs=160.),r=.015,z=-.02); page(sheet('nbook',pg),1.64,2.1,seed=23,curl=.02,wr=.006,corner=.10) if False else None
    with at(rx=-16):
        with at(0,0,.085): page(sheet('nbook',pg),1.64,2.08,seed=23,curl=.02,wr=.004,corner=.09)
        [torus(.115,.018,metal('#c9ced5',.25),x=-.72+i*.13,y=1.06,z=-.0,axis='x') for i in range(12)]
    with at(.70,-.70,.30,rz=-32,rx=-16): cyl(.05,1.15,solid('#e0b020',.4,coat=.5),seg=8); cyl(.05,.14,solid('#e8c79a',.7),r2=.008,y=.64,seg=8); cyl(.052,.10,metal('#c9ced5',.3),y=-.60)
@thing('mcard',el=18,az=-24)
def mcard():
    b=plastic('#1f3f86',.4); plate([(-.80,-1.05),(.80,-1.05),(.80,1.05),(-.42,1.05),(-.80,.67)],.16,b,b=.03); 
    def lab(): p=Pg(620,560,'#f2f4f6',clean=True); p.rect(0,0,620,150,c='#e0452a'); p.t(310,76,'MEMORY',104,SANS,'#ffffff','mm'); p.t(310,290,'412',200,SANS,'#1c2430','mm'); p.t(310,460,'pictures',84,SANS,'#1c2430','mm'); return p
    flatpic(sheet('mcard',lab),1.30,1.175,y=-.30,z=.083,rough=.35,coat=.4); g=gold(.2); [box(.10,.34,.02,g,r=.01,x=-.28+i*.17,y=.72,z=.082,seg=2) for i in range(6)]; box(.09,.24,.10,solid('#e9e4d8',.5),r=.02,x=-.80,y=.16)
def camera_(on):
    b=metal('#a9aeb6',.3); k=leather('#1a1719',60.,.55,.2)
    if not on:
        box(2.2,1.30,.62,b,r=.12,seg=5); box(2.22,.78,.60,k,r=.10,y=-.08,seg=4); box(.72,.34,.52,b,r=.10,y=.72,taper=.82); cyl(.56,.30,b,axis='z',z=.44,b=.03); cyl(.52,.34,plastic('#131418',.4),axis='z',z=.60,b=.03); [torus(.522,.012,metal('#6a6f78',.4),z=.50+i*.05) for i in range(5)]; cyl(.40,.04,solid('#0a0d18',.05,coat=1.),axis='z',z=.765); lathe([(.36,0),(.28,.05),(.15,.085),(0,.10)],solid('#152a5a',.03,coat=1.,spec=1.),axis='z',z=.77); cyl(.10,.09,b,x=.78,y=.69); cyl(.15,.12,b,x=-.80,y=.70); box(.30,.18,.05,solid('#e8eef2',.15,coat=1.),r=.03,x=.0,y=.74,z=.26); cyl(.045,.03,solid('#c01c1c',.3),axis='z',x=.80,y=.42,z=.31)
    else:
        def sc():
            p=Pg(900,640,'#07140c',clean=True); f=face('me').transpose(Image.ROTATE_90).resize((560,560)); f=tone(f,1.6,1.1,1.,'#a8ffb8'); p.paste(soft(f,.18),170,40); a=np.asarray(p.im).astype(np.float32).copy(); a[::4,:,:3]*=.72; p.im=Image.fromarray(a.astype(np.uint8)); p.d=ImageDraw.Draw(p.im); p.t(40,28,'NIGHT 412',74,SANS,'#d8ffe0',rough=0); p.oval(846,62,18,c='#ff3040'); p.t(40,560,'3:12',60,SANS,'#d8ffe0',rough=0); return p
        box(2.3,1.42,.50,b,r=.12,seg=5); box(2.32,.86,.48,k,r=.10,y=-.14,seg=4); box(.72,.30,.46,b,r=.10,y=.76,taper=.82); box(1.46,1.05,.03,plastic('#101114',.3),r=.04,x=-.26,y=-.04,z=.25); flatpic(sheet('camscr',sc),1.36,.967,x=-.26,y=-.04,z=.268,glow=1.6,rough=.2,coat=.5,bump=0); [cyl(.075,.05,b,axis='z',x=.82,y=.36-i*.24,z=.25) for i in range(2)]; cyl(.19,.05,b,axis='z',x=.82,y=-.32,z=.25); cyl(.10,.10,b,x=.80,y=.74)
    s=leather('#5a3420',50.,.55,.4,'#8a5a3a')
    for q in(-1,1): grid(lambda u,v:(q*(1.12+.30*np.sin(v*PI*.9)-.75*v**2*1.0),.42+.60*np.sin(v*PI*.62)*1.4*v+.72*v,-.10-.35*v+(u-.5)*.15),3,40,s,thick=.03) if False else tube([(q*1.12,.50,-.05),(q*1.36,.78,-.12),(q*1.18,1.18,-.25),(q*.60,1.36,-.32),(0,1.32,-.34)],.040,s)
thing('cam',el=16,az=-24)(lambda:camera_(0)); thing('camOn',el=10,az=-14)(lambda:camera_(1))
@thing('kcard',el=18,az=-24)
def kcard():
    def c():
        p=Pg(1000,640,'#26303c',clean=True); p.rect(0,0,1000,128,c='#e0a020'); p.t(40,28,'TECHNICIAN',74,SANS,'#1a1e24'); p.t(960,28,'LEVEL 3',74,SANS,'#1a1e24','ra'); p.rect(44,170,364,560,c='#7f8b98'); p.oval(204,320,72,90,c='#4c5866'); p.rect(94,430,314,560,c='#4c5866',r=50); r=np.random.default_rng(3); [p.line([(54+r.uniform(0,300),180+r.uniform(0,370)),(54+r.uniform(0,300),180+r.uniform(0,370))],'#f2f4f6',r.integers(4,11),.95,rough=.6) for i in range(34)]; [p.rect(410,190+i*76,410+w,222+i*76,c='#8c98a6',r=8) for i,w in enumerate((500,380,440))]; p.barcode(410,440,540,110,c='#e8edf2'); return p
    with at(rz=10): box(2.3,1.47,.05,plastic('#26303c',.3),r=.02); flatpic(sheet('kcard',c),2.24,1.43,z=.0265,rough=.28,coat=.8,bump=0); box(.42,.10,.07,solid('#0c0d10',.6),r=.03,y=.60)
@thing('redbox',el=24,az=-28)
def redbox():
    m=solid('#a3141c',.3,coat=.8,bump=.02,wear=.35,wc='#4a0c10'); box(2.0,1.55,1.5,m,r=.12,seg=5); box(2.02,.05,1.52,solid('#2a0608',.6),r=.01,y=.30); d=solid('#16171b',.5); box(1.10,.40,.05,d,r=.05,y=-.18,z=.75); box(.86,.055,.05,glow('#ff5a3c',9.),r=.01,y=-.12,z=.765); cyl(.04,.03,glow('#ff5a3c',9.),axis='z',x=.44,y=-.28,z=.775); [cyl(.07,.04,metal('#5a5f68',.4),axis='z',x=x,y=y,z=.75,seg=6) for x in(-.84,.84) for y in(-.60,.60)]; text('!',.5,solid('#ffd8c0',.5),'fjalla-one',x=-.74,y=-.18,z=.755)
def txt_alarm():
    p=Pg(1000,900,'#1c3f78',seed=67,age=.12,edge=.2); w='#e6f1ff'; [p.line([(i*50,0),(i*50,900)],w,1,.16) for i in range(20)]; [p.line([(0,i*50),(1000,i*50)],w,1,.16) for i in range(18)]; p.t(500,70,'ALARM PLAN',88,SANS,'#ffffff','mm',sp=6); p.line([(60,130),(940,130)],w,4)
    def mast(x,y,k,c): p.line([(x-34*k,y),(x,y-190*k),(x+34*k,y)],c,5); [p.line([(x-34*k*(1-t),y-190*k*t),(x+34*k*(1-t),y-190*k*t)],c,4) for t in(.25,.5,.75)]; p.oval(x,y-196*k,10,c='#ff6a5a'); [p.lay(lambda d,L,q=q:(d.arc((x-q,y-196*k-q,x+q,y-196*k+q),200,250,fill=hexc('#ff6a5a')+(255,),width=5),d.arc((x-q,y-196*k-q,x+q,y-196*k+q),290,340,fill=hexc('#ff6a5a')+(255,),width=5))) for q in(34,58)]
    for i,x in enumerate((150,390,630)): mast(x,470,1.,w); p.t(x,520,str(i+1),70,SANS,'#ffffff','mm'); p.line([(x-60,250),(x+60,500)],'#ff5a4a',14,.9); p.line([(x+60,250),(x-60,500)],'#ff5a4a',14,.9)
    p.line([(820,800),(836,360),(860,300),(884,360),(900,800),(820,800)],w,6); p.line([(860,300),(860,220)],w,5); [p.line([(828,y),(892,y)],w,3) for y in range(400,800,50)]; p.oval(860,520,118,340,o='#ffd23c',w=9); p.line([(150,600),(150,700),(740,700)],'#ffd23c',8); p.poly([(740,675),(790,700),(740,725)],'#ffd23c'); p.t(440,790,'only the tower',72,ILKA,'#ffffff','mm'); return p.folds(H=(.5,),V=(.5,),k=.2)
paper('alarm',txt_alarm,w=2.05,h=1.85,seed=24,folds=(.5,),vfolds=(.5,),back='#dfe6f0',curl=.05)
@thing('sign',el=10,az=-18)
def sign():
    def s():
        p=Pg(900,900,'#f0b818',seed=69,age=.5,edge=.6); p.rect(24,24,876,876,o='#17181c',w=22,r=40); p.poly([(450,70),(690,440),(210,440)],'#17181c'); p.poly([(450,130),(636,410),(264,410)],'#f0b818'); p.poly([(430,190),(470,190),(540,390),(360,390)],'#8a2be2'); p.oval(450,190,26,c='#17181c'); p.oval(450,330,18,c='#17181c'); p.rect(436,346,464,392,c='#17181c',r=8)
        p.t(450,520,'DO NOT STAND IN',98,SANS,'#17181c','mm'); p.t(450,630,'THE VIOLET LIGHT',98,SANS,'#6a1fb8','mm'); p.t(450,770,'It only wants you back.',70,MARK,'#b01820','mm',rot=3); return p
    with at(rz=-4): plate(rrect(2.1,2.1,.12),.05,metal('#8f8a80',.5,wear=0)); flatpic(sheet('sign',s),2.04,2.04,z=.0285,rough=.45,coat=.2,alpha=False); [screw(x,y,.04,.05) for x in(-.90,.90) for y in(-.90,.90)]
@thing('driver',el=18,az=-16)
def driver():
    with at(rz=48):
        h=solid('#f0b010',.22,coat=.8,sss=.25,wear=.0,var=.2); lathe([(0,-1.45),(.16,-1.45),(.24,-1.38),(.27,-1.22),(.25,-.98),(.28,-.75),(.28,-.40),(.22,-.22),(.16,-.12),(.16,-.02),(0,-.02)],h,fx=lambda a,i:1-.10*max(0,math.cos(8*a))**2*(3<=i<=6),smooth=30); [torus(.262,.022,solid('#17181c',.5),y=y,axis='y') for y in(-1.10,)]; m=metal('#cfd3d9',.2); cyl(.075,1.30,m,y=.62,seg=40); plate([(-.075,0),(.075,0),(.12,.18),(.105,.36),(-.105,.36),(-.12,.18)],.035,m,b=.01,y=1.24)
        r=np.random.default_rng(3)
def speaker(op):
    b=solid('#3a3e46',.55,bump=.25,bs=50.,wear=.7); k=solid('#0d0e11',.85); 
    def frontp():
        box(1.62,2.1,.08,b,r=.03,z=0); torus(.58,.055,metal('#8d9299',.3),y=-.30,z=.05); lathe([(.56,.02),(.30,-.10),(.18,-.13),(.17,-.06),(.10,-.02),(0,-.01)],solid('#1a1b1f',.6,bump=.1),axis='z',y=-.30,z=.045); torus(.24,.035,metal('#8d9299',.3),y=.62,z=.05); lathe([(.23,.0),(.08,-.03),(.06,.02),(0,.03)],solid('#1a1b1f',.4),axis='z',y=.62,z=.045); [screw(x,y,.05,.06) for x in(-.70,.70) for y in(-.94,.94)]
    if not op: box(1.62,2.1,.92,b,r=.06,z=-.46); frontp(); cyl(.035,.02,glow('#ff3040',8.),axis='z',x=.55,y=.62,z=.05)
    else:
        [box(.07,2.1,.92,b,r=.02,x=x,z=-.46) for x in(-.775,.775)]; [box(1.62,.07,.92,b,r=.02,y=y,z=-.46) for y in(-1.015,1.015)]; box(1.6,2.08,.05,k,r=.01,z=-.90)
        with at(-.81,0,.02,ry=-112): 
            with at(.81,0,0): frontp()
        def nt(): p=Pg(620,760,'#f6e58c',seed=6,age=.15); p.para(46,40,550,'Walk around the antenna in circles.',112,ILKA,lead=1.06,c='#23304e'); p.lay(lambda d,L:d.arc((180,540,440,720),20,330,fill=hexc('#c01c1c')+(255,),width=16),.6); p.poly([(420,560),(470,650),(380,640)],'#c01c1c'); return p
        with at(.08,.12,-.62,rz=-5): page(sheet('spknote',nt),1.08,1.32,curl=.05,wr=.01,seed=25)
        [tube([(x0,-.98,-.7),(x0+.1,-.75,-.4),(x1,-.72,-.3),(x1+.15,-.96,-.1)],.028,solid(c,.4)) for x0,x1,c in((-.5,-.1,'#c8202a'),(-.3,.2,'#e0b020'),(-.1,.4,'#2a6fd0'))]
thing('speaker',el=12,az=-26)(lambda:speaker(0)); thing('speakerOn',el=10,az=6)(lambda:speaker(1))
@thing('clock',el=8,az=-16)
def clock():
    def fc():
        p=Pg(900,900,'#f2ead4',seed=71,age=.45,edge=.2); c=450
        for i in range(60): a=i/60*TAU; q=380 if i%5 else 352; p.line([(c+q*math.sin(a),c-q*math.cos(a)),(c+400*math.sin(a),c-400*math.cos(a))],'#1c1a1e',5 if i%5 else 13)
        [p.t(c+292*math.sin(i/12*TAU),c-292*math.cos(i/12*TAU),str(i or 12),96,PLAY,'#1c1a1e','mm') for i in range(12)]; r=np.random.default_rng(5)
        for i in range(7): a=.9+i*.42; P=[(620,300)]; [P.append((P[-1][0]+math.cos(a+r.uniform(-.3,.3))*70,P[-1][1]+math.sin(a+r.uniform(-.3,.3))*70)) for _ in range(r.integers(3,8))]; p.line(P,'#7f8a90',3,.7)
        a=np.asarray(p.im).copy(); y,x=np.mgrid[0:900,0:900]; a[...,3]=np.where(np.hypot(x-c,y-c)<446,255,0); p.im=Image.fromarray(a); return p
    cyl(1.06,.24,wood('#4a2a18','#24130b',1.,.35),axis='z',z=-.10,b=.05); torus(1.05,.10,brass(.25),z=.04); flatpic(sheet('clockface',fc),2.0,2.0,z=.032,rough=.5,alpha=True); k=solid('#121014',.35,metal=.6)
    for ang,L,w in((3.2/12*360,.50,.075),(12/60*360,.78,.05)):
        with at(z=.075,rz=-ang): plate([(-w,-.12),(w,-.12),(w*.7,L-.10),(0,L),(-w*.7,L-.10)],.025,k,b=.005)
    cyl(.07,.06,brass(.25),axis='z',z=.09)

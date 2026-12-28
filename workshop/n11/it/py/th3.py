from th2 import *; T={}
def thing(name,el=18,az=-26,paper=False,**k):
    def w(f): T[name]=(f,dict(el=el,az=az),paper,k); return f
    return w
def front(name,f,w=1.56,h=2.13,el=8,az=0,**k):
    kk={q:k.pop(q) for q in('amb','key','rim') if q in k}; T[name]=(lambda:page(sheet(name,f),w,h,**k),dict(el=el,az=az),True,kk)
def paper(name,f,**k): front(name,f,**{'el':12,'az':-16,**k})
from cut import cutout
# ---- night 6
def musicbox(c,inn,tx,x=0,z=0,ry=0):
    with at(x,0,z,ry=ry):
        m=solid(c,.22,coat=1.,var=.08); g=gold(.2); v=velvet(inn); [box(1.7,.62,.07,m,r=.02,z=q) for q in(-.565,.565)]; [box(.07,.60,1.08,m,r=.004,x=q) for q in(-.812,.812)]; box(1.62,.08,1.12,m,r=.01,y=-.27); box(1.56,.04,1.06,v,r=.01,y=.02); box(1.78,.07,1.28,g,r=.02,y=-.33); tube([(a,.32,b) for a,b in rrect(1.70,1.20,.03)],.022,g,closed=True,smooth=False)
        cyl(.15,.86,g,axis='x',x=-.12,y=.16,z=.16); r=np.random.default_rng(3); [ball(.014,g,x=-.12+r.uniform(-.4,.4),y=.16+.15*math.cos(a),z=.16+.15*math.sin(a)) for a in r.uniform(-1.2,1.6,26)]; [box(.05,.02,.34,metal('#cfd4da',.2),r=.004,x=-.52+i*.066,y=.20,z=-.18,seg=1) for i in range(13)]; cyl(.10,.03,g,x=.52,y=.05,z=-.05); 
        with at(.52,.10,-.05): lathe([(0,0),(.05,.0),(.03,.10),(.13,.13),(.10,.26),(.05,.36),(.06,.44),(.0,.50)],solid('#f6e9ee' if tx=='A' else '#e2ecf8',.4),seg=40); ball(.055,solid('#e8bfa4',.5),y=.52); tube([(-.04,.38,0),(-.16,.50,.02),(-.06,.66,0)],.016,solid('#e8bfa4',.5)); tube([(.04,.38,0),(.16,.50,.02),(.06,.66,0)],.016,solid('#e8bfa4',.5))
        with at(0,.31,-.60,rx=-66): box(1.7,.07,1.2,m,r=.02,z=.60,y=.035); box(1.52,.02,1.02,v,r=.01,z=.60,y=-.005); tube([(a,.075,b+.60) for a,b in rrect(1.5,1.0,.06)],.014,g,closed=True,smooth=False)
        with at(.86,.02,.1): cyl(.03,.16,g,axis='x',x=.05); tube([(.13,0,0),(.13,.22,0)],.026,g,smooth=False); ball(.05,solid('#f2ede0',.3,coat=.6),x=.17,y=.24)
        text(tx,.42,g,'playfair-display-sc',d=.012,x=0,y=.0,z=.606); [tube([(s*.22,.0,.606),(s*.42,.09,.606),(s*.60,-.02,.606),(s*.70,.08,.606)],.010,g) for s in(-1,1)]
thing('mbox1',el=26,az=-26)(lambda:musicbox('#8f1420','#e9b9b0','A')); thing('mbox2',el=26,az=-26)(lambda:musicbox('#dfe6ee','#3a4f8a','M'))
@thing('mbox',el=24,az=-6)
def mbox(): musicbox('#8f1420','#e9b9b0','A',-1.02,0,14); musicbox('#dfe6ee','#3a4f8a','M',1.02,0,-14)
def txt_hbill():
    p=Pg(760,1040,'#eef0ee',seed=73,age=.3); p.rect(0,0,760,130,c='#1f7f8c'); p.t(60,34,'CITY HOSPITAL',64,SANS,'#ffffff'); p.rect(640,60,712,80,c='#ffffff'); p.rect(666,34,686,106,c='#ffffff'); p.t(60,170,'BILL',96,SANS,'#22242a'); y=310
    for a,b in(('Patients','2'),('Beds','1')): p.t(70,y,a,72,TYPE,'#22242a'); p.t(690,y-18,b,104,SANS,'#a3202a','ra'); y+=124; p.line([(60,y-8),(700,y-8)],w=2,al=.5)
    p.t(70,y+24,'(sisters)',62,TYPE,'#4a5058'); p.para(70,y+140,640,'They refuse to be separated.',76,ILKA,lead=1.1,c='#1f3f9a'); return p
paper('hbill',txt_hbill,seed=26)
def txt_concert():
    p=Pg(900,1240,'#7a1522',seed=75,age=.5,edge=.5); r=np.random.default_rng(1)
    for i in range(28): a=i/28*TAU; b=a+TAU/56; p.poly([(450,600),(450+1400*math.cos(a),600+1400*math.sin(a)),(450+1400*math.cos(b),600+1400*math.sin(b))],'#a3202a',.8)
    p.oval(450,560,350,c='#e8c06a',al=.95); p.oval(450,560,322,c='#f3dfae'); 
    for n,x,co,fl in(('ada',58,'#c3182a',0),('mira',442,'#f4f1ea',1)):
        c=cutout(n).resize((400,400),Image.LANCZOS); c=c.transpose(Image.FLIP_LEFT_RIGHT) if fl else c; a=np.asarray(c).astype(np.float32).copy(); a[...,:3]=np.clip((a[...,:3]/255)**.78*1.18,0,1)*255; yy,xx=np.mgrid[0:400,0:400]; dr=(yy>318+.0009*(xx-200)**2)*1.; lum_=a[...,:3].mean(-1)/255; C=np.array(hexc(co)); a[...,:3]=np.where((dr>0)[...,None],C*(.55+.9*np.clip(lum_,0,.6))[...,None],a[...,:3]); p.paste(Image.fromarray(a.clip(0,255).astype(np.uint8),'RGBA'),x,372)
    p.rect(0,768,900,1240,c='#1c1016'); p.rect(0,768,900,782,c='#e8c06a'); p.t(218,880,'ADA',180,ART,'#ff5a5a','mm'); p.t(670,880,'MIRA',150,ART,'#ffffff','mm'); p.t(424,884,'&',90,ART,'#e8c06a','mm'); p.t(450,1040,'THE SINGING SISTERS',88,SANS,'#e8c06a','mm',sp=4); p.t(450,1150,'one night only',72,ART,'#f3dfae','mm'); p.t(450,130,'CONCERT',170,ART,'#f6d98a','mm',sp=8); return p.folds(H=(.5,),k=.12)
front('concert',txt_concert,1.62,2.232,seed=27,folds=(.5,),back='#cbb9a0')
@thing('ribbon',el=16,az=-10)
def ribbon():
    m=cloth('#b00f22',260.,.45,.18,.10,.05); w=.42
    def strip(P,wd=.42,tw=0.): # band along a path; its width stands roughly on z
        P=np.array(spline(P,16)); n=len(P); D=np.gradient(P,axis=0); D/=np.linalg.norm(D,axis=1,keepdims=True); U=np.array([0,0,1.]); 
        def f(u,v): i=np.clip((u*(n-1)).round().astype(int),0,n-1); t=u; a=tw*t; N=np.cross(D[i],U); N/=np.maximum(np.linalg.norm(N,axis=-1,keepdims=True),1e-6); W=U*np.cos(a)[...,None]+N*np.sin(a)[...,None]; q=P[i]+W*((v-.5)*wd)[...,None]+N*(.018*np.sin(v*PI*3+t*9))[...,None]; return q[...,0],q[...,1],q[...,2]
        grid(f,n-1,8,m,thick=.02)
    for s in(-1,1): strip([(0,.0,.0),(s*.45,.42,.05),(s*1.02,.52,.0),(s*1.18,.12,-.02),(s*.80,-.22,.02),(s*.30,-.12,.06),(0,.0,.05)],.52); strip([(0,0,.02),(s*.30,-.42,.08),(s*.42,-.86,.0),(s*.74,-1.28,.08)],.46,tw=s*.9)
    with at(0,.0,.05): ball(.24,m,k=(1.,.9,.9))
BT=('When Ada drinks,','I get strong.','When I drink, she','gets strong.','','We are one hunger','with two mouths.','','Mira')
def txt_burn(k):
    p=Pg(860,1000,'#e6d5b0',seed=77,age=.6); y=130
    for l in BT: p.t(90,y,l,84,HAND,'#2a1c30',rough=.35); y+=92
    if k==0: p.tear('t',.975,.020,5,.05).tear('b',.955,.034,9,.06).tear('r',.975,.020,3,.05).tear('l',.980,.016,8,.04)
    if k==1: p.tear('t',.975,.020,5,.05).tear('b',.955,.034,9,.06).tear('r',.60,.045,13,.06).tear('l',.980,.016,8,.04)
    if k==2: p.tear('t',.975,.020,5,.05).tear('b',.955,.034,9,.06).tear('r',.975,.020,3,.05).tear('l',.66,.045,17,.06)
    return p
for q,n in((1,'burn1'),(2,'burn2'),(0,'burn')): paper(n,lambda q=q:txt_burn(q),w=1.8,h=2.09,seed=28+q,alpha=True,curl=.14,wr=.02,az=-10)
@thing('keyT',el=16,az=-14)
def keyT():
    with at(rz=34): m=metal('#e9c9c4',.18); key(m,'heart',L=1.0,bits=((-.70,.28),(-.92,.28)),r=.07); plate(heart(.20,0,.50),.06,solid('#c0142a',.15,coat=1.),b=.025)
def hearthasp(z,m): plate(heart(.20),.05,m,b=.015,y=.02,z=z); cyl(.035,.02,iron(),axis='z',y=.05,z=z+.03); box(.025,.09,.015,iron(),r=.004,y=-.01,z=z+.03)
@thing('jewel',el=26,az=-28)
def jewel():
    v=velvet('#a01226'); s=silver(.18); box(2.1,.80,1.45,v,r=.10,seg=5,y=-.25); box(2.14,.34,1.49,v,r=.15,seg=6,y=.34); box(2.12,.035,1.47,s,r=.01,y=.165); [box(.24,.24,.24,s,r=.06,seg=4,x=x*.96,y=y,z=z*.63) for x in(-1,1) for z in(-1,1) for y in(-.55,.40)]; hearthasp(.77,s); [ball(.10,s,x=x*.88,y=-.70,z=z*.58) for x in(-1,1) for z in(-1,1)]; plate(heart(.30),.03,s,b=.01) if False else None
    with at(0,.515,0,rx=-90): tube([(a,b,0) for a,b in heart(.34,n=48)],.022,s,closed=True,smooth=False)
@thing('rings',el=34,az=-20)
def rings():
    v=velvet('#a01226'); ball(1.05,v,y=-.42,k=(1.18,.42,1.18)); s=silver(.12)
    with at(-.26,.20,.12,rx=-62,ry=0,rz=0): torus(.42,.075,s); torus(.42,.02,metal('#e9c56a',.2),z=.075)
    with at(.30,.27,.0,rx=-38,ry=26): torus(.42,.075,s); 
    with at(.30,.27,.0,rx=-38,ry=26): plate(circle(.10,0,.47,24),.10,solid('#c0142a',.08,coat=1.),b=.04)
@thing('bird',el=20,az=-18,paper=True)
def bird():
    m=solid('#f4efe2',.8,bump=.08,bs=60.,var=.03,dirt=.45); m2=solid('#ded6c2',.8,bump=.08,bs=60.,var=.03)
    def tri(P,F,mm=m): o=put(raw(P,F),mm,smooth=0); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.014
    tri([(-.46,-.02,0),(.46,-.02,0),(0,-.50,.30),(0,-.50,-.30),(0,.24,.0)],[(0,2,4),(2,1,4),(1,3,4),(3,0,4)],m2) # body
    for s in(1,-1): tri([(-.42,.02,s*.05),(.34,.02,s*.05),(.02,.52,s*1.12),(-.05,.12,s*.10)],[(0,1,3),(1,2,3),(2,0,3)] if s>0 else [(1,0,3),(2,1,3),(0,2,3)])
    tri([(.30,-.14,.09),(.30,-.14,-.09),(.44,.05,0),(1.02,.86,0),(.24,.06,0)],[(0,2,3),(2,1,3),(1,4,3),(4,0,3)]); tri([(1.02,.86,0),(.93,.72,.045),(.93,.72,-.045),(1.26,.62,0)],[(0,1,3),(2,0,3),(1,2,3)],m2); tri([(-.30,-.14,.09),(-.30,-.14,-.09),(-.42,.05,0),(-1.10,.80,0),(-.24,.06,0)],[(2,0,3),(1,2,3),(4,1,3),(0,4,3)])
    def wr(): p=Pg(900,300,'#f4efe2',clean=True); a=np.asarray(p.im).copy(); a[...,3]=0; p.im=Image.fromarray(a); L=Image.new('RGBA',(900,300),(0,0,0,0)); d=ImageDraw.Draw(L); fo=font(ILKA,92); d.text((450,90),'I do not want to bite',font=fo,fill=(40,48,90,255),anchor='mm'); d.text((450,200),'anybody any more. M.',font=fo,fill=(40,48,90,255),anchor='mm'); p.im=L; return p
    im=sheet('birdtext',wr); A,B,C=np.array([-.34,.10,.23]),np.array([.30,.10,.23]),np.array([.02,.52,1.12]); grid(lambda u,v:tuple(A[i]*(1-u)*(1-v*.62)+B[i]*u*(1-v*.62)+(A[i]+B[i])/2*0+((A[i]*(1-u)+B[i]*u)*0+C[i]*v*.62)+(.02 if i==1 else 0) for i in range(3)),4,4,pmat(im,rough=.8,alpha=True,back=None),smooth=0)
@thing('record',el=30,az=-20)
def record():
    def lab():
        p=Pg(700,700,'#b8182a',seed=5,age=.2); p.t(350,150,'ADA & MIRA',88,ART,'#ffe2b0','mm'); p.t(350,560,'the last song',72,ART,'#ffe2b0','mm'); p.oval(350,350,300,o='#ffe2b0',w=6); a=np.asarray(p.im).copy(); y,x=np.mgrid[0:700,0:700]; a[...,3]=np.where((np.hypot(x-350,y-350)<346)&(np.hypot(x-350,y-350)>22),255,0); p.im=Image.fromarray(a); return p
    @cached
    def vinyl():
        g=G('vinyl'); p=g.pos(); w=g.wave(p,9.,0,0,typ='RINGS'); next(n for n in g.t.nodes if n.type=='TEX_WAVE').rings_direction='Z'; return g.out(g.pbr(base=(.012,.011,.014),rough=g.map(w,0,1,.18,.34),coat=.5,coatrough=.2,normal=g.bump(w,.25,.01)))
    with at(rx=-30):
        with at(.0,.05,.05): cyl(1.05,.035,vinyl(),axis='z',b=.012); flatpic(sheet('reclabel',lab),.74,.74,z=.0195,rough=.5,alpha=True); torus(1.04,.012,solid('#1a191c',.3),z=.0)
        def slv(): p=Pg(900,900,'#26305a',seed=6,age=.5); p.paste(Image.open(IMG+'concert.png').crop((0,250,900,980)).resize((900,730)),0,85) if os.path.exists(IMG+'concert.png') else 0; return p
        with at(-.34,-.20,-.12,rz=9): box(2.02,2.02,.05,solid('#dccfae',.8),r=.01); flatpic(sheet('sleeve',slv),2.0,2.0,z=.027,rough=.6)
def gramophone(on):
    w=wood('#6a3a1e','#33190c',1.,.3,.7); g=gold(.2); box(1.7,.50,1.5,w,r=.05,y=-.80); box(1.86,.10,1.66,w,r=.04,y=-1.07); box(1.78,.07,1.58,w,r=.03,y=-.53); cyl(.62,.07,metal('#3a3c42',.4),x=.12,y=-.46,z=.15); cyl(.60,.025,velvet('#5a1420'),x=.12,y=-.415,z=.15); cyl(.03,.10,g,x=.12,y=-.36,z=.15)
    if on:
        g1=G('vinyl2'); q=g1.pos(); wv=g1.wave(q,14.,0,0,typ='RINGS'); next(n for n in g1.t.nodes if n.type=='TEX_WAVE').rings_direction='Y'; vm=g1.out(g1.pbr(base=(.012,.011,.014),rough=.24,coat=.5,normal=g1.bump(wv,.25,.01))); cyl(.58,.025,vm,x=.12,y=-.385,z=.15,b=.008); cyl(.19,.004,solid('#c3182a',.5),x=.12,y=-.370,z=.15,b=.001)
    # horn: a flower of brass
    pet=lambda a,i:1+.055*max(0,(i-7)/6)*math.cos(8*a)
    with at(-.30,.40,-.35,rx=38,ry=22): lathe([(.05,-.62),(.06,-.40),(.08,-.16),(.12,.06),(.17,.24),(.24,.42),(.34,.58),(.48,.72),(.64,.82),(.80,.88),(.93,.90),(.98,.89)],g,fx=pet,smooth=70,cap=False); lathe([(.045,-.60),(.10,.05),(.22,.41),(.46,.70),(.78,.865),(.965,.885)],solid('#a3301f',.35,metal=.7),fx=pet,smooth=70,cap=False)
    tube([(-.62,-.14,-.62),(-.74,-.34,-.62),(-.62,-.50,-.50),(-.30,-.40,-.42),(-.02,-.26,-.30)] if False else [(-.50,-.06,-.72),(-.62,-.40,-.70),(-.62,-.50,-.62)],.055,g); tube([(-.62,-.50,-.62),(-.62,-.24,-.50),(-.40,-.20,-.10),(-.08,-.26,.10)],.045,g); cyl(.13,.07,g,axis='x',x=-.05,y=-.30,z=.12); tube([(-.05,-.30,.13),(.02,-.36,.18)],.02,g,smooth=False)
    with at(.86,-.80,.1): cyl(.03,.24,g,axis='x',x=.10); tube([(.22,0,0),(.22,-.24,0)],.03,g,smooth=False); cyl(.05,.18,w,axis='x',x=.30,y=-.24)
    if on:
        for x,y,z,k in((.55,.95,.9,1.),(1.05,.45,.8,.8),(.95,1.25,.4,.65)):
            with at(x,y,z,rz=-10,k=k): m=glow('#ffd070',3.); lathe([(0,-.05),(.09,-.035),(.12,0),(.09,.035),(0,.05)],m,axis='z'); tube([(.105,0,0),(.105,.44,0)],.018,m,smooth=False); tube([(.105,.44,0),(.22,.34,0),(.24,.20,0)],.022,m)
thing('gram',el=20,az=-24)(lambda:gramophone(0)); thing('gramOn',el=20,az=-24)(lambda:gramophone(1))
def txt_contract():
    p=Pg(1040,1040,'#eddcb6',seed=79,age=.55); p.t(520,100,'CONTRACT',130,FRAK,'#2a1c1c','mm'); p.line([(80,180),(960,180)],'#8a1c1c',5); L=('The voice','gives us','this street.','We give it'); R=('everybody','who asks','questions.','')
    for i,l in enumerate(L): p.t(90,220+i*112,l,86,HAND,'#2a1c30',rough=.3)
    for i,l in enumerate(R): p.t(590,220+i*112,l,86,HAND,'#2a1c30',rough=.3)
    p.line([(90,900),(420,900)],'#2a1c1c',3,.6); p.line([(620,900),(950,900)],'#2a1c1c',3,.6); p.t(110,780,'Ada',120,HAND,'#8f1424',rot=5); p.t(640,780,'Mira',120,HAND,'#8f1424',rot=4)
    return p.folds(H=(.5,))
def waxseal(x,y,z,r,c,tx=None,m=None):
    q=np.random.default_rng(int(r*100)); ph=q.uniform(0,TAU,3); w=m or solid(c,.28,coat=.7,var=.15,bump=.05,bs=12.); lathe([(0,0),(r*1.02,0),(r*1.10,.03),(r*1.04,.08),(r*.86,.085),(r*.80,.055),(0,.05)],w,axis='z',x=x,y=y,z=z,fx=lambda a,i:1+.045*math.sin(3*a+ph[0])+.035*math.sin(5*a+ph[1]),smooth=60)
    if tx: text(tx,r*1.05,w,'cinzel',d=.03,b=.004,x=x,y=y,z=z+.06)['noink']=0
@thing('contract',el=8,az=0,paper=True)
def contract(): page(sheet('contract',txt_contract),2.0,2.0,seed=32,curl=.04,folds=(.5,)); waxseal(.0,-.66,.03,.17,'#a01226','V')
def txt_mirror():
    p=Pg(700,900,'#0c1430',clean=True); y,x=np.mgrid[0:900,0:700]; t=(y/900)[...,None]; a=np.array([.10,.13,.32])*(1-t)+np.array([.42,.30,.44])*t; m=np.hypot(x-490,y-180); a=a+np.exp(-(m/70)**4)[...,None]*np.array([.75,.62,.50])+np.exp(-(m/170)**2)[...,None]*np.array([.22,.12,.14]); p.im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).convert('RGBA'); p.d=ImageDraw.Draw(p.im); k='#0a0c18'
    p.poly([(0,300),(230,300),(230,900),(0,900)],k); p.poly([(420,360),(700,360),(700,900),(420,900)],k); p.poly([(230,520),(420,520),(420,900),(230,900)],'#141a34'); p.poly([(260,900),(310,640),(340,640),(400,900)],'#3a3550'); [p.rect(30+i*66,350+j*92,66+i*66,402+j*92,c='#ffcf70' if (i,j)in((1,2),) else '#1a2140') for i in range(3) for j in range(6)]; [p.rect(450+i*78,410+j*92,490+i*78,462+j*92,c='#1a2140') for i in range(3) for j in range(5)]
    for x0,c in((500,'#c3182a'),(590,'#eef0f6')): p.poly([(x0-24,362),(x0-14,290),(x0+14,290),(x0+24,362)],c); p.oval(x0,272,15,18,c='#120c14'); p.poly([(x0-17,268),(x0+17,268),(x0+21,318),(x0-21,318)],'#120c14'); p.oval(x0,276,9,12,c='#e8d5cc')
    a=np.asarray(p.im).copy(); a[...,3]=np.where(((x-350)/346)**2+((y-450)/446)**2<1,255,0); p.im=Image.fromarray(a); return p
@thing('mirror',el=14,az=-18)
def mirror():
    with at(rz=-24):
        s=silver(.2); lathe([(0,-.04),(.98,-.04),(1.0,0),(.98,.03),(.90,.02),(0,.02)],s,axis='z',y=.62,fx=lambda a,i:.80+.20*math.cos(a)**2*0+.0) if False else None
        O=lambda r,z:[(r*.72*math.cos(a),.62+r*.92*math.sin(a),z) for a in np.linspace(0,TAU,72,endpoint=False)]; plate([(q[0],q[1]) for q in O(1.02,0)],.07,s,b=.03); tube(O(1.03,.03),.055,s,closed=True,smooth=False); tube(O(.92,.05),.018,s,closed=True,smooth=False); [ball(.05,s,x=1.03*.72*math.cos(a),y=.62+1.03*.92*math.sin(a),z=.05) for a in np.linspace(0,TAU,24,endpoint=False)]
        flatpic(sheet('mirror',txt_mirror),1.26,1.62,y=.62,z=.045,rough=.05,coat=1.,alpha=True,glow=.55); lathe([(0,-1.62),(.10,-1.60),(.15,-1.50),(.10,-1.40),(.07,-1.20),(.10,-.85),(.12,-.62),(.07,-.44),(.12,-.36),(.10,-.26)],s,seg=48); [tube([(x*.05,-.36,.02),(x*.26,-.30,.03),(x*.34,-.16,.03)],.03,s) for x in(-1,1)]; ball(.07,solid('#c0142a',.08,coat=1.),y=-.36,z=.11)
# ---- night 7
def testtube(x=0,y=0,z=0,rz=0,k=1.,lab=True):
    with at(x,y,z,rz=rz,k=k):
        lathe([(0,-1.18),(.16,-1.14),(.27,-1.02),(.30,-.86),(.30,.34),(0,.34)],solid('#a80f1c',.12,coat=1.,spec=.8,var=.15,dirt=0.,emit='#5a0008',es=.25)); lathe([(0,-1.24),(.18,-1.20),(.31,-1.06),(.345,-.88),(.345,.92)],clear(.30,.03,dust=.05)); cyl(.40,.34,plastic('#c0202c',.35),y=1.02,b=.05); [box(.02,.26,.02,plastic('#a01822',.4),r=.005,x=.40*math.sin(a),y=1.02,z=.40*math.cos(a)) for a in np.arange(20)/20*TAU]
        def lb(): p=Pg(620,560,'#f6f6f2',seed=3,clean=True); p.rect(0,0,620,96,c='#c0202c'); p.t(310,50,'FRESH',84,SANS,'#ffffff','mm'); p.t(310,220,'VOLUNTEER',112,SANS,'#1c2430','mm'); p.t(310,400,'1',230,SANS,'#c0202c','mm'); return p
        a=.95; grid(lambda u,v:(.352*np.sin((u-.5)*2*a),-.42+(v-.5)*.62,.352*np.cos((u-.5)*2*a)),24,2,pmat(sheet('tubelabel',lb),rough=.5,back=None)) if lab else None
@thing('tube',el=12,az=-16)
def tube_(): testtube(rz=-14)
def cells():
    p=Pg(700,700,'#ffd9cf',clean=True); r=np.random.default_rng(9); a=np.ones((700,700,3))*np.array([1.,.86,.82]); y,x=np.mgrid[0:700,0:700]
    for i in range(46):
        cx,cy,R=r.uniform(20,680),r.uniform(20,680),r.uniform(46,66); d=np.hypot((x-cx)*r.uniform(.9,1.1),y-cy)/R; red=np.hypot(cx-350,cy-350)<r.uniform(230,330); C=np.array([.86,.10,.12]) if red else np.array([.52,.50,.54]); s=np.clip((1-d)/.10,0,1)[...,None]; sh=(.62+.55*np.clip(d,0,1)**2)[...,None]; a=a*(1-s)+np.clip(C*sh+(.10 if red else .06),0,1)*s
    a=np.dstack([a,np.where(np.hypot(x-350,y-350)<346,1,0)]); p.im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8),'RGBA'); return p
def microscope(on):
    b=solid('#e8ebee',.35,coat=.5,var=.03); k=solid('#17181c',.42,coat=.3); s=metal('#cdd2d8',.2); plate([(-.62,-.85),(.62,-.85),(.52,.30),(.30,.55),(-.30,.55),(-.52,.30)],.18,k,b=.05) if False else None
    with at(0,-1.05,0): box(1.15,.18,1.5,k,r=.07,seg=5); box(.42,.10,.42,k,r=.05,y=.12,z=.30); cyl(.15,.05,glow('#fff1c8',10.) if on else solid('#6a7076',.1,coat=1.),y=.19,z=.30)
    tube([(0,-.95,-.50),(0,-.40,-.66),(0,.25,-.52),(0,.62,-.16)],.155,b,rad=[1.15,1.,.95,.95]); box(.95,.075,.86,k,r=.03,y=-.42,z=.22); box(.72,.02,.24,clear(.3,.02),r=.005,y=-.372,z=.28); cyl(.20,.12,s,axis='x',x=.24,y=-.62,z=-.52); cyl(.20,.12,s,axis='x',x=-.24,y=-.62,z=-.52)
    with at(0,.55,.02,rx=-24): cyl(.20,.95,b,y=.18); cyl(.155,.34,k,y=.80); cyl(.19,.08,k,y=.98); cyl(.27,.10,s,y=-.34); [cyl(.075,.24,s if i else gold(.2),r2=.10,x=x,y=-.50,z=z) for i,(x,z) in enumerate(((0,.05),(.15,-.10),(-.15,-.10)))]
    if on: cyl(.11,.02,solid('#c01020',.15,coat=1.),y=-.355,z=.28); m=pmat(sheet('cells',cells),glow=1.5,alpha=True,rough=.4); 
    if on:
        with at(1.0,.62,.45,ry=-10): flatpic(sheet('cells',cells),1.25,1.25,glow=1.35,alpha=True,rough=.4,bump=0); torus(.64,.045,s)
thing('micro',el=14,az=-34)(lambda:microscope(0)); thing('microOn',el=12,az=-16)(lambda:microscope(1))
def txt_test(n):
    p=Pg(760,1040,'#eef1ef',seed=81+n,age=.3); p.rect(0,0,760,120,c='#1f7f8c'); p.t(50,28,'TEST %d'%n,66,SANS,'#ffffff'); r=np.random.default_rng(n)
    if n==1: p.t(50,150,'FRESH BLOOD',84,SANS,'#a3202a'); p.line([(50,340)]+[(50+i*20,340-(0 if i%8 not in(3,4,5) else (110,-70,60)[i%8-3])) for i in range(1,34)],'#1f9a4c',7); p.para(50,470,660,'He opened his eyes and asked for breakfast.',84,TYPE,lead=1.12,c='#22242a'); p.stamp(570,900,104,'GOOD','','#1f8a3c',-12,.8)
    else: p.t(50,150,'OLD BLOOD',84,SANS,'#3a2a4a'); p.line([(50,340)]+[(50+i*20,340+r.uniform(-26,26)*(i<16)) for i in range(1,34)],'#a3202a',7); p.para(50,470,660,'The same patient',84,TYPE,lead=1.12,c='#22242a'); p.lay(lambda d,L:[d.line([(120+i*60,560),(60+i*66,900)],fill=(120,14,24,255),width=16) for i in range(4)],3,.75,.8); a=np.asarray(p.im).copy(); y,x=np.mgrid[0:1040,0:760]; q=np.abs(((x/95)%1)-.5)*2; e=770+130*q+40*np.sin(x/170); a[...,3]=np.where(y>e,0,a[...,3]); p.im=Image.fromarray(a)
    return p
paper('test1',lambda:txt_test(1),seed=36); paper('test2',lambda:txt_test(2),seed=37,alpha=True)
def strapband(k=1.): # a watch strap around an oval
    l=leather('#5a2f1a',34.,.5,.5,'#a06a3a'); R=.92; f=lambda a0,a1:(lambda u,v:(R*np.sin(a0+(a1-a0)*u),(v-.5)*.46,R*.80*np.cos(a0+(a1-a0)*u))); return l,f
def wface(alive):
    p=Pg(600,600,'#f3ecd8',seed=4,age=.3,edge=.2); [p.line([(300+(214 if i%3 else 190)*math.sin(i/12*TAU),300-(214 if i%3 else 190)*math.cos(i/12*TAU)),(300+250*math.sin(i/12*TAU),300-250*math.cos(i/12*TAU))],'#22242a',11 if i%3 else 18) for i in range(12)]; r=np.random.default_rng(2)
    for i in range(8): a=i*.8; P=[(390,220)]; [P.append((P[-1][0]+math.cos(a+r.uniform(-.3,.3))*52,P[-1][1]+math.sin(a+r.uniform(-.3,.3))*52)) for _ in range(r.integers(3,8))]; p.line(P,'#6f7a80',3,.8)
    [p.line([(300,300),(300+q*math.sin(t),300-q*math.cos(t))],'#17181c',w) for q,t,w in((130,3.2/12*TAU,20),(205,12/60*TAU,13))]; p.oval(300,300,18,c='#17181c'); a=np.asarray(p.im).copy(); y,x=np.mgrid[0:600,0:600]; a[...,3]=np.where(np.hypot(x-300,y-300)<297,255,0); p.im=Image.fromarray(a); return p
def watchcase(x=0,y=0,z=0): 
    s=gold(.22)
    with at(x,y,z): cyl(.60,.17,s,axis='z',b=.05); torus(.56,.05,s,z=.09); flatpic(sheet('wface',lambda:wface(1)),1.06,1.06,z=.090,rough=.35,coat=.8,alpha=True); cyl(.07,.10,s,axis='x',x=.66,seg=20); [tube([(sx*.24,sy*.55,-.02),(sx*.24,sy*.72,-.06)],.05,s,smooth=False) for sx in(-1,1) for sy in(-1,1)]
@thing('watch',el=30,az=-20)
def watch():
    with at(rx=-34): watchcase()
def strapv(l,both=True,tx=True): # strap lying: two parts, up and down
    w=.44
    for s in((1,-1) if both else (1,)):
        P=spline([(0,s*.62,-.05),(0,s*1.0,.02),(0,s*1.45,-.02),(0,s*1.95,-.10)],14); n=len(P); P=np.array(P); grid(lambda u,v:((u-.5)*w*(1-.12*v),np.interp(v,np.linspace(0,1,n),P[:,1]),np.interp(v,np.linspace(0,1,n),P[:,2])),4,40,l,thick=.06)
@thing('strap',el=34,az=-22)
def strap():
    with at(rx=-34,rz=62):
        l=leather('#6a3a20',34.,.5,.5,'#a06a3a'); s=gold(.22); w=.52; grid(lambda u,v:((u-.5)*w,-1.35+v*2.7,.10*np.sin(v*PI*1.5)+.02),6,60,l,thick=.07); [cyl(.035,.02,solid('#17100c',.9),axis='z',y=.55+i*.16,z=.145-.03*i,seg=20) for i in range(4)]; [tube([(x*.22,-1.25+.02*0,.05),(x*.22,1.25,-.02)],.008,solid('#e0c89a',.7)) for x in(-1,1)] if False else None
        tube([(a,b-1.42,.05) for a,b in rrect(.78,.42,.08)],.045,s,closed=True,smooth=False); tube([(0,-1.60,.08),(0,-1.18,.12)],.03,s,smooth=False)
        with at(0,-.45,.13,rz=-90): text('FOR EMIL',.24,solid('#22100a',.8),'cinzel',d=.012)
@thing('watchOn',el=30,az=-18)
def watchOn():
    with at(rx=-34,rz=14): watchcase(); l=leather('#6a3a20',34.,.5,.5,'#a06a3a'); strapv(l); s=gold(.22); tube([(a,b+1.92,-.10) for a,b in rrect(.62,.26,.06)],.035,s,closed=True,smooth=False); [cyl(.03,.02,solid('#17100c',.9),axis='z',y=-1.25-i*.15,z=.01-.02*i,seg=20) for i in range(4)]
def txt_love():
    p=Pg(960,1000,'#f6ead2',seed=85,age=.35); H=heart(260,480,480,80); p.poly([(x,960-y) for x,y in H],'#c8203a',.90,.35); L=('Dear Ilka,','when all','this is','over,'); R=('I would','like to sit','in the sun','with you.')
    for i,l in enumerate(L): p.t(70,120+i*190,l,92,HAND,'#23304e',rough=.25)
    for i,l in enumerate(R): p.t(560,120+i*190,l,92,HAND,'#23304e',rough=.25)
    return p.folds(H=(.5,))
front('love',txt_love,1.98,2.06,seed=38,folds=(.5,),curl=.05)
def txt_wall():
    p=Pg(1100,900,'#6a3f34',clean=True); r=np.random.default_rng(8); a=np.ones((900,1100,3))*np.array([.30,.27,.26])
    for j in range(11):
        for i in range(-1,7): x0=i*170+(85 if j%2 else 0); y0=j*84; c=np.array([.52,.26,.20])*r.uniform(.75,1.2)*np.array([1,r.uniform(.9,1.1),r.uniform(.9,1.1)]); X0,X1=max(0,x0+5),min(1100,x0+165); (a[y0+5:min(900,y0+79),X0:X1].__setitem__(slice(None),c) if X1>X0 and y0<895 else None)
    a*=1+.10*field(1100,900,3,2)[...,None]+.08*field(1100,900,40,3)[...,None]; p.im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).convert('RGBA'); p.d=ImageDraw.Draw(p.im)
    for i,(l,s) in enumerate((('It is not',150),('a sickness.',150),('It is the same blood,',92),('only too old',104),('and too much.',104))): p.t(550,130+(0,150,290,410,530)[i],l,s,MARK,'#f2efe6','mm',rough=1.1,al=.95)
    p.lay(lambda d,L:[d.line([(x,600+q),(x+3,650+q+w)],fill=(242,239,230,255),width=7) for x,q,w in((300,0,60),(520,10,110),(760,0,40),(850,4,90))],1.,.9,.6); return p.tear('l',.975,.016,3).tear('r',.970,.018,6).tear('b',.955,.026,9).tear('t',.975,.014,12)
def wside(): p=Pg(1100,900,'#8a5344',clean=True); a=np.asarray(Image.open(IMG+'wall.png')); q=np.asarray(p.im).copy(); q[...,3]=a[...,3]; p.im=Image.fromarray(q); return p
@thing('wall',el=10,az=-20)
def wall_():
    im=sheet('wall',txt_wall); flatpic(im,2.3,1.88,z=.0,rough=.9,alpha=True,bump=.6,bs=30.); m=pmat(im,rough=.95,alpha=True,back=None,bump=.5); [flatpic(sheet('wallside',wside),2.3,1.88,z=-.02*i,rough=.95,alpha=True) for i in range(1,12)]
@thing('lighter',el=16,az=-26)
def lighter():
    s=brass(.24,wear=0); k=metal('#8f949b',.32); d=solid('#101013',.8)
    cyl(.46,1.20,s,b=.07,y=-.62); [torus(.468,.020,s,y=y,axis='y') for y in(-.10,-.20,-1.04,-1.14)]; cyl(.27,.46,k,b=.03,y=.16); [box(.045,.20,.05,d,r=.02,x=.262*np.sin(a),y=.20,z=.262*np.cos(a)) for a in(-.95,-.48,0,.48,.95)]; cyl(.035,.12,solid('#e9e4d8',.8),y=.42,seg=16)
    with at(.40,.02,0): cyl(.13,.16,k,axis='z',y=.10,seg=36); box(.10,.34,.14,s,r=.03,y=-.06)
    with at(.62,-.06,0,rz=-112): lathe([(.30,0),(.31,.06),(.31,.42),(.28,.56),(.18,.66),(0,.70)],s,smooth=50); torus(.315,.018,s,y=.10,axis='y')
    lathe([(0,.42),(.10,.48),(.17,.62),(.16,.80),(.10,1.02),(.04,1.22),(0,1.36)],glow('#ff6a08',1.25),smooth=80); lathe([(0,.44),(.06,.50),(.10,.62),(.06,.80),(0,.96)],glow('#ffd458',2.4),smooth=80,z=.12); cyl(.24,.03,k,axis='z',y=-.62,z=.455,seg=48); text('V',.34,d,'cinzel',d=.012,y=-.62,z=.474)
def rrect3b(w,h,r,z,x=0,y=0): return [(a,b,z) for a,b in rrect(w,h,r,x,y)]
def txt_pass(): p=Pg(760,760,'#fff04e',seed=87,age=.12,edge=.2); p.rect(0,0,760,110,c='#eac83e',al=.7); p.t(380,420,'Mira',290,ILKA,'#1f3f9a','mm',sw=3); p.line([(180,560),(590,540)],'#1f3f9a',10); return p
@thing('pass',el=14,az=-18,paper=True)
def pass_(): page(sheet('pass',txt_pass),1.9,1.9,seed=39,curl=.02,roll=.55,wr=.006,corner=.05,back='#e8c93f')
def scr_tab(on):
    p=Pg(1080,760,'#0a1524',clean=True)
    if not on: p.rect(0,0,1080,760,c='#10233c'); p.oval(540,230,78,c='#24476e'); p.oval(540,208,34,c='#9fd0ff'); p.rect(484,250,596,300,c='#9fd0ff',r=26); p.t(540,390,'Password?',96,SANS,'#eaf4ff','mm'); p.rect(270,470,810,580,c='#0a1524',o='#5cb8ff',w=6,r=20); p.rect(304,494,312,556,c='#5cb8ff')
    else:
        p.rect(0,0,1080,104,c='#1a6a4a'); p.t(40,22,'HEALED: 1,208',66,SANS,'#eafff4'); [ (p.rect(40,130+i*88,1040,206+i*88,c='#12303a' if i%2 else '#17404a',r=12),p.t(70,142+i*88,a,56,SANS,'#d8f4ff')) for i,a in enumerate(('1202  Tom','1203  Rosa','1204  Karl','1205  Lena','1206  Paul','1207  Eva'))]; p.rect(40,658,1040,742,c='#c0303a',r=12); p.t(70,670,'1208  Mira',62,SANS,'#ffffff')
    return p
def tablet_(on): box(2.4,1.76,.13,metal('#5c626b',.3),r=.06,seg=5); box(2.34,1.70,.135,plastic('#060708',.2,coat=.6),r=.05,seg=5); flatpic(sheet('scr_tab%d'%on,lambda:scr_tab(on)),2.14,1.506,z=.0715,glow=1.35,rough=.12,coat=.8,bump=0); cyl(.018,.01,solid('#2a3550',.1),axis='z',x=-1.12,z=.069)
thing('tablet',el=14,az=-22)(lambda:tablet_(0)); thing('tabletOn',el=14,az=-22)(lambda:tablet_(1))
@thing('chip',el=36,az=-28)
def chip():
    with at(rx=-40):
        box(1.5,1.5,.20,solid('#17181c',.5,bump=.2,bs=140.),r=.03); g=gold(.2)
        for i in range(9):
            for s in(-1,1): q=-.60+i*.15; tube([(s*.74,q,.02),(s*.90,q,.02),(s*.96,q,-.12),(s*1.06,q,-.12)],.030,g,smooth=False); tube([(q,s*.74,.02),(q,s*.90,.02),(q,s*.96,-.12),(q,s*1.06,-.12)],.030,g,smooth=False)
        cyl(.07,.01,solid('#3a3c42',.6),axis='z',x=-.56,y=.56,z=.10); text('REPORT',.32,solid('#e8ecf0',.5),'fjalla-one',y=.10,z=.102); text('412',.24,solid('#a86aff',.5,emit='#7a30ff',es=1.2),'fjalla-one',y=-.32,z=.102)
def dronewreck(on):
    b=solid('#d6dae0',.38,coat=.5,wear=.9,wc='#5a5e66',dirt=.6); k=solid('#1c1e24',.5,wear=.5,wc='#7a7f88')
    with at(rz=-14,rx=6):
        ball(.62,b,k=(1.15,.62,1.0)); torus(.655,.05,k,axis='y',k=(1.08,.95)); cyl(.27,.24,k,axis='z',z=.58); cyl(.19,.27,glow('#8a2cff',1.6) if on else solid('#3a1a5a',.12,coat=1.),axis='z',z=.585); cyl(.07,.29,glow('#e8d0ff',3.) if on else solid('#0a0610',.1,coat=1.),axis='z',z=.585)
        for i,(x,z,ok) in enumerate(((-1,.75,1),(1,.75,0),(-1,-.75,1),(1,-.75,1))):
            tilt=0 if ok else 48; tube([(x*.45,.05,z*.4),(x*.85,.12,z*.8),(x*1.12,.14 if ok else -.20,z*1.0)],.07,k); 
            with at(x*1.14,.18 if ok else -.24,z*1.02,rz=-x*tilt,rx=0 if ok else 24): cyl(.12,.16,k); [torus(.46,.035,b,axis='y',y=.08,a0=0 if ok else 40,a1=360 if ok else 300)]; [box(.80 if ok else .44,.02,.09,solid('#2b2e36',.4),r=.008,y=.11,x=0 if ok else -.14) for _ in [0]]; 
        with at(0,-.40,.30,rx=28): box(.46,.10,.30,solid('#0c0d10',.6),r=.02); (box(.34,.05,.22,solid('#17181c',.4,emit='#7a30ff',es=1.),r=.01,z=.06) if on else None)
        [tube([(.10+.05*i,-.36,.35),(.18+.08*i,-.66,.45),(.05+.14*i,-.86,.55)],.018,solid(c,.4)) for i,c in enumerate(('#c8202a','#e0b020','#2a6fd0'))]
    if on:
        def sc(): p=Pg(900,560,'#1a0c34',clean=True); p.rect(8,8,892,552,o='#a86aff',w=8,r=22); p.t(450,100,'VOLUNTEER 1',92,SANS,'#e4d0ff','mm',rough=0); p.t(450,230,'woke up again',84,SANS,'#c9a4ff','mm',rough=0); p.t(450,330,'memory removed',76,SANS,'#c9a4ff','mm',rough=0); p.t(450,460,'ATTEMPT 412',100,SANS,'#ff7a86','mm',rough=0); return p
        with at(.10,1.02,.55,rx=-6): flatpic(sheet('dscreen',sc),1.75,1.09,glow=1.4,rough=.3,bump=0)
thing('wreck',el=22,az=-24)(lambda:dronewreck(0)); thing('wreckOn',el=12,az=-14)(lambda:dronewreck(1))
def txt_law():
    p=Pg(760,1040,'#f0e8d2',seed=89,age=.35); p.t(380,120,'\u00a7 1',150,PLAY,'#2a2422','mm'); p.line([(120,220),(640,220)],w=4); y=p.para(70,260,520,'A machine may not decide who lives.',84,PLAY,lead=1.12,c='#2a2422'); q='#1f3f9a'
    for P in([(560,960),(576,640),(600,560),(624,640),(640,960)],[(548,962),(654,964)],[(600,560),(600,500)],[(578,650),(622,650)],[(574,740),(626,738)],[(570,840),(632,842)]): p.line(P,q,8,.9,wob=3)
    p.oval(600,600,13,c='#c01c1c'); [p.lay(lambda d,L,r=r:(d.arc((600-r,500-r,600+r,500+r),205,245,fill=hexc('#c01c1c')+(255,),width=7),d.arc((600-r,500-r,600+r,500+r),295,335,fill=hexc('#c01c1c')+(255,),width=7))) for r in(50,84)]; p.t(200,850,'?!',190,ILKA,'#c01c1c','mm',rot=10); return p.tear('l',.985,.012)
paper('law',txt_law,seed=40,alpha=True)
def txt_card():
    p=Pg(1300,900,'#f0e6cf',seed=91,age=.4); W,H=1200,760; y,x=np.mgrid[0:H,0:W]; t=(y/H)[...,None]; a=np.array([.07,.10,.24])*(1-t)+np.array([.34,.24,.38])*t; m=np.hypot(x-930,y-150); a=a+np.exp(-(m/66)**6)[...,None]*np.array([.86,.80,.62])+np.exp(-(m/190)**2)[...,None]*np.array([.22,.18,.18]); im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)); d=ImageDraw.Draw(im); k='#120e1c'; k2='#1c1628'
    d.polygon([(0,640),(300,600),(900,600),(1200,650),(1200,760),(0,760)],fill='#0c0a14'); d.rectangle((270,250,930,640),fill=k2); d.polygon([(230,256),(600,90),(970,256)],fill=k); d.rectangle((270,120,390,640),fill=k); d.polygon([(250,126),(330,10),(410,126)],fill='#0c0a14'); d.rectangle((810,120,930,640),fill=k); d.polygon([(790,126),(870,10),(950,126)],fill='#0c0a14'); d.rectangle((548,470,652,640),fill='#0a0812'); d.pieslice((548,418,652,522),180,360,fill='#0a0812')
    def win(X,Y,c): d.rectangle((X,Y,X+46,Y+74),fill=c); d.pieslice((X,Y-23,X+46,Y+23),180,360,fill=c); d.line([(X+23,Y-20),(X+23,Y+74)],fill=k,width=5); d.line([(X,Y+30),(X+46,Y+30)],fill=k,width=5)
    [win(X,Y,'#2a2540') for X,Y in((307,200),(307,330),(307,460),(430,300),(430,430),(510,300),(646,300),(724,430),(847,330),(847,460),(847,200))]; g=Image.new('RGB',(W,H)); gd=ImageDraw.Draw(g); gd.ellipse((660,230,840,420),fill='#ff9a30'); im=Image.fromarray(np.clip(np.asarray(im).astype(int)+(np.asarray(g.filter(ImageFilter.GaussianBlur(40))).astype(int)*.8).astype(int),0,255).astype(np.uint8)); d=ImageDraw.Draw(im); win(724,300,'#ffcf60'); d.line([(747,352),(747,372)],fill='#fff6e0',width=8); d.polygon([(747,322),(755,344),(747,354),(739,344)],fill='#fffbe8')
    r=np.random.default_rng(4)
    for x0,s in((90,1),(1110,-1),(190,1)): # bare trees
        def br(x,y,a,l,w): 
            if l<14: return
            X,Y=x+l*math.cos(a),y-l*math.sin(a); d.line([(x,y),(X,Y)],fill='#08060e',width=max(1,int(w))); br(X,Y,a+r.uniform(.2,.6),l*r.uniform(.66,.8),w*.66); br(X,Y,a-r.uniform(.2,.6),l*r.uniform(.66,.8),w*.66)
        br(x0,680,PI/2,130 if x0!=190 else 80,17)
    p.paste(im,50,46); p.t(650,850,'Come and live with us!',66,HAND,'#5a1420','mm'); return p
front('card',txt_card,2.3,1.592,seed=41,curl=.04,wr=.005,trans=0.,rough=.5,coat=.2)

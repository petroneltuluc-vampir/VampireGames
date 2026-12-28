from th3 import *; T={}
def thing(name,el=18,az=-26,paper=False,**k):
    def w(f): T[name]=(f,dict(el=el,az=az),paper,k); return f
    return w
def front(name,f,w=1.56,h=2.13,el=8,az=0,**k):
    kk={q:k.pop(q) for q in('amb','key','rim') if q in k}; T[name]=(lambda:page(sheet(name,f),w,h,**k),dict(el=el,az=az),True,kk)
def paper(name,f,**k): front(name,f,**{'el':12,'az':-16,**k})
# ---- night 8
def txt_wanted():
    p=Pg(900,1240,'#e9d09a',seed=93,age=.75,edge=.8); k='#2a1a12'; p.t(450,130,'WANTED',178,PLAY,k,'mm',sp=2); p.line([(70,246),(830,246)],k,8); c=cutout('me').resize((640,640),Image.LANCZOS); a=np.asarray(c).astype(np.float32).copy(); l=(a[...,:3]@[.3,.59,.11])/255; red=np.clip((a[...,0]-np.maximum(a[...,1],a[...,2])*1.6)/90,0,1)*(np.mgrid[0:640,0:640][0]<330); q=np.clip(l**.72*1.25,0,1)[...,None]; b=np.array(hexc('#1c100a'))*(1-q)+np.array(hexc('#e9d09a'))*q; b=b*(1-red[...,None])+np.array([200,20,20])*red[...,None]; a[...,:3]=b; yy,xx=np.mgrid[0:640,0:640]; a[...,3]*=np.clip((640-yy)/40,0,1); p.paste(Image.fromarray(a.clip(0,255).astype(np.uint8),'RGBA'),130,256)
    p.line([(70,908),(830,908)],k,8); p.t(236,1010,'NOT ALIVE',112,SANS,k,'mm'); p.t(676,1010,'DEAD!',150,SANS,'#a3141c','mm'); p.t(450,1140,'Bring him to the church',62,FRAK,k,'mm')
    for x,y,r in((560,430,-20),(690,640,15),(520,770,40)): p.poly([(x-7,y-34),(x+7,y-34),(x+3,y+34),(x-3,y+34)],'#120a08'); p.line([(x,y-40),(x-10+r*.3,y-74)],'#6a4a30',2,.7); p.line([(x,y+36),(x+8,y+70)],'#6a4a30',2,.7)
    return p.folds(H=(.5,),k=.14)
front('wanted',txt_wanted,1.62,2.232,seed=42,folds=(.5,),back='#d8c08a')
@thing('keyD',el=16,az=-14)
def keyD():
    with at(rz=36): k=metal('#3c3d44',.30,wear=.9,wc='#a8abb4'); key(k,'disc',L=1.2,bits=((-.72,.30),(-.88,.20),(-1.02,.34)),r=.08); text('V',.56,silver(.2),'cinzel',d=.03,y=.45,z=.07)['noink']=0; [plate([(0,0),(.10,.0),(.05,.20)],.07,k,b=.01,x=-.05+.30*q,y=.80-.06*abs(q)) for q in(-1,0,1)]
@thing('diaryV',el=20,az=24)
def diaryV():
    with at(rx=-14): l=leather('#4a1a16',24.,.4,.7,'#a0604a'); book(l); k=metal('#3c3d44',.35,wear=.8,wc='#a8abb4'); corners(k,1.5,2.05,.158,s=.32); text('Varga',.52,gold(.28),'unifrakturcook',d=.03,b=.003,x=.02,y=.34,z=.165)['noink']=0; box(.46,.46,.46,k,r=.05,x=.66,y=-.18); cyl(.06,.02,solid('#08080a',.9),axis='z',x=.66,y=-.13,z=.232); box(.04,.14,.02,solid('#08080a',.9),r=.01,x=.66,y=-.21,z=.232); [box(1.52,.09,.37,k,r=.012,y=y) for y in(-.72,.76)]
@thing('diaryVo',el=48,az=-8,paper=True)
def diaryVo():
    a,b=hand2('diaryVo','Every night the old man shouts for HIM. Nero laughed. Now Nero is dust.','I asked what HE has done. He did not answer. He cried.',s=112,lead=1.0,c='#3a1420',paper_='#e2d2ae',seed=61)
    with at(rx=-62): openbook(a,b,leather('#4a1a16',24.,.4,.7,'#a0604a')); k=metal('#3c3d44',.35,wear=.8,wc='#a8abb4'); corners(k,2.52,1.76,.012,s=.24)
def dragon(x,y,z,k,m): # a dragon in a ring, its tail around its own neck
    with at(x,y,z,k=k):
        P=[(1.0*math.cos(a),1.0*math.sin(a),0) for a in np.linspace(math.radians(66),math.radians(66-318),30)]; tube(P,.20,m,rad=[.72,1.,1.15,1.1,.95,.75,.52,.34,.16]); tube([(.40,.92,.02),(.24,.72,.08),(.30,.48,.06),(.52,.42,.0)],.12,m,rad=[1.1,1.0,1.15,.55]); plate([(.22,.62),(.06,.74),(.10,.56),(-.10,.56),(.14,.44)],.06,m,b=.02,z=.10); plate([(.95,-.10),(.55,.10),(.12,.30),(-.02,.02),(.16,-.02),(.10,-.26),(.34,-.18),(.40,-.46),(.62,-.28),(.90,-.52)],.08,m,b=.03,z=.03); [plate([(-.08,0),(.08,0),(0,.20)],.07,m,b=.02,x=1.17*math.cos(a),y=1.17*math.sin(a)) if False else None for a in(1,)]
def txt_seal():
    p=Pg(1000,680,'#e6d7b6',seed=95,age=.5,edge=.6); [p.line(q,'#7a6440',4,.6) for q in([(0,0),(500,392),(1000,0)],[(0,680),(400,314)],[(1000,680),(600,314)])]; p.poly([(0,0),(1000,0),(500,392)],'#efe2c4',.55); p.t(500,606,'To the Keeper',84,FRAK,'#2a1a14','mm'); return p
@thing('seal',el=16,az=-16)
def seal():
    page(sheet('seal',txt_seal),2.3,1.564,seed=43,curl=.02,wr=.005,corner=.03,thick=.06,back='#e0d0ac'); w=solid('#1b1a20',.26,coat=.8,var=.15,bump=.04,bs=12.,dirt=.2); waxseal(0,.04,.04,.50,'',None,w)
    Q=[(8,72),(13,65),(24,63),(28,53),(23,41),(27,27),(18,12),(28,11),(37,24),(48,20),(43,8),(58,8),(63,20),(75,17),(87,24),(92,38),(99,50),(84,52),(85,40),(78,30),(68,31),(61,43),(83,60),(68,62),(80,79),(62,73),(65,95),(46,71),(42,59),(38,66),(37,74),(48,87),(33,80),(24,84),(14,80)]
    plate([((x-52)*.0078,.04+(y-50)*.0078) for x,y in Q],.05,metal('#a9a9b8',.30),b=.012,z=.115); cyl(.022,.02,solid('#17161c',.4),axis='z',x=(24-52)*.0078,y=.04+(75-50)*.0078,z=.145,seg=20)
def txt_plan():
    p=Pg(860,1080,'#e8d7ae',seed=97,age=.6); k='#2f2320'; p.t(430,74,'THE OLD CHURCH',76,FRAK,k,'mm'); W=[(330,150),(530,150),(590,240),(590,380),(740,380),(740,560),(590,560),(590,960),(270,960),(270,560),(120,560),(120,380),(270,380),(270,240),(330,150)]
    p.poly(W,'#d6bf8c',.8); p.line(W,k,15,.95,wob=2); p.line([(390,960),(470,960)],'#e8d7ae',18,1.); p.line([(390,940),(390,1000)],k,8); p.line([(470,940),(470,1000)],k,8); [p.oval(x,y,15,c=k) for y in(620,710,800,890) for x in(340,520)]; p.rect(380,240,480,286,c=k); [p.line([(330,y),(530,y)],k,4,.5) for y in(640,700,760,820,880)]
    for x,y in((310,430),(550,430),(180,470),(680,470)): p.rect(x-13,y-6,x+13,y+58,c='#100c10'); p.oval(x,y-26,13,20,c='#ff8a1c'); p.oval(x,y-20,6,11,c='#fff0b0'); p.oval(x,y+14,58,o='#c01c1c',w=7,rough=.4)
    p.line([(430,530),(430,360)],'#c01c1c',9,.9,wob=3); p.poly([(406,372),(454,372),(430,322)],'#c01c1c'); p.oval(430,262,56,o='#c01c1c',w=8,rough=.4); return p.folds(H=(.5,),V=(.5,))
paper('plan',txt_plan,w=1.7,h=2.13,seed=44,folds=(.5,),vfolds=(.5,))
# ---- night 9
def txt_order():
    p=Pg(1040,1080,'#eee6d2',seed=99,age=.4); p.t(520,86,'THE LAST ORDER',104,SANS,'#22242a','mm',sp=4); p.line([(70,160),(970,160)],'#a3202a',7); L=('To the voice:','keep the','city alive,'); 
    for i,l in enumerate(L): p.t(70,210+i*122,l,78,TYPE,'#22242a')
    p.t(640,300,'at any',104,TYPE,'#a3202a'); p.t(640,430,'price.',104,TYPE,'#a3202a'); r=np.random.default_rng(12); N=('Emil','Ilka','Vera','Tom','Dr. Weiss','Rosa','Karl','You','Lena','Paul','Eva','Nurse 4','Jan','Sister 2','Otto','Mia','Hugo','Ana'); F=(HAND,ILKA,APPLE,KID,HAND); C=('#1f3f9a','#22242a','#23304e','#4a2a6a')
    for i,n in enumerate(N): p.t(80+(i%4)*232+r.uniform(-14,14),640+(i//4)*86+r.uniform(-14,14),n,int(r.uniform(48,66)),F[i%5],C[i%4],rot=r.uniform(-6,8),rough=.3)
    p.oval(80+3*232+44,640+86+38,92,48,o='#c01c1c',w=6,rough=.4); return p.folds(H=(.5,))
front('order',txt_order,2.0,2.077,seed=45,folds=(.5,),curl=.04)
@thing('collar',el=30,az=-16)
def collar():
    l=leather('#a01c24',30.,.45,.6,'#5a1014'); s=metal('#d3d7dc',.2); R=.95; f=lambda a0,a1,r:(lambda u,v:(r*np.sin(a0+(a1-a0)*u),(v-.5)*.36,r*.82*np.cos(a0+(a1-a0)*u))); grid(f(-.25,TAU-.32,R),110,4,l,thick=.06); 
    for i in range(16): a=.5+i*.34; ball(.045,s,x=(R+.01)*math.sin(a),y=0,z=(R+.01)*.82*math.cos(a)) if a<5.6 else None
    with at(-.22,0,R*.82+.04): tube([(a,b,.0) for a,b in rrect(.34,.46,.06)],.03,s,closed=True,smooth=False); tube([(-.17,0,.02),(.16,.0,.05)],.022,s,smooth=False)
    torus(.10,.022,s,x=.22,y=-.24,z=R*.80); g=gold(.22)
    with at(.24,-.62,R*.80,rx=-6,ry=6):
        plate(circle(.32,n=60),.05,g,b=.018); torus(.30,.018,g,z=.03); d=solid('#4a2f0c',.5); plate(circle(.115,0,-.07,30,1.15),.02,d,z=.03); [plate(circle(.052,x,y,24),.02,d,z=.03) for x,y in((-.16,.07),(-.06,.155),(.06,.155),(.16,.07))]
def crenel(w,h,n,x=0,y=0): # tower outline from above the ground: shaft, broader head, battlements
    P=[(-w,0),(-w*.86,h),(-w*1.35,h+.10),(-w*1.35,h+.34)]; q=w*2.7/(2*n-1)
    for i in range(2*n-1): t=h+(.50 if i%2==0 else .36); P+=[(-w*1.35+i*q,t),(-w*1.35+(i+1)*q,t)]
    P+=[(w*1.35,h+.34),(w*1.35,h+.10),(w*.86,h),(w,0)]; return [(a+x,b+y) for a,b in P]
@thing('keyW',el=16,az=-18)
def keyW():
    with at(rz=32):
        g=brass(.24); d=solid('#2a1c08',.6); plate(crenel(.36,1.0,4,0,-.10),.14,g,b=.02); [plate([(a+x,b+y) for a,b in((-.045,-.10),(.045,-.10),(.045,.05),(.0,.11),(-.045,.05))],.03,d,x=0,y=0,z=.062,b=.004) for x,y in((-.13,.22),(.13,.22),(0,.50),(-.13,.76),(.13,.76))]; plate([(-.09,-.09),(.09,-.09),(.09,.06),(0,.15),(-.09,.06)],.03,d,z=.062,b=.004); lathe([(0,-.10),(.22,-.10),(.24,-.15),(.16,-.22),(.12,-.26),(.12,-1.02),(0,-1.02)],g); box(.17,.36,.17,g,r=.01,y=-1.16)
def tintower(on):
    t=metal('#8f9aa8',.34,bump=.05,wear=0); r_=solid('#a3343a',.32,coat=.6,wear=.7); b=solid('#3d5f86',.32,coat=.6,wear=.7); g=gold(.25); w_=glow('#ffcf60',4.) if on else solid('#141a24',.2,coat=.6); box(1.15,.10,1.15,r_,r=.03,y=-1.35); box(.96,.12,.96,t,r=.02,y=-1.25)
    H=((.84,.95,-.72),(.72,.80,.15),(.58,.55,.82)); 
    for i,(w,h,y) in enumerate(H):
        box(w,h,w,b if i%2==0 else t,r=.02,y=y,taper=.94); box(w*1.02,.05,w*1.02,g,r=.01,y=y+h/2+.01)
        for s,(ry) in enumerate((0,-90)):
            with at(0,y,0,ry=ry):
                for j in range(3 if i<2 else 2):
                    for k in range(3 if i==0 else 2): x=(k-(1 if i==0 else .5))*w*.27; [box(.085,.14,.02,w_,r=.008,x=x,y=-h*.30+j*h*.30,z=w*.485)] if not (i==0 and s==0 and k==1 and j<2) else None
    [cyl(.035,.24,t,x=x*.24,y=1.24,z=z*.24) for x in(-1,1) for z in(-1,1)] ; box(.66,.05,.66,g,r=.01,y=1.13); lathe([(0,1.36),(.44,1.36),(.10,1.62),(.02,1.90),(0,1.90)],r_,seg=48); 
    cyl(.10,.05,solid('#0a0a0c',.9),axis='z',y=-.86,z=.425); torus(.11,.02,g,y=-.86,z=.44); box(.05,.05,.03,g,r=.004,y=-.86,z=.44)
    if on:
        box(.12,.03,.12,g,r=.004,y=1.20); box(.12,.14,.02,g,r=.004,y=1.26,z=-.05); ball(.075,glow('#fff0b0',16.),y=1.27,z=.05)
        for s in(-1,1):
            with at(0,1.27,.05,rz=-90*s,ry=0): lathe([(.05,.05),(.30,1.5)],beamY('#ffe08a',3.),seg=48)
thing('tower',el=14,az=-30)(lambda:tintower(0)); thing('towerOn',el=14,az=-30)(lambda:tintower(1))
@thing('clean',el=20,az=-20)
def clean():
    with at(-.40,0,0):
        lathe([(0,-1.02),(.42,-1.02),(.47,-.97),(.48,-.88),(.48,.14),(.44,.32),(.28,.48),(.17,.56),(.16,.80),(.20,.82),(.20,.88),(0,.88)],solid('#5a2a0e',.06,coat=1.,spec=.9,var=.25,dirt=.0,emit='#3a1604',es=.35)); cyl(.20,.26,solid('#17181c',.4,coat=.3),y=.98,b=.03); [box(.012,.22,.012,solid('#2a2c32',.4),r=.003,x=.20*math.sin(a),y=.98,z=.20*math.cos(a)) for a in np.arange(24)/24*TAU]
        def lb(): p=Pg(700,640,'#efe3c4',seed=3,age=.4); p.rect(18,18,682,622,o='#8a3a1c',w=8); p.t(350,120,'FOR OLD',120,PLAY,'#5a2414','mm'); p.t(350,270,'PAINTINGS',112,PLAY,'#5a2414','mm'); p.line([(120,350),(580,350)],'#8a3a1c',5); p.poly([(230,400),(470,400),(470,580),(230,580)],'#b98a3c'); p.poly([(256,424),(444,424),(444,556),(256,556)],'#2a3a5a'); return p
        a=1.05; grid(lambda u,v:(.484*np.sin((u-.5)*2*a),-.42+(v-.5)*.86,.484*np.cos((u-.5)*2*a)),24,2,pmat(sheet('cleanlabel',lb),rough=.7,back=None))
    r=np.random.default_rng(7); ph=r.uniform(0,TAU,10); fr=r.uniform(1.,3.4,10); an=r.uniform(0,TAU,10); w=cloth('#d9cfae',120.,.9,.4,.10,.3,'#7a93b8',5.)
    def cl(u,v): X,Y=(u-.5)*1.25,(v-.5)*1.15; h=sum(np.sin(fr[i]*2.2*(X*math.cos(an[i])+Y*math.sin(an[i]))+ph[i]) for i in range(10))*.045; q=np.hypot(X,Y); return .52+X*(1-.15*np.sin(3*Y)),-.86+np.clip(.34-.42*q,-.14,1)+h,.52-Y+.05*np.sin(5*X)
    grid(cl,70,70,w,thick=.03)
def txt_paint(on):
    p=Pg(800,1000,'#1a1512',clean=True); n=field(800,1000,30,3)[...,None]; m=field(800,1000,6,4)[...,None]
    if on:
        y,x=np.mgrid[0:1000,0:800]; a=np.array([.20,.13,.07])*(1.1+.25*n)+np.exp(-(np.hypot(x-360,y-300)/330)**2)[...,None]*np.array([.26,.16,.07]); p.im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).convert('RGBA'); p.d=ImageDraw.Draw(p.im); p.poly([(60,1000),(110,640),(230,520),(500,520),(610,640),(660,1000)],'#0d0b0d',1.,blur=3); c=cutout('drac').resize((520,520),Image.LANCZOS); a=np.asarray(c).astype(np.float32).copy(); yy,xx=np.mgrid[0:520,0:520]; f=(a[...,:3]/255)**.9; l=(f@[.3,.59,.11])[...,None]; f=f*.55+l*np.array([1.,.80,.55])*.55; a[...,:3]=f.clip(0,1)*255; a[...,3]*=np.clip((500-yy)/60,0,1); p.paste(Image.fromarray(a.astype(np.uint8),'RGBA'),100,100)
        # the child
        p.poly([(500,1000),(520,800),(580,740),(690,740),(750,800),(770,1000)],'#3a1a1c',1.,blur=3); p.poly([(588,742),(682,742),(660,790),(612,790)],'#d9ccb0',1.,blur=2); p.oval(635,660,66,84,c='#a8876a'); p.poly([(566,660),(572,590),(610,560),(664,560),(700,592),(704,660),(690,612),(580,612)],'#1c120e',1.,blur=2); p.lay(lambda d,L:[d.line([(576+i*12,616+ (i%3)*8),(690-i*5,640+i*12)],fill=(70,52,40,255),width=16) for i in range(9)],5,.9,.8); p.oval(560,900,30,24,c='#b8977a'); p.oval(560,898,11,c='#c0142a',o='#e8c06a',w=4); p.line([(420,760),(520,800)],'#0d0b0d',50,1.)
        a=np.asarray(p.im).astype(np.float32).copy(); a[...,:3]*=(1+.07*m)*(1+.05*field(800,1000,2,9)[...,None]); r=np.random.default_rng(2); p.im=Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA'); p.d=ImageDraw.Draw(p.im); [p.line([(r.uniform(0,800),r.uniform(0,1000)) for _ in range(2)],'#120c08',1,.35,wob=8) for i in range(22)]; p.t(400,946,'DRĂCULEA  1476' if False else 'DRACULEA 1476',58,PLAY,'#d9b060','mm')
    else: a=np.array([.060,.050,.046])*(1+.5*n)+np.clip(m,0,3)*.006; p.im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).convert('RGBA'); p.d=ImageDraw.Draw(p.im); p.lay(lambda d,L:d.ellipse((250,190,470,470),fill=(70,56,44,255)),50,.55)
    return p
def painting(on):
    g=gold(.26,wear=0,bump=.15,bs=26.); W,H=1.5,1.875; flatpic(sheet('paint%d'%on,lambda:txt_paint(on)),W,H,rough=.42,coat=.3,bump=.25,bs=30.)
    prof=[(0,.0),(.03,.05),(.08,.05),(.11,.10),(.17,.13),(.22,.12),(.25,.06),(.30,.07),(.33,.0)] # inside to outside
    for ax in range(4):
        L=(W if ax%2==0 else H)/2; D=(H if ax%2==0 else W)/2; V=[]; n=len(prof)
        for (q,z) in prof: V+=[(-(L+q),D+q,z),((L+q),D+q,z)]
        o=raw(V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)]); 
        with at(rz=90*ax): put(o,g,smooth=50); [ball(.030,g,x=-L+.05+(2*L-.1)*i/(11 if ax%2==0 else 14),y=D+.055,z=.055) for i in range(12 if ax%2==0 else 15)]
    for sx in(-1,1):
        for sy in(-1,1):
            with at(sx*(W/2+.17),sy*(H/2+.17),.10): ball(.13,g,k=(1.,1.,.6)); [ball(.075,g,x=.15*math.cos(a),y=.15*math.sin(a),k=(1.,1.,.7)) for a in np.arange(8)/8*TAU]
thing('paint',el=8,az=-20)(lambda:painting(0)); thing('paintOn',el=8,az=-16)(lambda:painting(1))
@thing('rose',el=18,az=-18)
def rose():
    m=solid('#7a1a26',.75,var=.35,bump=.5,bs=16.,sheen=.3,dirt=.75); m2=solid('#5a121c',.8,var=.35,bump=.5,bs=16.,sheen=.3,dirt=.75); s=solid('#4e4a26',.8,bump=.5,var=.3); lf=solid('#5c5a2c',.85,bump=.6,bs=22.,var=.35); r=np.random.default_rng(5)
    with at(rz=30):
        tube([(0,.45,0),(.03,-.1,.02),(-.05,-.7,.0),(.06,-1.35,.05)],.040,s,rad=[1.3,1.,.9,.8]); [lathe([(0,-.045),(.045,-.035),(.012,.05),(0,.11)],s,x=.05*q,y=y,seg=12) for q,y in((1,-.35),(-1,-.72),(1,-1.05))]
        lathe([(0,.36),(.12,.42),(.17,.54),(.12,.62),(0,.62)],s)
        n=0
        for ring,(cnt,rad,hh,op) in enumerate(((3,.09,.46,.05),(5,.17,.50,.16),(6,.27,.50,.34),(7,.38,.46,.62),(7,.48,.38,.95))):
            for i in range(cnt):
                a0=i/cnt*TAU+ring*.7+r.uniform(-.15,.15); wd=1.25*TAU/cnt; q=r.uniform(0,TAU,3); H=hh*r.uniform(.9,1.1)
                def f(u,v,a0=a0,wd=wd,q=q,H=H,rad=rad,op=op): a=a0+(u-.5)*wd*(np.sin(np.clip(v*.86+.14,0,1)*PI)**.35); e=np.abs(u-.5)*2; h=v*H*(1-.22*e**2); rr=rad*(np.clip(v*3.2,0,1)**.6)*(.9+.0*u)+op*.42*v**2.6+.035*np.sin(q[0]+a*7)*v+.05*op*np.sin(q[1]+u*9)*v**3; y=.54+h-op*.34*np.clip(v-.62,0,1)**1.5*2.4; return rr*np.sin(a),y,rr*np.cos(a)
                grid(f,14,14,m if (i+ring)%2 else m2,thick=.012,smooth=70); n+=1
        [grid(lambda u,v,a=a:((.10+.34*v)*math.sin(a)+(u-.5)*.13*(1-v)*math.cos(a),.50-.10*v-.22*v*v,(.10+.34*v)*math.cos(a)-(u-.5)*.13*(1-v)*math.sin(a)),4,10,lf,thick=.01) for a in np.arange(5)/5*TAU]
        for sx,y0,ry in((1,-.32,20),(-1,-.66,-10)):
            tube([(0,y0,0),(sx*.22,y0+.10,.05)],.018,s,smooth=False)
            def leaf(u,v,sx=sx,y0=y0): w=.21*np.sin(np.clip(v,0,1)*PI)**.75; x=.20+.72*v; return sx*x,y0+.10+.34*v-.30*v*v+(u-.5)*2*w*.75,.06+(u-.5)*2*w*.45+.10*np.sin(v*6+1)*.6+.05*np.abs(u-.5)*2
            grid(leaf,10,24,lf,thick=.012)
    with at(-.10,-1.02,.30): [grid(lambda u,v,x=x,z=z,q=q:(x+(u-.5)*.30*np.sin(np.clip(v*.8+.2,0,1)*PI)**.5,-.06+.07*(np.abs(u-.5)*2)**2+.03*np.sin(v*4+q),z+(v-.5)*.34),8,8,m,thick=.01) for x,z,q in((-.45,.0,0),(.46,.12,2))]
def scroll_note():
    p=Pg(800,900,'#f0e4c4',seed=101,age=.5); p.para(60,60,690,'We can see lights in your city at night. Is anybody alive? Please answer. We are waiting on the other side of the river.',84,HAND,lead=1.08,c='#23304e'); return p
def riverbottle(on,x=0,y=0,z=0,rz=62,k=1.):
    with at(x,y,z,rz=rz,rx=8,k=k):
        g=clear(.34,.03,'#c8ffe0',dust=.10); g2=solid('#1f6a4a',.05,coat=1.,spec=.9); lathe([(0,-1.30),(.30,-1.24),(.44,-1.30),(.48,-1.24),(.49,-1.10),(.49,.28),(.44,.50),(.28,.74),(.19,.92),(.18,1.36)],greenglass(),smooth=60); torus(.19,.045,greenglass(),y=1.30,axis='y')
        if not on: lathe([(0,1.18),(.15,1.18),(.185,1.56),(.17,1.60),(0,1.60)],solid('#b98a5a',.9,bump=.8,bs=22.,var=.3)); lathe([(.20,-.95),(.20,.40)],solid('#e6d6ae',.85,bump=.2,var=.1),z=.02); [torus(.205,.022,solid('#a02030',.7),y=y,axis='y',z=.02) for y in(-.30,)]; grid(lambda u,v:((.20+.02*u)*np.sin(u*5.2+.4),-.95+v*1.35,(.20+.02*u)*np.cos(u*5.2+.4)+.02),50,3,solid('#efe2c2',.85,bump=.2,var=.08))
@cached
def greenglass():
    g=G('clearg'); fr=g.n('ShaderNodeFresnel',IOR=1.5).outputs[0]; lw=g.n('ShaderNodeLayerWeight',Blend=.45).outputs['Facing']; gb=g.n('ShaderNodeBsdfAnisotropic',Color=(1,1,1),Roughness=.03).outputs[0]; tr=g.n('ShaderNodeBsdfTransparent',Color=(.55,.92,.70)).outputs[0]; df=g.n('ShaderNodeBsdfPrincipled',Base_Color=col('#2f9468'),Roughness=.15).outputs[0]; m=g.n('ShaderNodeMixShader',i0=g.map(lw,.15,.95,.26,.80),i1=tr,i2=df).outputs[0]; return g.out(g.n('ShaderNodeMixShader',i0=g.m('MINIMUM',g.mul(fr,1.1),.55),i1=m,i2=gb).outputs[0])
thing('bottle',el=20,az=-14)(lambda:riverbottle(0))
@thing('bottleOn',el=14,az=-12,paper=True)
def bottleOn():
    riverbottle(1,-.62,.10,-.35,rz=14,k=.86)
    with at(.38,-.06,.20,rz=-6): page(sheet('riverletter',scroll_note),1.62,1.82,seed=47,curl=.02,roll=0,wr=.01,corner=.16)
@thing('cork',el=16,az=-16)
def cork():
    with at(rz=28):
        w=wood('#8a4a24','#4a2410',1.2,.3,.6); lathe([(0,-.80),(.10,-.78),(.15,-.66),(.13,-.45),(.16,-.20),(.17,0),(.16,.20),(.13,.45),(.15,.66),(.10,.78),(0,.80)],w,axis='x',y=.80); [torus(.155,.02,brass(.25),x=x,y=.80,axis='x') for x in(-.55,.55)]; s=metal('#d3d7dc',.18); cyl(.055,.62,s,y=.42); cyl(.10,.10,s,y=.64); T_=np.linspace(0,1,150); tube([(.115*min(1,(1-t)*7+.05)*math.cos(t*TAU*5.5),.12-t*1.42,.115*min(1,(1-t)*7+.05)*math.sin(t*TAU*5.5)) for t in T_],.040,s,smooth=False,rad=[1,1,1,1,1,1,1,.9,.6,.12])
@thing('crown',el=22,az=-14)
def crown():
    C=('#22242a','#2e3038','#c8202a','#e0b020','#2a6fd0','#22242a','#3a3c44','#7a30ff'); r=np.random.default_rng(6)
    for j in range(8): ph=j/8*TAU; tube([((.96+.085*math.cos(a*5+ph))*math.cos(a),-.45+.115*math.sin(a*5+ph)+.02*math.sin(3*a+j),(.96+.085*math.cos(a*5+ph))*math.sin(a)*.92) for a in np.linspace(0,TAU,180,endpoint=False)],.045,solid(C[j],.42,coat=.4,var=.05),closed=True,smooth=False,res=5)
    for i in range(9):
        a=i/9*TAU+.17; h=.62 if i%2 else .92; c=np.array([.97*math.sin(a),-.36,.90*math.cos(a)]); t=np.array([math.cos(a),0,-math.sin(a)]); o=np.array([math.sin(a),0,math.cos(a)])*.10
        for s in(-1,1): P=[c+t*s*.25,c+t*s*.20+np.array([0,h*.45,0])+o*.6,c+t*s*.05+np.array([0,h*.92,0])+o,c+np.array([0,h,0])+o]; tube(P,.034,solid(C[(i+(s>0))%8],.42,coat=.4),res=5)
        ball(.085 if not i%2 else .065,glow('#a24dff' if i%2 else '#5cc8ff',5.),x=(c+o)[0],y=(c+o)[1]+h+.03,z=(c+o)[2]); torus(.075,.018,metal('#c9ced5',.25),x=(c+o)[0],y=(c+o)[1]+h-.05,z=(c+o)[2],axis='y')
    for i in range(6): a=r.uniform(-1.2,1.2); P=[(1.05*math.sin(a),-.50,.97*math.cos(a)),(1.13*math.sin(a+.05),-.70,1.05*math.cos(a+.05)),(1.08*math.sin(a+.12),-.86-r.uniform(0,.2),1.02*math.cos(a+.12))]; tube(P,.022,solid(C[2+i%3],.42)); cyl(.03,.06,metal('#c9ced5',.25),x=P[2][0],y=P[2][1]-.03,z=P[2][2],seg=16)
def txt_calc():
    p=Pg(1100,900,'#f1efe2',seed=103,age=.35); [p.line([(i*55,0),(i*55,900)],'#7aa0c8',2,.35) for i in range(21)]; [p.line([(0,i*55),(1100,i*55)],'#7aa0c8',2,.35) for i in range(17)]; b='#1f3f9a'
    p.t(60,50,'Blood needed to',88,ILKA,b); p.t(60,136,'heal the whole city:',88,ILKA,b); p.t(330,300,'5',190,ILKA,'#c01c1c','mm',sw=3); p.t(760,300,'litres, fresh',116,ILKA,'#c01c1c','mm'); p.line([(50,410),(1050,400)],b,7,.9,wob=2); p.t(60,440,'Blood in',88,ILKA,b); p.t(620,440,'one body:',88,ILKA,b); p.t(330,640,'5',190,ILKA,'#c01c1c','mm',sw=3); p.t(700,650,'litres',116,ILKA,'#c01c1c','mm'); p.line([(60,790),(1040,780)],b,5,.8,wob=2); p.line([(60,806),(1040,796)],b,5,.8,wob=2); p.t(900,650,'!!',170,ILKA,'#c01c1c','mm',sw=3); return p
front('calc',txt_calc,2.2,1.8,seed=48,curl=.05)
def remotec(on):
    with at(rz=18):
        b=plastic('#2a2d34',.42); k=solid('#0b0c0f',.12,coat=1.); box(.95,2.2,.32,b,r=.12,seg=5); 
        def sc():
            p=Pg(700,620,'#1a0a04' if on else '#0a0c0e',clean=True)
            if on: [p.t(350,90+i*146,l,106 if i<3 else 100,SANS,'#ffb14a' if i<3 else '#ff5a4a','mm',rough=0) for i,l in enumerate(('RUNS ONLY','STRAIGHT ON.','CANNOT STOP','1 LOCK OPEN'))]
            return p
        flatpic(sheet('remscr%d'%on,sc),.78,.69,y=.60,z=.163,glow=1.6 if on else 0.,rough=.12,coat=1.,bump=0); cyl(.24,.10,solid('#c01c24',.3,coat=.6,emit='#ff2020' if on else None,es=.6 if on else 0.),axis='z',y=-.22,z=.18,b=.03); torus(.26,.03,metal('#c9ced5',.25),y=-.22,z=.165); [box(.40,.02,.02,solid('#15171b',.6),r=.004,y=-.72-i*.06,z=.16) for i in range(5)]; cyl(.05,.30,b,y=1.22,x=.30); ball(.06,glow('#ff4030',6.) if on else solid('#4a1418',.3),x=.30,y=1.40)
thing('remote',el=16,az=-24)(lambda:remotec(0)); thing('remoteOn',el=14,az=-16)(lambda:remotec(1))
@thing('toy',el=16,az=-22)
def toy():
    b=solid('#4c86b8',.30,coat=.7,wear=.7); r_=solid('#c23a34',.30,coat=.7,wear=.7); s=metal('#c9ced5',.25); y_=solid('#e8b83a',.3,coat=.6,wear=.6)
    with at(-.34,.05,0):
        box(.90,.86,.55,b,r=.05,y=-.12); box(.62,.50,.48,b,r=.06,y=.62); [cyl(.095,.05,glow('#ffe08a',2.2),axis='z',x=x,y=.66,z=.25) for x in(-.15,.15)]; box(.30,.06,.03,s,r=.01,y=.47,z=.245); cyl(.03,.20,s,y=.96); ball(.06,r_,y=1.08); [cyl(.09,.08,s,axis='x',x=x*.35,y=.62) for x in(-1,1)]; box(.52,.40,.04,y_,r=.02,y=-.06,z=.28); [cyl(.055,.04,r_ if i else s,axis='z',x=-.15+i*.15,y=.03,z=.31) for i in range(3)]; box(.40,.05,.02,s,r=.005,y=-.16,z=.31)
        [ (box(.28,.46,.30,r_,r=.04,x=x*.24,y=-.80),box(.34,.12,.46,s,r=.03,x=x*.24,y=-1.05,z=.05)) for x in(-1,1)]; tube([(-.45,.18,0),(-.68,.08,.05),(-.72,-.28,.10)],.085,s); torus(.09,.035,r_,x=-.72,y=-.38,z=.11); tube([(.45,.18,0),(.70,.34,.05),(.80,.74,.10)],.085,s); torus(.09,.035,r_,x=.82,y=.86,z=.11)
    def lab(): p=Pg(420,760,'#2f8a4a',clean=True); p.rect(0,0,420,120,c='#e8e4d8'); p.t(210,400,'AA',170,SANS,'#ffffff','mm'); p.t(210,60,'+',150,SANS,'#1a1a1e','mm'); return p
    im=sheet('celltoy',lab)
    with at(.86,-.58,.32,rz=-8,ry=12): battery(.20,1.02,'#2f8a4a','#c9ced5',im)
    with at(.62,-.99,.86,rz=82,ry=10,rx=6): battery(.20,1.02,'#2f8a4a','#c9ced5',im)
def txt_draw2():
    p=Pg(900,760,'#f6f2e6',seed=105,age=.18); C=p.crayon; C([(0,600),(900,570),(900,760),(0,760)],'#5fae4c',20,.8,True); C(circle(92,730,150),'#f6bf1c',16,.95,True); [C([(730+118*math.cos(a),150+118*math.sin(a)),(730+176*math.cos(a),150+176*math.sin(a))],'#f6a11c',14) for a in np.arange(12)/12*TAU]
    C([(60,120),(110,84),(170,92),(214,70),(270,104),(300,130),(60,136)],'#8fc4ee',14,.8,True)
    C([(300,330),(440,330),(520,650),(220,650)],'#1f1f29',18,.95,True); C([(300,336),(440,336),(420,400),(320,400)],'#c23a3a',14,.9,True); C([(306,190),(434,190),(446,316),(294,316)],'#f3cda6',14,.95,True); p.crayon(circle(78,370,250),'#1f1f29',9); C([(292,214),(316,162),(370,146),(426,162),(450,214)],'#1f1f29',24); C([(342,246),(344,248)],'#2d5fd0',20); C([(398,246),(400,248)],'#2d5fd0',20); C([(326,284),(346,304),(370,310),(394,304),(414,284)],'#c0303a',10); C([(300,360),(196,300),(150,230)],'#1f1f29',24); C([(440,360),(548,440)],'#1f1f29',24); C([(576,470),(576,560)],'#e0569a',36); p.crayon(circle(34,576,426),'#f3b98c',11); C([(568,420),(569,421)],'#2a2a2a',7); C([(586,420),(587,421)],'#2a2a2a',7); C([(564,438),(577,444),(590,438)],'#c0303a',6); C([(576,560),(560,626)],'#3a3f4a',9); C([(576,560),(594,626)],'#3a3f4a',9)
    for x,y,c in((90,650,'#d8232c'),(160,690,'#f0b818'),(700,650,'#7a4bc8'),(800,690,'#d8232c'),(660,700,'#e0569a')): C([(x,y+20),(x,y+66)],'#2f7a34',8); [C([(x+17*math.cos(a),y+17*math.sin(a)),(x+18*math.cos(a),y+18*math.sin(a))],c,20) for a in np.arange(5)/5*TAU]; C([(x,y),(x+1,y)],'#f6d24a',14)
    return p
paper('draw2',txt_draw2,w=2.1,h=1.77,az=-12,seed=49,curl=.08)
def txt_recipe():
    p=Pg(1240,900,'#fbf3dc',seed=107,age=.35); [p.line([(50,250+i*94),(1190,250+i*94)],'#8fb0d0',3,.6) for i in range(7)]; p.line([(50,176),(1190,176)],'#d86a6a',5,.8); p.t(620,92,'PANCAKES',130,ILKA,'#a3202a','mm',sw=2)
    for i,l in enumerate(('flour','milk','three eggs','and love')): p.t(80,194+i*94,l,96,ILKA,'#23304e')
    for i,l in enumerate(('turn them','when they','smell good.','for the morning','after')): p.t(650,194+i*94,l,92,ILKA,'#23304e')
    p.poly([(160,800),(470,800),(440,846),(190,846)],'#8aa6c4'); [ (p.oval(315,790-i*30,138-i*4,30,c='#c8803a'),p.oval(315,782-i*30,130-i*4,25,c='#ecb765')) for i in range(5)]; p.oval(315,658,44,14,c='#f8e27a'); p.poly([(292,640),(340,640),(346,664),(286,664)],'#ffe98a'); p.line([(260,662),(232,700),(236,740)],'#a3541c',14,.9); p.line([(372,662),(396,716)],'#a3541c',14,.9); return p
front('recipe',txt_recipe,2.3,1.67,seed=50,curl=.04)
@thing('label',el=16,az=-18,paper=True)
def label_():
    def lb(): p=Pg(1240,760,'#f3ead0',seed=109,age=.3); P=[(0,0)]; p.rect(40,40,1200,720,o='#b03a3a',w=9,r=34); p.t(300,120,'Name:',84,PLAY,'#5a2420'); p.line([(300,350),(1130,350)],'#5a2420',5,.8); p.t(300,430,'Date:',84,PLAY,'#5a2420'); p.t(560,430,'today',128,ILKA,'#1f3f9a'); p.line([(300,600),(1130,600)],'#5a2420',5,.8); p.oval(140,380,62,c='#b0803c'); a=np.asarray(p.im).copy(); y,x=np.mgrid[0:760,0:1240]; a[...,3]=np.where((np.hypot(x-140,y-380)<40)|(x+y<150)|(x+(760-y)<150),0,a[...,3]); p.im=Image.fromarray(a); return p
    with at(rz=-8): page(sheet('labelp',lb),2.2,1.348,seed=51,curl=.03,wr=.006,corner=.03,alpha=True); tube([(-.86,.0,.05),(-1.05,.22,.12),(-1.30,.52,.10),(-1.02,.92,.02),(-.60,.98,.0)],.022,cloth('#b9402f',160.)); tube([(-.86,.0,-.03),(-1.10,.10,-.08),(-1.42,.40,-.05),(-1.22,.86,.0),(-.72,1.10,.0)],.022,cloth('#b9402f',160.))

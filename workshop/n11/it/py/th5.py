# the pictures for the new story: a hospital worker, a bite, blood that heals, a father who gave his child away
import inspect; import th1,th2,th3,th4,pers; from th4 import *; T={}
def thing(name,el=18,az=-26,paper=False,**k):
    def w(f): T[name]=(f,dict(el=el,az=az),paper,k); return f
    return w
def front(name,f,w=1.56,h=2.13,el=8,az=0,**k):
    kk={q:k.pop(q) for q in('amb','key','rim') if q in k}; T[name]=(lambda:page(sheet(name,f),w,h,**k),dict(el=el,az=az),True,kk)
def paper(name,f,**k): front(name,f,**{'el':12,'az':-16,**k})
def redo(mod,fn,pairs=(),**over): # an old picture with other words in it
    s=inspect.getsource(getattr(mod,fn))
    for a,b in pairs: assert a in s,(fn,a); s=s.replace(a,b)
    d={**mod.__dict__,**over}; exec(s,d); return d[fn]
def again(name,mod,f): T[name]=(f,)+tuple(mod.T[name][1:])

INK='#23304e'
def txt_letter(): # torn in the middle: every line goes on on the other side
    p=Pg(1100,830,'#f1e6cc',seed=11,age=.45); y=56
    for a,b in (('You came to work and','never went home.'),('We found you','on the floor.'),('You were so cold, but','you were alive.'),('I held','your hand.'),('Whatever they tell','you tomorrow,'),('do not','forget this.')): p.t(541,y,a,57,HAND,INK,'ra',rough=.3,sw=1); p.t(559,y,b,57,HAND,INK,rough=.3,sw=1); y+=106
    p.t(900,690,'I.',104,HAND,INK,sw=1); return p.folds(H=(.5,),V=(.5,))
front('letter',txt_letter,2.2,1.66,curl=.06,folds=(.5,),vfolds=(.5,),seed=3)

def txt_photo():
    p=Pg(1000,760,'#efe9da',seed=17,age=.35); a=np.asarray(Image.open(S+'n12/p/ph/am0.png').convert('RGB').resize((900,600),Image.LANCZOS)).astype(np.float32)/255; a=np.clip(a/np.array([.66,.56,.62]),0,1.6)**.72*.92; y=np.linspace(0,1,600)[:,None,None]; a=a*(1.06-.16*y)+np.array([.05,.06,.08])*(1-y); b=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6)).convert('RGBA')
    for f,x,y0,s in((pers.ilka(),402,64,540),(pers.before(),-32,38,570)):
        q=np.asarray(f.resize((s,s),Image.LANCZOS)).astype(np.float32).copy(); q[...,:3]=np.clip((q[...,:3]/255)**.86*1.12,0,1)*255; sh=Image.fromarray(q.astype(np.uint8),'RGBA'); L=Image.new('RGBA',b.size,(0,0,0,0)); L.paste(sh,(x,y0),sh); k=Image.new('RGBA',b.size,(20,18,30,0)); k.putalpha(L.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.42))); b.alpha_composite(k); b.alpha_composite(L)
    p.paste(tone(b,1.02,1.05,.12,'#fff0d8'),50,46); p.t(486,706,'night',62,HAND,'#2a3350','rm'); p.t(514,706,'shift',62,HAND,'#2a3350','lm'); return p
front('photo',txt_photo,2.1,1.6,curl=.05,seed=6,rough=.35,coat=.4,trans=0.,wr=.006,back='#e8e4da')

def staff(bg): # the picture from his staff card
    f=pers.before(0); b=Image.new('RGBA',f.size,bg); b.alpha_composite(f); return b.crop((28,72,404,448)).resize((560,560),Image.LANCZOS).convert('RGB')
def txt_poster(uv=0):
    p=Pg(760,1080,'#efe3c6' if not uv else '#5a249c',seed=19,age=.45 if not uv else .2); ink='#2a2420' if not uv else '#12062e'; p.t(380,96,'MISSING',150,SANS,ink,'mm',sp=8); f=tone(staff((196,204,206,255)),1.25,1.05,.75,'#ffe6c0') if not uv else tone(staff((120,120,130,255)),1.05,1.1,1.,'#c06aff'); p.rect(118,186,642,710,c=ink); p.paste(f,130,198,500,500)
    if not uv: p.t(380,790,'NOT DANGEROUS',92,SANS,ink,'mm',sp=3); p.line([(84,806),(262,776)],'#c01c1c',17,.92,rough=.5); p.line([(90,776),(256,808)],'#c01c1c',14,.92,rough=.5); p.t(380,900,'Have you seen this man?',44,TYPE,ink,'mm'); p.t(380,960,'Tell the voice.',44,TYPE,ink,'mm')
    else: [p.t(380,788+i*66,l,56,ILKA,'#ffffff','mm',al=1.,rough=0,sw=1) for i,l in enumerate(('Somebody helps him.','It is a nurse.','She lives on a roof.','Find her.'))]
    return p.folds(H=(.5,),V=(.5,))
paper('poster',lambda:txt_poster(0),w=1.5,h=2.13,folds=(.5,),vfolds=(.5,),seed=5); paper('posterUV',lambda:txt_poster(1),w=1.5,h=2.13,folds=(.5,),vfolds=(.5,),seed=5,glow=1.35)

again('diaryN',th1,redo(th1,'diaryN',[("'I drink ten bags every night.'","'Three weeks ago I was a bus driver. Now I have teeth.'"),("'And every night I dream the memories of somebody else.'","'And at night I dream of a hospital.'"),('s=138','s=132')]))
def txt_rep(n):
    p=Pg(760,1040,'#ece9de',seed=33+n,age=.35); p.t(60,60,'REPORT',84,SANS,'#22242a'); p.t(700,72,'page %d'%n,48,TYPE,'#22242a','ra'); p.line([(60,166),(700,166)],w=5)
    if n==1: p.t(60,214,'Fresh, the',88,TYPE,'#22242a'); p.t(60,314,'blood heals.',88,TYPE,'#1f8a3c'); p.line([(60,474),(110,474),(130,420),(152,540),(176,452),(196,474),(700,474)],'#1f8a3c',7); p.t(60,560,'After three',88,TYPE,'#22242a'); p.t(60,660,'days ...',88,TYPE,'#22242a'); [p.line([(60,q),(60+w,q)],'#22242a',9,.32) for q,w in((820,620),(864,560),(908,640),(952,300))]
    else: p.t(60,206,'... it does not',74,TYPE,'#22242a'); p.t(60,292,'heal any more.',74,TYPE,'#a3202a'); p.t(60,378,'It only makes',74,TYPE,'#22242a'); p.t(60,464,'hungry.',74,TYPE,'#a3202a'); p.line([(60,580),(700,574)],'#22242a',4,.5); [p.t(64,620+i*96,l,98,ILKA,'#1f3f9a') for i,l in enumerate(('Nobody tell the','machines. They will','not stop anyway.'))]; p.line([(64,924),(560,912)],'#1f3f9a',7)
    return p
paper('rep1',lambda:txt_rep(1),seed=9); paper('rep2',lambda:txt_rep(2),seed=10); again('report',th1,redo(th1,'report',txt_rep=txt_rep))

def kid(p,x,y,k,top,leg,skin='#f3cda6',hair='#4a2f1c',eyes='#2a2a2a',L=(-78,-120),R=(78,-120),smile=1,beard=0,long=0,skirt=0,cape=None): # a figure like a child draws it; (x,y) between the feet
    C=p.crayon; q=lambda *P:[(x+a*k,y+b*k) for a,b in P]; w=max(9,int(17*k))
    if cape: C(q((-40,-196),(40,-196),(74,-20),(-74,-20)),cape,w,.95,True)
    if skirt: C(q((-34,-150),(34,-150),(58,-54),(-58,-54)),leg,w,.95,True); C(q((-16,-54),(-17,-6)),skin,int(13*k)); C(q((16,-54),(17,-6)),skin,int(13*k))
    else: C(q((-17,-96),(-22,-8)),leg,int(26*k)); C(q((17,-96),(22,-8)),leg,int(26*k))
    C(q((-34,-4),(-14,-4)),'#2a2422',int(15*k)); C(q((14,-4),(34,-4)),'#2a2422',int(15*k)); C(q((-32,-192),(32,-192),(37,-92),(-37,-92)),top,w,.95,True)
    for s,h in((-1,L),(1,R)): C(q((s*30,-180),h),top,int(20*k)); C(q(h,(h[0]+1,h[1]+1)),skin,int(21*k))
    if long: C(q((-40,-262),(-46,-196)),hair,int(17*k)); C(q((40,-262),(46,-196)),hair,int(17*k))
    C(circle(40*k,x,y-238*k),skin,w,.95,True); p.crayon(circle(43*k,x,y-238*k),'#2a2422',max(5,int(6*k)),.8); C(q((-42,-250),(-30,-280),(0,-292),(30,-280),(42,-250)),hair,int(19*k))
    for s in(-1,1): C(q((s*16,-246),(s*16+1,-245)),eyes,int(13*k))
    if beard: C(q((-34,-222),(-22,-200),(0,-190),(22,-200),(34,-222)),'#2a2422',int(12*k)); C(q((-6,-196),(0,-178),(6,-196)),'#9a9a9a',int(11*k))
    C(q((-15,-222),(0,-214 if smile else -229),(15,-222)),'#c0303a',max(5,int(7*k)))
def big(p,tx,x,y,s,step,cols): # big letters, every one in another colour
    for i,q in enumerate(tx): p.t(x,y,q,s,KID,cols[i%len(cols)],rough=.5,sw=3) if q!=' ' else 0; x+=step if q!=' ' else step*.55
RAIN=('#d8232c','#f2641e','#f0b818','#4f9a4a','#2d7fd0','#7a4bc8','#e0569a')
def txt_draw():
    p=Pg(900,760,'#f6f2e6',seed=41,age=.18); C=p.crayon; C([(0,548),(900,540),(900,584),(0,588)],'#5fae4c',18,.8,True)
    C([(470,150),(840,150),(840,540),(470,540)],'#cfe6f6',22,.5,True); C(circle(52,808,78),'#f6bf1c',14,.95,True); [C([(808+70*math.cos(a),78+70*math.sin(a)),(808+104*math.cos(a),78+104*math.sin(a))],'#f6a11c',10) for a in np.arange(12)/12*TAU]
    kid(p,140,556,1.42,'#2f6fc4','#2f6fc4',hair='#1c1820',eyes='#d8101c',R=(66,-128),L=(-64,-96),beard=1); kid(p,338,556,1.42,'#8d9097','#6f727a',skin='#a9adb0',hair='#5a5d63',eyes='#f4f4f4',L=(-66,-128),R=(62,-92),smile=0)
    C([(420,330),(500,330)],'#f2641e',18); C([(474,296),(512,330),(474,364)],'#f2641e',18)
    kid(p,672,556,1.42,'#d8232c','#2f4f9a',hair='#6a4020',L=(-84,-236),R=(84,-236)); big(p,'THANK YOU',72,590,158,92,RAIN); return p
paper('draw',txt_draw,w=2.1,h=1.77,az=-12,seed=12,curl=.08)
def txt_draw2():
    p=Pg(900,760,'#f6f2e6',seed=105,age=.18); C=p.crayon; C([(0,640),(900,620),(900,760),(0,760)],'#5fae4c',20,.8,True); C(circle(150,450,238),'#f9d24a',20,.95,True); [C([(450+186*math.cos(a),238+186*math.sin(a)),(450+(268 if i%2 else 236)*math.cos(a),238+(268 if i%2 else 236)*math.sin(a))],'#f6a11c',15) for i,a in enumerate(np.arange(18)/18*TAU)]
    for x,k,t,l,s,h,z,o in((74,1.0,'#2d7fd0','#3a3f4a','#d9a47a','#2a1a12',0,0),(192,1.12,'#e0569a','#e0569a','#f3cda6','#c98a2a',1,1),(716,1.10,'#4f9a4a','#6a4020','#8a5a38','#1c1410',0,0),(828,1.0,'#f2641e','#7a4bc8','#f3cda6','#7a3a1c',1,1)): kid(p,x,690,k,t,l,skin=s,hair=h,skirt=z,long=o,L=(-62,-134),R=(62,-134))
    kid(p,450,702,1.62,'#26242e','#26242e',hair='#1c1820',eyes='#d8101c',L=(-92,-150),R=(92,-150),beard=1,cape='#c23a3a'); kid(p,300,716,.70,'#7a4bc8','#2f4f9a',hair='#e8c050',L=(-60,-200),R=(54,-190)); kid(p,592,716,.70,'#f0b818','#d8232c',skin='#b87a50',hair='#2a1a12',skirt=1,long=1,L=(-54,-190),R=(60,-200)); return p
paper('draw2',txt_draw2,w=2.1,h=1.77,az=-12,seed=49,curl=.08)

again('visitOn',th2,redo(th2,'visitOn',[("p.t(400,190,'VISITOR',84,TYPE,'#2b2a33','mm'); p.t(400,350,'You',190,ILKA,'#1f3f9a','mm',sw=2); p.t(400,520,'wants to',104,ILKA,'#1f3f9a','mm'); p.t(400,620,'help',120,ILKA,'#1f3f9a','mm')","p.t(400,236,'teeth marks',84,TYPE,'#2b2a33','mm'); p.t(400,322,'on the neck.',84,TYPE,'#2b2a33','mm'); p.t(400,462,'He does',130,ILKA,'#1f3f9a','mm',sw=1); p.t(400,584,'not turn!',146,ILKA,'#c01c1c','mm',sw=2); p.line([(200,660),(604,646)],'#c01c1c',9)")]))
def scr_lap(on):
    p=Pg(1100,700,'#0b1420',clean=True); p.rect(0,0,1100,84,c='#1c3350'); p.t(36,14,'PLAN OF THE VOICE',50,SANS,'#bfe0ff'); [p.oval(1060-i*44,42,12,c=c) for i,c in enumerate(('#ff5f56','#ffbd2e','#27c93f'))]
    for i,(a,b) in enumerate((('TASK 1','keep the ambulances full'),('TASK 2','keep the volunteer alive'),('TASK 3','stop when all are healthy'))): p.rect(36,122+i*184,1064,284+i*184,c='#132640',r=18); p.t(66,136+i*184,a,56,SANS,'#5cc8ff' if i<2 else '#ff5a66'); p.t(66,206+i*184,b,58,SANS,'#eef6ff')
    p.rect(560,502,1044,572,c='#5a1420',r=14); p.t(802,536,'not finished yet',56,SANS,'#ff9aa2','mm'); return p
again('laptopOn',th2,lambda f=redo(th2,'laptop',scr_lap=scr_lap):f(1)); again('mcard',th2,redo(th2,'mcard',[("'412',200","'64',230"),("'pictures',84","'GB',96")]))
again('camOn',th2,lambda f=redo(th2,'camera_',[("face('me').transpose(Image.ROTATE_90).resize((560,560))","nap()"),("'NIGHT 412',74","'PICTURE 28,804',70")],nap=lambda:(lambda b:(b.alpha_composite(pers.asleep()),b.crop((60,70,418,428)).convert('RGB').transpose(Image.ROTATE_90).resize((560,560),Image.LANCZOS))[1])(Image.new('RGBA',(448,448),(60,64,70,255)))):f(1))
paper('test2',lambda f=redo(th3,'txt_test',[("'The same patient'","'He only got more'")]):f(2),seed=37,alpha=True)
txt_wall=redo(th3,'txt_wall',[("(('It is not',150),('a sickness.',150),('It is the same blood,',92),('only too old',104),('and too much.',104))","(('The man with',112),('the red eyes',124),('bit my brother.',104),('Now he knows',116),('my name again!',108))"),("(0,150,290,410,530)[i]","(0,134,262,420,548)[i]"),("'#f2efe6','mm'","'#ff4a3c' if i==1 else '#f2efe6','mm'"),("rough=1.1","rough=.5,sw=1")])
again('wall',th3,redo(th3,'wall_',txt_wall=txt_wall)); again('chip',th3,redo(th3,'chip',[("'412'","'V-1'")]))
again('wreckOn',th3,lambda f=redo(th3,'dronewreck',[("'woke up again'","'is awake'"),("'memory removed'","'memory: empty'"),("'ATTEMPT 412',100","'DO NOT TELL HIM WHY',90")]):f(1))
again('remoteOn',th4,lambda f=redo(th4,'remotec',[("('RUNS ONLY','STRAIGHT ON.','CANNOT STOP','1 LOCK OPEN')","('TOO STRONG','FOR ONE MAN','20 PAIRS OF HANDS','= 1 LOCK OPEN')"),("106 if i<3 else 100","(104,104,88,100)[i]")]):f(1))

def txt_paint(on):
    p=Pg(800,1000,'#1a1512',clean=True); n=field(800,1000,30,3)[...,None]; m=field(800,1000,6,4)[...,None]; y,x=np.mgrid[0:1000,0:800]; a=np.array([.20,.13,.07])*(1.1+.25*n)+np.exp(-(np.hypot(x-330,y-300)/330)**2)[...,None]*np.array([.26,.16,.07]); p.im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).convert('RGBA'); p.d=ImageDraw.Draw(p.im)
    p.poly([(20,1000),(70,650),(200,540),(470,540),(590,650),(640,1000)],'#0d0b0d',1.,blur=3); c=pers.drac().resize((640,640),Image.LANCZOS); q=np.asarray(c).astype(np.float32).copy(); yy,xx=np.mgrid[0:640,0:640]; f=(q[...,:3]/255)**.88; l=(f@[.3,.59,.11])[...,None]; f=f*.60+l*np.array([1.,.82,.58])*.52; q[...,:3]=f.clip(0,1)*255; q[...,3]*=np.clip((625-yy)/70,0,1); p.paste(Image.fromarray(q.astype(np.uint8),'RGBA'),20,20)
    a=np.asarray(p.im).astype(np.float32).copy(); a[...,:3]*=(1+.07*m)*(1+.05*field(800,1000,2,9)[...,None]); r=np.random.default_rng(2); p.im=Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA'); p.d=ImageDraw.Draw(p.im); [p.line([(r.uniform(0,560),r.uniform(0,1000)) for _ in range(2)],'#120c08',1,.35,wob=8) for i in range(20)]
    # the cradle: fresh colours, painted much later
    p.lay(lambda d,L:d.ellipse((400,470,800,930),fill=(8,5,4,255)),34,.62); G=lambda P,c,b=2.:p.poly(P,c,1.,blur=b); arc=lambda x0,x1,y0,d,n=20:[(x0+(x1-x0)*t,y0+d*4*t*(1-t)) for t in np.linspace(0,1,n)]
    G([*arc(424,780,884,44),*arc(424,780,860,44)[::-1]],'#7a3a18'); G([(452,664),(760,664),(722,886),(490,886)],'#b8642c'); [p.line([(452+i*44+ (6-i)*0,668),(490+i*33.2,884)],'#8a4418',6,.9) for i in range(1,7)]; G([(440,650),(772,650),(772,680),(440,680)],'#d8843c'); p.line([(446,654),(768,654)],'#f4b468',5,.9)
    G([(452,656),(446,560),(478,498),(542,476),(604,496),(618,560),(612,656)],'#c8702e'); G([(496,656),(492,580),(514,536),(556,522),(596,540),(606,590),(602,656)],'#5a2412'); p.line([(452,600),(446,560),(478,498),(542,476),(604,496),(618,560),(614,610)],'#f0a858',8,.95)
    G([(516,656),(530,618),(574,606),(640,616),(700,630),(752,652),(752,662),(516,662)],'#f4efe2'); G([(596,652),(620,626),(690,632),(744,652),(738,742),(700,760),(660,742),(624,764),(598,744)],'#d8303c'); p.line([(600,744),(624,762),(660,740),(700,758),(738,742)],'#f6c860',7,.95); G(circle(34,556,612),'#f0c8a4'); p.line([(540,610),(550,614)],'#6a3a28',4,.9); p.line([(560,614),(570,610)],'#6a3a28',4,.9); p.line([(548,626),(556,630),(564,626)],'#b04a40',4,.9); p.line([(536,588),(552,578),(572,584)],'#3a2418',7,.9)
    a=np.asarray(p.im).astype(np.float32).copy(); w=np.clip((np.where(y>470,1,0)*np.where(x>420,1,0)),0,1)[...,None]; a[...,:3]*=1+w*(.055*field(800,1000,2,19)[...,None]+.05*field(800,1000,9,5)[...,None]+.10-.34*np.clip((x-560)/300,0,1)[...,None]-.16*np.clip((y-700)/250,0,1)[...,None]); p.im=Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA'); p.d=ImageDraw.Draw(p.im)
    p.t(230,948,'1476',84,PLAY,'#d9b060','mm'); return p
again('paintOn',th4,lambda f=redo(th4,'painting',txt_paint=txt_paint):f(1))

@thing('rose',el=20,az=-12)
def roses(): # one for every year, each with a card
    R=redo(th4,'rose',[("'#7a1a26'","'#5e1420'"),("'#5a121c'","'#48121c'")])
    for x,y,z,ry,rz,k in((-.62,-.10,-.62,30,34,.86),(.66,-.14,-.70,-40,-74,.86),(-.22,.10,-.95,70,4,.84),(.24,.02,-.34,-20,-40,.92),(0,0,.12,0,-14,1.)):
        with at(x,y,z,0,ry,rz,k): R()
    def card(): p=Pg(720,440,'#f3e8cc',seed=77,age=.5); p.rect(20,20,700,420,o='#a3202a',w=6,r=10); p.t(360,140,'Happy',170,ILKA,'#5a1420','mm',sw=1); p.t(360,300,'birthday.',170,ILKA,'#5a1420','mm',sw=1); return p
    th_=cloth('#a3202a')
    for x,y,z,rx,ry,rz,k,s in((.42,-.74,.86,-8,8,-7,1.,(.10,-.10,.40)),(-.78,-.84,.66,-12,-14,12,.86,(-.50,-.20,.10))):
        with at(x,y,z,rx,ry,rz,k): page(sheet('hbd',card),.98,.60,seed=int(9+x*10),curl=.03,wr=.004,corner=.04,thick=.012)
        tube([s,((s[0]+x)/2,max(s[1],y+.3*k)+.10,(s[2]+z)/2+.05),(x-.40*k,y+.26*k,z+.02)],.012,th_)

def txt_calc():
    p=Pg(1100,900,'#f1efe2',seed=103,age=.35); [p.line([(i*55,0),(i*55,900)],'#7aa0c8',2,.35) for i in range(21)]; [p.line([(0,i*55),(1100,i*55)],'#7aa0c8',2,.35) for i in range(17)]; b='#1f3f9a'; r='#c01c1c'
    [p.t(44,34+i*96,l,96,ILKA,b) for i,l in enumerate(('To heal the','whole city','I need'))]; p.t(150,460,'5',240,ILKA,r,'mm',sw=4); p.t(360,470,'litres.',130,ILKA,r,'mm'); [p.t(44,590+i*96,l,96,ILKA,b) for i,l in enumerate(('That is all','the blood'))]; p.line([(44,790),(420,780)],b,6,.8,wob=2)
    p.t(590,34,'he has.',96,ILKA,b); p.line([(590,146),(1060,140)],b,5,.7,wob=2); [p.t(590,170+i*88,l,83,ILKA,b) for i,l in enumerate(('But the blood of','the highest lord:'))]; p.t(820,440,'x 100',190,ILKA,r,'mm',sw=4); p.t(590,560,'Then one glass',90,ILKA,b); p.t(590,646,'is enough!',104,ILKA,r,sw=1)
    L=[(944,752),(956,872),(1032,872),(1044,752)]; p.poly([(949,796),(956,872),(1032,872),(1039,796)],r,.85); p.line(L,b,7,.9); return p
front('calc',txt_calc,2.2,1.8,seed=48,curl=.05)
DRAG=[(8,72),(13,65),(24,63),(28,53),(23,41),(27,27),(18,12),(28,11),(37,24),(48,20),(43,8),(58,8),(63,20),(75,17),(87,24),(92,38),(99,50),(84,52),(85,40),(78,30),(68,31),(61,43),(83,60),(68,62),(80,79),(62,73),(65,95),(46,71),(42,59),(38,66),(37,74),(48,87),(33,80),(24,84),(14,80)] # the small dragon of the family, y up
def txt_birth():
    p=Pg(760,1040,'#e2cc9c',seed=121,age=.95); k='#2a1810'; r='#8f1420'; p.rect(34,34,726,1006,o=r,w=5,r=4); p.rect(48,48,712,992,o='#b8862e',w=3,r=4)
    p.rect(72,76,236,240,c=r,r=4); p.rect(82,86,226,230,o='#e8c060',w=4,r=3); p.t(154,158,'A',170,PIR,'#f0cc70','mm'); p.t(256,86,'child was',86,PIR,k); p.t(256,172,'born tonight,',78,PIR,k); p.t(72,262,'a human child.',88,PIR,k); p.t(72,356,'His name is',88,PIR,k); p.t(470,344,'Vlad.',118,PIR,r,sw=1); p.line([(72,484),(688,484)],'#b8862e',4,.8)
    p.t(72,502,'Father:',76,PIR,k); p.t(72,580,'Lord Draculea',122,PIR,r,sw=1); f=font(PIR,122); q=f.getlength('Lord Dr')+f.getlength('a')*.52; p.line([(72+q-19,612),(72+q-9,626),(72+q+9,626),(72+q+19,612)],r,7,.95,rough=0)
    p.para(72,726,630,'The child was given to strangers in the same night. Nobody may ever tell him.',55,PIR,lead=1.14,c=k); p.poly([(640+(x-52)*.80,944-(y-50)*.80) for x,y in DRAG],r,.9)
    return p.tear('l',.965,.014,4).folds(H=(.5,))
paper('birth',txt_birth,w=1.56,h=2.13,el=10,az=-14,seed=52,curl=.07,alpha=True,corner=.16)

def crownm(k=7.6,dust=.35): # Drăculea's crown, the same shape as on his head (crown.py)
    T8=PI/4; big_=lambda a:(np.abs((np.asarray(a)+T8)%(2*T8)-T8)<.45); fl=lambda y:1+1.05*np.asarray(y,float)
    def top(a): q=np.abs((np.asarray(a,float)+T8/2)%T8-T8/2); return .015+np.where(big_(a),.070,.040)*np.clip(1-q/.37,0,1)**1.12
    def el(a,y,o=0.): f=fl(y); return ((.106+o)*f*np.sin(a)*k,(.0065*np.cos(a)+y)*k,(.131+o)*f*np.cos(a)*k)
    st=metal('#3a4150',.30,wear=.55,wc='#aab4c8',dirt=dust); gd=gold(.2); rb=solid('#c00616',.05,coat=1.,spec=.9,emit='#ff1020',es=.12,var=.02)
    grid(lambda u,v:el(TAU*u,-.022+v*(top(TAU*u)+.022)),512,20,st,thick=.004*k); A=np.linspace(0,TAU,400,endpoint=False); W=lambda a,y,o=0.:[tuple(float(c) for c in el(q,y(q) if callable(y) else y,o)) for q in a]
    tube(W(A,-.022,-.002),.0056*k,gd,closed=True,smooth=False); tube(W(A,.0125,.0014),.0034*k,gd,closed=True,smooth=False); tube(W(A,top,-.002),.0031*k,gd,closed=True,smooth=False,res=5)
    for i in range(8):
        a=i*T8; b=i%2==0; c=el(a,float(top(a))+.004,-.002); ball((.0082 if b else .0062)*k,gd,x=float(c[0]),y=float(c[1]),z=float(c[2])); yg,w,h,d=(.034,.0100,.0150,.0075) if b else (-.0045,.0072,.0072,.0055); c=el(a,yg,.0012); nrm=math.degrees(math.atan2(math.sin(a)/.106,math.cos(a)/.131))
        with at(float(c[0]),float(c[1]),float(c[2]),-6,nrm,0): ball(k,rb,k=(w,h,d)) if False else lathe([(math.sin(t)*w*k,-math.cos(t)*d*k) for t in np.linspace(0,PI,20)],rb,axis='z',smooth=80); torus(w*k*1.04,.0024*k,gd,z=.001*k)
        if b:
            for s in(-1,1): P=[el(a+s*e,y,.0016) for e,y in((.30,.020),(.20,.034),(.11,.052),(.03,.072))]; tube([tuple(float(q) for q in z) for z in P],.0012*k,gd,res=5)
thing('crown',el=20,az=-16)(crownm)
@thing('crowncase',el=30,az=-20)
def crowncase():
    w=wood('#6a3018','#2c120a',1.,.3,.7); v=velvet('#8f0c1e'); g=gold(.24); W,H,D=2.5,.62,1.9; t=.10
    for z in(-1,1): box(W,H,t,w,r=.02,z=z*(D-t)/2)
    for x in(-1,1): box(t,H,D-2*t,w,r=.02,x=x*(W-t)/2)
    box(W-t,.06,D-t,w,y=-H/2+.03)
    from PIL import Image as I_; M=I_.new('L',(960,720),0); d=ImageDraw.Draw(M); X=lambda x:480+x*400; Z=lambda z:360+z*400
    tops=[(-.80,-.20,.40),(-.42,-.44,.20),(0,-.60,0),(.42,-.44,-.20),(.80,-.20,-.40)]; pts=[(-.62,.52),(-.80,-.20),(-.50,.10),(-.42,-.44),(-.18,.06),(0,-.60),(.18,.06),(.42,-.44),(.50,.10),(.80,-.20),(.62,.52)]; d.polygon([(X(a),Z(b)) for a,b in pts],fill=255); d.rounded_rectangle((X(-.66),Z(.30),X(.66),Z(.56)),20,fill=255); [d.ellipse((X(a)-34,Z(b)-34,X(a)+34,Z(b)+34),fill=255) for a,b,_ in tops]
    M=np.asarray(M.filter(ImageFilter.GaussianBlur(9))).astype(float)/255
    from scipy.ndimage import map_coordinates as mc
    def bed(u,q): x=(u-.5)*(W-2*t); z=(.5-q)*(D-2*t); m=mc(M,[np.clip(360+z*400,0,719),np.clip(480+x*400,0,959)],order=1); e=np.clip((np.abs(u-.5)*2-.86)/.14,0,1)**2+np.clip((np.abs(q-.5)*2-.84)/.16,0,1)**2; return x,.21-.17*m-.09*e+.012*np.sin(x*9+z*5)*(1-m),z
    grid(bed,280,220,v)
    for x in(-1,1):
        for z in(-1,1): box(.26,.10,.26,g,r=.03,x=x*(W/2-.10),y=-H/2+.06,z=z*(D/2-.10)); box(.24,.05,.24,g,r=.02,x=x*(W/2-.10),y=H/2,z=z*(D/2-.10))
    box(.34,.26,.04,g,r=.05,y=.10,z=D/2+.02); cyl(.045,.03,solid('#120808',.6),axis='z',y=.12,z=D/2+.045,seg=24)
    with at(0,H/2+.02,-D/2+.02,rx=-14):
        box(W,1.62,.16,w,r=.03,y=.81,z=-.10); box(W-.24,1.38,.06,v,r=.05,seg=4,y=.81,z=-.005); [tube([(-W/2+.09,.06,.0),(-W/2+.09,1.56,.0),(W/2-.09,1.56,.0),(W/2-.09,.06,.0)],.022,g,closed=True,smooth=False)]
        for i,l in enumerate(('ONLY WHOEVER','DEFEATS THE','HIGHEST LORD','MAY WEAR IT')): text(l,.235,g,'cinzel',d=.014,y=1.19-i*.285,z=.03)
        [cyl(.05,.34,g,axis='x',x=x,y=0,z=.02) for x in(-.75,.75)]
@thing('bloodbag',el=6,az=-14)
def bloodbag(): sys.path.insert(0,S+'n12/py'); import bag5,kit; bag5.bag(kit)
@thing('outfit',el=20,az=-20)
def outfit(): # the bag from the shelter, open, with the new clothes in it
    l=leather('#7c3a1a',16.,.44,.55,'#c08048'); ld=leather('#3a1a10',16.,.46,.4,'#7a4a2a'); g=gold(.26); W,H,D=2.35,1.35,.95; box(W,H,D,l,r=.10,seg=5,taper=1.0); box(W-.16,.04,D-.16,velvet('#6a0a18'),y=H/2+.005)
    fr=[(-W/2+.03,H/2+.02,D/2-.03),(W/2-.03,H/2+.02,D/2-.03),(W/2-.03,H/2+.02,-D/2+.03),(-W/2+.03,H/2+.02,-D/2+.03)]; tube(fr,.055,g,closed=True,smooth=False)
    for x in(-1,1):
        for z in(-1,1): box(.24,.24,.24,g,r=.07,seg=4,x=x*(W/2-.08),y=-H/2+.09,z=z*(D/2-.08))
        box(.15,.92,.03,ld,r=.012,x=x*.80,y=-.16,z=D/2+.015); box(.25,.20,.05,g,r=.03,x=x*.80,y=.10,z=D/2+.035); box(.11,.09,.06,ld,r=.01,x=x*.80,y=.10,z=D/2+.045); [cyl(.018,.02,g,axis='z',x=x*.80,y=-.12-i*.12,z=D/2+.035,seg=16) for i in range(4)]
    torus(.26,.018,g,y=-.24,z=D/2+.005); plate([((x-52)*.0044,-.24+(y-50)*.0044) for x,y in DRAG],.03,g,b=.006,z=D/2+.015)
    # the cape: black, red inside, a high collar
    ck=cloth('#1b1a20',150.,.8,.5); rd=velvet('#a80f22'); sv=silver(.2); st=metal('#262b36',.24,wear=.45,wc='#97a1b8',dirt=.15); lb=leather('#17151a',22.,.32,.3,'#5a5260'); rb=solid('#c00616',.05,coat=1.,spec=.9,emit='#ff1020',es=.15,var=.02)
    def drape(x0,w,dn,o,ph,am=.035):
        def f(u,v): x=x0+(u-.5)*w*(1+.10*np.clip(v-.45,0,1)); s=v*(1.05+dn); up=np.clip(s,0,.42); ov=np.clip(s-.42,0,.26)/.26; d_=np.clip(s-.68,0,9); wav=am*np.sin(u*13+ph+1.2*v)+am*.5*np.sin(u*27+ph*2); y=H/2+.02+.10*np.sin(np.clip(s/.68,0,1)*PI)-d_-.02*ov; z=-.10+up*1.05+ov*.16+o+wav*np.clip(d_*4,0,1)+.02*np.sin(u*9+ph)*(1-ov); return x,y,z
        return f
    grid(drape(.52,.92,.42,.075,.6),50,60,rd,thick=.02); grid(drape(.52,.86,.36,.115,.6),50,60,ck,thick=.03); box(2.05,.20,.62,ck,r=.09,seg=4,y=H/2+.06,z=-.10)
    def coll(o,k=1.):
        def f(u,v): a=np.radians(52+u*256); e=np.abs(2*u-1); r=(.40+.22*v+.12*v*e**3)*k; return r*np.sin(a)*1.18,.02+v*(.52+.30*e**2.2)+o,-.10+r*np.cos(a)*.74
        return f
    with at(.52,H/2+.13,-.06,rx=4,ry=10): grid(coll(0,1.),64,24,ck,thick=.035); grid(coll(.006,.93),64,24,rd,thick=.012); [plate([((x-52)*.0030*q,(y-50)*.0030) for x,y in DRAG],.03,sv,b=.006,x=q*.40,y=.50,z=.36) for q in (-1,)]
    # the breastplate looks out of the bag: dark steel, golden edges, a red stone
    def bp(u,v,o=0.): u=np.asarray(u,float); v=np.asarray(v,float); q=2*u-1; hw=.47+.09*np.sin(v*PI*.95)-.05*v; h=1.16-.15*np.exp(-(q/.30)**4); return q*hw,v*h+.05*(1-v)*(q**2),.30*np.cos(q*PI*.5)**.8+.05*np.exp(-(q/.12)**2)*np.sin(v*PI)+o
    W3=lambda P,o:[tuple(float(c) for c in bp(u,v,o)) for u,v in P]; n=40; T01=np.linspace(0,1,n)
    with at(-.58,H/2-.14,-.04,-12,8,5):
        grid(bp,48,40,st,thick=.04); tube(W3([(t,0) for t in T01]+[(1,t) for t in T01[1:]]+[(1-t,1) for t in T01[1:]]+[(0,1-t) for t in T01[1:-1]],.012),.030,g,closed=True,smooth=False)
        for s in(-1,1):
            for P in(((.0,.70),(.16,.78),(.30,.72),(.32,.62),(.24,.58),(.20,.64)),((.0,.52),(.14,.42),(.30,.46),(.34,.56)),((.0,.86),(.10,.90),(.22,.88))): tube(W3([(.5+s*a,b) for a,b in P],.035),.016,g,res=5)
        c=bp(.5,.62,.03); ball(.075,rb,x=float(c[0]),y=float(c[1]),z=float(c[2]),k=(1.,1.25,.6)); torus(.088,.018,g,x=float(c[0]),y=float(c[1]),z=float(c[2])+.01,k=(1.,1.25)); [ball(.05,g,x=float(q[0]),y=float(q[1])-.03,z=float(q[2])) for q in(bp(.06,.93,.03),bp(.94,.93,.03))]
    # high boots
    for x,z,ry in((1.52,.42,24),(1.86,.10,38)):
        with at(x,-H/2,z,0,ry,0):
            lathe([(.0,.10),(.205,.10),(.20,.30),(.185,.50),(.215,.85),(.255,1.12),(.265,1.22),(.225,1.22),(.215,1.10),(.0,1.02)],lb,smooth=60); ball(.21,lb,y=.13,z=.20,k=(.98,.72,1.75)); ball(.215,solid('#1a1416',.6),y=.045,z=.20,k=(1.02,.24,1.78)); cyl(.19,.12,solid('#1a1416',.6),y=.06); torus(.262,.020,g,y=1.215,axis='y'); torus(.200,.030,ld,y=.42,axis='y'); box(.12,.10,.04,g,r=.02,y=.42,z=.205); torus(.215,.012,g,y=.86,axis='y'); [ball(.022,g,x=.10*q,y=.24,z=.36) for q in(-1,1)]
    tube([(-.30,H/2+.02,D/2+.02),(-.30,H/2-.18,D/2+.20),(.30,H/2-.18,D/2+.20),(.30,H/2+.02,D/2+.02)],.045,ld)
if __name__=='__main__': # looks at the sheets only: th5.py out.jpg name=function ...
    L=[('letter',txt_letter),('photo',txt_photo),('poster',txt_poster),('posterUV',lambda:txt_poster(1)),('rep1',lambda:txt_rep(1)),('rep2',lambda:txt_rep(2)),('draw',txt_draw),('draw2',txt_draw2),('lap',lambda:scr_lap(1)),('paint',lambda:txt_paint(1)),('calc',txt_calc),('birth',txt_birth),('wall',txt_wall)]; L=[q for q in L if len(sys.argv)<3 or q[0] in sys.argv[2:]]; o=Image.new('RGB',(5*400,(len(L)+4)//5*420),'#556')
    for i,(n,f) in enumerate(L): q=f().im.convert('RGBA'); q.thumbnail((392,412),Image.LANCZOS); o.paste(q,(i%5*400,i//5*420),q)
    o.save(sys.argv[1],quality=90)

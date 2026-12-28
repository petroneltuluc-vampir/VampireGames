# pictures and small things: drawn once, as flat colours + ink lines + height + gloss + glow; from that both styles
from mat import *; import mat; from PIL import ImageFilter
S2=2048; k=2; FONT=S+'ct/fonts/'; F=lambda f,s:ImageFont.truetype(FONT+f+'.ttf',int(s*k)); PF=S+'hv/w/tmp/f/'
def rgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in(0,2,4))
class Art: # 1024 x 1024 points, y downwards
    def __init__(s,bg='#000000'): s.c=Image.new('RGB',(S2,S2),bg); s.i=Image.new('L',(S2,S2),0); s.h=Image.new('L',(S2,S2),64); s.g=Image.new('L',(S2,S2),30); s.e=Image.new('L',(S2,S2),0); s.d=[ImageDraw.Draw(q) for q in(s.c,s.i,s.h,s.g,s.e)]
    def poly(s,P,col,h=None,g=None,e=None,ink=3):
        P=[(x*k,y*k) for x,y in P]; s.d[0].polygon(P,fill=col); s.d[1].polygon(P,fill=0)
        if ink: s.d[1].line(P+[P[0]],fill=255,width=int(ink*k),joint='curve')
        for d,v in((s.d[2],h),(s.d[3],g),(s.d[4],e if e is not None else 0)):
            if v is not None: d.polygon(P,fill=int(v))
    def rect(s,x0,y0,x1,y1,col,r=0,**q):
        if r: a=[(x1-r+r*math.cos(t),y1-r+r*math.sin(t)) for t in np.linspace(0,math.pi/2,6)]+[(x0+r-r*math.sin(t),y1-r+r*math.cos(t)) for t in np.linspace(0,math.pi/2,6)]+[(x0+r-r*math.cos(t),y0+r-r*math.sin(t)) for t in np.linspace(0,math.pi/2,6)]+[(x1-r+r*math.sin(t),y0+r-r*math.cos(t)) for t in np.linspace(0,math.pi/2,6)]; s.poly(a,col,**q)
        else: s.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],col,**q)
    def disc(s,x,y,r,col,ry=None,**q): ry=ry or r; s.poly([(x+r*math.cos(t),y+ry*math.sin(t)) for t in np.linspace(0,2*math.pi,48,endpoint=False)],col,**q)
    def line(s,P,col,w=3,h=None,ink=0):
        P=[(x*k,y*k) for x,y in P]; s.d[0].line(P,fill=col,width=int(w*k),joint='curve')
        if ink: s.d[1].line(P,fill=255,width=int(ink*k),joint='curve')
        if h is not None: s.d[2].line(P,fill=int(h),width=int(w*k),joint='curve')
    def text(s,x,y,t,f,size,col,ink=False,anchor='mm',h=None):
        if 'Ă' in t:
            a=t.index('Ă'); t=t.replace('Ă','A'); L=s.d[0].textlength; w=L(t,font=F(f,size)); x0=x*k-w/2+L(t[:a],font=F(f,size)); w1=L('A',font=F(f,size)); cx=x0+w1/2; r=size*k*.115; cy=y*k-size*k*.47
            s.d[0].arc([cx-r*1.15,cy-r,cx+r*1.15,cy+r],15,165,fill=col,width=max(2,int(size*k*.055)))
        s.d[0].text((x*k,y*k),t,font=F(f,size),fill=col,anchor=anchor)
        if ink: s.d[1].text((x*k,y*k),t,font=F(f,size),fill=255,anchor=anchor)
        if h is not None: s.d[2].text((x*k,y*k),t,font=F(f,size),fill=int(h),anchor=anchor)
    def fit(s,x,y,t,f,w,col,mx=200,**q):
        z=mx
        while z>8 and s.d[0].textlength(t,font=F(f,z))>w*k: z-=1
        s.text(x,y,t,f,z,col,**q)
    def pic(s,im,x,y,w,h,tone=None): # a finished picture (own portraits): real and comic
        a=im.convert('RGB').resize((int(w*k),int(h*k)),Image.LANCZOS); s.c.paste(a,(int(x*k),int(y*k))); s.d[1].rectangle([x*k,y*k,(x+w)*k,(y+h)*k],fill=0)
    def done(s,name,size,seed=1,wear=.10,over=None):
        q=lambda im:np.asarray(im.resize((N,N),Image.LANCZOS),np.float32)/255; f=q(s.c); f=np.where(f<=.04045,f/12.92,((f+.055)/1.055)**2.4).astype(np.float32); i=q(s.i); h=gaussian_filter(np.asarray(s.h,np.float32)/255,1.6); h=cv2.resize(h,(N,N),interpolation=cv2.INTER_AREA)*.020; g=q(s.g); e=q(s.e)
        a=pn(.02,1.,1.3,seed+500); b=pn(.003,.06,.8,seed+501); col=f*(1+wear*(.7*a+.5*b))[...,None]*carved(h,size[0],size[1],.55)[...,None]; col=mix(col,col*.30,np.clip(i,0,1)*.55); fl=f.copy(); ink=(i>.45)*1.
        if over: col,fl,ink=over(col,fl,ink)
        mat.save(name,col,h,g,fl,ink,size,glow=e)
def parch(A,x0,y0,x1,y1,c='#cdb98f',r=4,seed=1,h=80): # old paper with a torn edge
    q=np.random.default_rng(seed); P=[]
    for (ax,ay),(bx,by) in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))):
        n=14
        for i in range(n): t=i/n; P.append((ax+(bx-ax)*t+q.uniform(-r,r)*.6,ay+(by-ay)*t+q.uniform(-r,r)*.6))
    A.poly(P,c,h=h,g=10)
def face(n,comic): return Image.open(PF+n+('-k' if comic else '')+'.png').convert('RGBA')
def frame(A,x,y,w,h,b=26,gold='#a87c34'): # carved gold frame, seen from the front
    A.rect(x,y,x+w,y+h,gold,h=170,g=150); m=b*.45; A.rect(x+m,y+m,x+w-m,y+h-m,'#7a5624',h=120,g=130,ink=2); m=b*.75; A.rect(x+m,y+m,x+w-m,y+h-m,'#c4984a',h=190,g=160,ink=2)
    for cx,cy in((x+b*.55,y+b*.55),(x+w-b*.55,y+b*.55),(x+b*.55,y+h-b*.55),(x+w-b*.55,y+h-b*.55)):
        for a in range(4): t=a*math.pi/2+math.pi/4; A.disc(cx+b*.34*math.cos(t),cy+b*.34*math.sin(t),b*.30,'#c4984a',h=230,g=170,ink=2)
        A.disc(cx,cy,b*.22,'#8a6228',h=250,g=170,ink=2)
    for i in range(1,int(h/60)): yy=y+i*h/int(h/60); [A.disc(xx,yy,b*.18,'#d8ac5c',h=235,g=170,ink=2) for xx in(x+b*.42,x+w-b*.42)]
    for i in range(1,int(w/60)): xx=x+i*w/int(w/60); [A.disc(xx,yy,b*.18,'#d8ac5c',h=235,g=170,ink=2) for yy in(y+b*.42,y+h-b*.42)]
def portraits(name,L,seed): # four pictures in gold frames; L: (who, name plate, back colour)
    A=Art('#1a0f12'); cells=[]
    for i,(who,plate,bg) in enumerate(L): x=(i%2)*512; y=(i//2)*512; frame(A,x+4,y+4,504,504,62); A.rect(x+62,y+62,x+450,y+450,bg,h=60,g=90); A.rect(x+150,y+456,x+362,y+492,'#c4984a',h=200,g=170,ink=2); A.fit(x+256,y+474,plate,'cinzel',190,'#2a1a10',26); cells.append((who,x+62,y+62,388,bg))
    def over(col,fl,ink):
        for who,x,y,w,bg in cells:
            for comic in(0,1):
                im=face(who,comic); q=Image.new('RGBA',im.size,rgb(bg)+(255,)); g=np.asarray(q).astype(np.float32); yy,xx=np.mgrid[0:im.height,0:im.width]/im.height; v=1.15-1.0*np.hypot(xx-.5,yy-.42) if not comic else np.where(np.hypot(xx-.5,yy-.45)<.40,1.12,.72); g[...,:3]*=v[...,None]; q=Image.fromarray(np.clip(g,0,255).astype(np.uint8)); q.alpha_composite(im); a=np.asarray(q.convert('RGB').resize((w,w),Image.LANCZOS),np.float32)/255; a=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
                if comic: fl[y:y+w,x:x+w]=a; ink[y:y+w,x:x+w]=0; ink[y-3:y+w+3,x-3:x]=1; ink[y-3:y+w+3,x+w:x+w+3]=1; ink[y-3:y,x-3:x+w+3]=1; ink[y+w:y+w+3,x-3:x+w+3]=1
                else: # oil paint, a little dark and cracked with age
                    b=cv2.xphoto.oilPainting((np.clip(srgb(a),0,1)*255).astype(np.uint8),3,1) if hasattr(cv2,'xphoto') else (srgb(a)*255).astype(np.uint8); b=b.astype(np.float32)/255; b=np.where(b<=.04045,b/12.92,((b+.055)/1.055)**2.4); cr=np.abs(pn(.01,.06,.6,seed+x+y))[y:y+w,x:x+w]; b=b*np.array([1.0,.90,.74])*.92*(1-.30*ss(.05,.0,cr))[...,None]; col[y:y+w,x:x+w]=b
        return col,fl,ink
    A.done(name,(1.5,1.5),seed,.10,over)
@mat.mat
def pics1(): portraits('pics1',(('nero','LORD NERO','#3a2420'),('vesper','LORD VESPER','#26303a'),('grigore','LORD GRIGORE','#2e3426'),('varga','LORD VARGA','#3a1c26')),1)
def fig(A,x,y,s,c1,c2,skin,child=False,hair='#2a2024',crown=False): # small painted person: x middle, y feet, s height
    A.poly([(x-s*.17,y),(x-s*.15,y-s*.62),(x-s*.10,y-s*.80),(x+s*.10,y-s*.80),(x+s*.15,y-s*.62),(x+s*.17,y)],c1,h=70); A.poly([(x-s*.045,y-s*.78),(x+s*.045,y-s*.78),(x+s*.02,y-s*.45),(x-s*.02,y-s*.45)],c2,h=72,ink=2)
    A.disc(x,y-s*.885,s*.062,skin,ry=s*.082,h=74); A.poly([(x-s*.070,y-s*.87),(x-s*.072,y-s*.95),(x-s*.03,y-s*.99),(x+s*.03,y-s*.99),(x+s*.072,y-s*.95),(x+s*.070,y-s*.87),(x+s*.045,y-s*.935),(x-s*.045,y-s*.935)],hair,h=76,ink=2)
    for q in(-1,1): A.disc(x+q*s*.024,y-s*.885,s*.008,'#7a1420',ink=0)
    if crown: A.poly([(x-s*.066,y-s*.955),(x-s*.075,y-s*1.045),(x-s*.035,y-s*1.0),(x,y-s*1.065),(x+s*.035,y-s*1.0),(x+s*.075,y-s*1.045),(x+s*.066,y-s*.955)],'#d8a848',h=90,g=150,ink=2)
@mat.mat
def pics2():
    A=Art('#1a0f12'); frame(A,4,4,504,504,62); A.rect(62,62,450,450,'#2a1820',h=60,g=90); A.rect(150,456,362,492,'#c4984a',h=200,g=170,ink=2); A.fit(256,474,'DRĂCULEA','cinzel',190,'#2a1a10',26)
    # the torn family picture: he stands behind a child, the child's half is missing
    frame(A,516,4,504,504,50); A.rect(562,50,974,462,'#4a3428',h=60,g=60); A.rect(640,464,900,496,'#c4984a',h=200,g=170,ink=2); A.fit(700,481,'DRĂCULEA AND S','cinzel',104,'#2a1a10',20); A.poly([(756,464),(764,474),(752,482),(762,490),(756,497),(904,497),(904,463)],'#7a5624',h=120,g=130,ink=1.5)
    TEAR=[(884,46),(868,86),(890,120),(866,170),(884,214),(858,254),(878,292),(856,334),(878,376),(856,420),(872,466)]; A.poly(TEAR+[(980,466),(980,46)],'#b9a888',h=50,g=5); A.poly([(x+9,y) for x,y in TEAR]+[(980,466),(980,46)],'#2c221c',h=44,g=5,ink=0)
    # castle in the mountains
    A.rect(4,516,508,1020,'#7a5624',h=170,g=120); A.rect(36,548,476,988,'#38405c',h=70,g=60); A.rect(36,548,476,760,'#54506c',h=70,ink=0); A.disc(360,640,44,'#e8b48c',h=70,ink=2); A.poly([(36,800),(120,690),(180,760),(270,650),(360,770),(430,720),(476,780),(476,988),(36,988)],'#2c3448',h=72,ink=2); A.poly([(210,820),(210,690),(222,664),(234,690),(234,740),(262,740),(262,650),(278,612),(294,650),(294,740),(322,740),(322,700),(334,676),(346,700),(346,820)],'#1c2030',h=76,ink=2); [A.rect(x,y,x+7,y+13,'#ffca6a',e=130,ink=0) for x,y in((219,712),(274,668),(274,700),(331,716),(248,764),(300,764))]; A.poly([(36,988),(36,880),(160,820),(300,812),(400,850),(476,832),(476,988)],'#1a2422',h=74,ink=2); A.line([(250,988),(276,930),(262,880),(280,820)],'#5a5448',9)
    # wanted: the hero
    parch(A,524,520,1012,1016,'#cbb68a',seed=4); A.fit(768,566,'WANTED','cinzel',420,'#3a1a14',64); A.rect(632,606,904,878,'#6a5848',h=80,ink=3); A.fit(768,912,'He drinks alone.','special-elite',400,'#2a1c16',30); A.fit(768,950,'Reward: the best grave in town','special-elite',440,'#2a1c16',30); A.fit(768,990,'LORD DRĂCULEA','cinzel',300,'#7a1420',28); A.disc(560,556,8,'#7a1a1a',h=130,g=140,ink=2); A.disc(976,556,8,'#7a1a1a',h=130,g=140,ink=2)
    def over(col,fl,ink):
        # father (behind) and the left edge of the child
        m=Image.new('L',(N,N),0); ImageDraw.Draw(m).polygon([(563,51)]+[(x-2,min(max(y,51),461)) for x,y in TEAR]+[(563,461)],fill=255); m=np.asarray(m)>127
        for comic in(0,1):
            im=face('drac',comic).resize((400,400),Image.LANCZOS); q=np.zeros((N,N,4),np.uint8); yy,xx=np.mgrid[0:N,0:N]; v=np.clip(1.25-.0030*np.hypot(xx-740,yy-230),.4,1.3) if not comic else np.where(np.hypot(xx-740,yy-240)<165,1.1,.75); q[...,:3]=np.clip(np.array(rgb('#4a3428'))*v[...,None],0,255); q[...,3]=255; q=Image.fromarray(q); q.alpha_composite(im,(540,62)); z=Image.new('RGBA',(N*2,N*2),(0,0,0,0)); d=ImageDraw.Draw(z); e=lambda x0,y0,x1,y1,c:d.ellipse([x0*2,y0*2,x1*2,y1*2],fill=rgb(c)+(255,)); o=(rgb('#0c0a10')+(255,)); 
            if comic: d.ellipse([806*2,276*2,946*2,440*2],fill=o); d.ellipse([786*2,392*2,966*2,560*2],fill=o)
            e(790,396,962,556,'#24405c'); e(800,404,940,540,'#2f5478'); e(812,300,940,432,'#c8a88c'); e(826,312,936,420,'#dcbca0'); e(810,280,944,390,'#17131a'); e(828,290,920,350,'#2c2430')
            if not comic: z=Image.fromarray(cv2.GaussianBlur(np.asarray(z),(0,0),5))
            q.alpha_composite(z.resize((N,N),Image.LANCZOS)); a=np.asarray(q.convert('RGB'),np.float32)/255
            if not comic and hasattr(cv2,'xphoto'): a=cv2.xphoto.oilPainting((a*255).astype(np.uint8),3,1).astype(np.float32)/255
            a=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
            if comic: fl[m]=a[m]; ink[m]=0
            else: cr=np.abs(pn(.01,.06,.6,91)); col[m]=(a*np.array([1.,.88,.70])*(1-.32*ss(.05,.0,cr))[...,None])[m]
        for who,x,y,w,bg,sep in(('drac',62,62,388,'#2a1820',0),('me',634,608,268,'#8a7a60',1)):
            for comic in(0,1):
                im=face(who,comic); g=np.zeros((im.height,im.width,4),np.float32); yy,xx=np.mgrid[0:im.height,0:im.width]/im.height; v=1.25-1.0*np.hypot(xx-.5,yy-.42) if not comic else np.where(np.hypot(xx-.5,yy-.45)<.40,1.15,.75); g[...,:3]=np.array(rgb(bg))*v[...,None]; g[...,3]=255; q=Image.fromarray(np.clip(g,0,255).astype(np.uint8)); q.alpha_composite(im); a=np.asarray(q.convert('RGB').resize((w,w),Image.LANCZOS),np.float32)/255
                if sep: l=a.mean(-1,keepdims=True); l=np.clip((l-.08)*1.25,0,1); l=np.round(l*4)/4 if comic else l; a=l*np.array([.80,.70,.54])+(1-l)*np.array([.17,.11,.09])
                a=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
                if comic: fl[y:y+w,x:x+w]=a; ink[y:y+w,x:x+w]=0
                else: cr=np.abs(pn(.01,.06,.6,77+x))[y:y+w,x:x+w]; col[y:y+w,x:x+w]=a*np.array([1.,.92,.78])*(1-.28*ss(.05,.0,cr)*(1-sep))[...,None]
        return col,fl,ink
    A.done('pics2',(1.5,1.5),2,.10,over)
@mat.mat
def bits(): # books 0-400, rules board, radio, television, clock, letter box, label, notes, cooker, newspaper, keys of a piano, number plates
    A=Art('#241812'); r=np.random.default_rng(8); C=['#6a1c22','#2c3a52','#3a4a34','#7a5a2c','#4a2c1e','#5a4a5e','#8a7a5a','#2a2a30','#7a3a24','#33525a']
    for row in(0,1):
        x=2; y1=198+200*row
        while x<1020:
            w=r.uniform(16,44); w=min(w,1022-x); h=r.uniform(130,186); c=C[r.integers(len(C))]
            if r.random()<.06 and x<960: x+=r.uniform(20,40); continue
            A.rect(x,y1-h,x+w-1,y1,c,h=r.uniform(110,190),g=60,ink=2)
            for q in(.14,.80): A.rect(x+2,y1-h+h*q,x+w-3,y1-h+h*q+5,'#c09a50',h=200,g=130,ink=0)
            if w>26: A.rect(x+4,y1-h+h*.30,x+w-5,y1-h+h*.52,'#1c1418' if r.random()<.5 else '#c9b88e',h=196,ink=1.5)
            x+=w
    # house rules
    A.rect(2,404,318,798,'#4a2e1c',h=150,g=110); A.rect(18,420,302,782,'#d8c9a0',h=90,g=15); A.fit(160,452,'HOUSE RULES','cinzel',250,'#5a1418',40)
    for i,(a,b) in enumerate((('1.','Sleep by day.'),('2.','No garlic. No mirrors.'),('3.','Blood is shared.'),('4.','QUIET! The Keeper'),('','hears every step.'))): A.text(34,502+i*50,a,'special-elite',24,'#3a2018',anchor='lm'); A.fit(64+110,502+i*50,b,'special-elite',222,'#3a2018',27)
    A.line([(40,740),(280,740)],'#5a1418',3); A.fit(200,758,'The Keeper','permanent-marker',130,'#5a1418',22)
    # radio
    A.rect(324,404,702,622,'#5a3420',r=26,h=170,g=130); A.rect(346,426,540,600,'#a88a58',r=12,h=120,g=10); [A.line([(352+i*13,430),(352+i*13,596)],'#7a5c34',4,h=90) for i in range(15)]; A.rect(560,430,682,500,'#ffca70',r=6,h=130,g=170,e=150); [A.line([(568+i*12,440),(568+i*12,456+(i%3==0)*12)],'#4a2410',2) for i in range(10)]; A.line([(630,434),(630,496)],'#b01c1c',3); [A.disc(x,556,23,'#d8c49a',h=220,g=170) for x in(588,654)]; [A.line([(x,556),(x+9,540)],'#4a3420',4) for x in(588,654)]
    # television: snow on the screen
    A.rect(706,404,1022,622,'#3c2a20',r=16,h=170,g=120); A.rect(722,420,930,606,'#1a1a1c',r=22,h=100,g=150); A.rect(732,430,920,596,'#7c8a94',r=26,h=150,g=190,e=120); [A.disc(976,y,18,'#c8b890',h=220,g=150) for y in(446,496)]; [A.line([(950,540+i*12),(1004,540+i*12)],'#1c1410',4,h=80) for i in range(5)]
    # clock
    A.rect(322,626,518,822,'#241812',h=64,ink=0); A.disc(420,724,94,'#8a6228',h=190,g=150); A.disc(420,724,78,'#e0d4b4',h=130,g=120)
    for i in range(12): t=i*math.pi/6; A.line([(420+66*math.sin(t),724-66*math.cos(t)),(420+(54 if i%3 else 48)*math.sin(t),724-(54 if i%3 else 48)*math.cos(t))],'#241812',5 if i%3==0 else 3,ink=3)
    A.line([(420,724),(420-26,724-26)],'#1a1010',8,ink=6); A.line([(420,724),(420-6,724-56)],'#1a1010',5,ink=4); A.disc(420,724,7,'#7a1a1a',ink=2)
    # letter box
    A.rect(522,626,678,822,'#5e6a5a',h=150,g=110); A.rect(534,638,666,810,'#6c7a68',h=175,g=110,ink=2); A.rect(552,656,648,674,'#141210',h=60,g=30,ink=2); A.rect(560,690,640,716,'#d8cba8',h=185,ink=2); A.disc(600,764,11,'#b8964c',h=210,g=170,ink=2); A.line([(600,758),(600,772)],'#241812',4)
    # label of the blood bags
    A.rect(682,626,838,822,'#e8e2d4',h=110,g=90); A.poly([(760,648),(784,690),(780,712),(760,722),(740,712),(736,690)],'#b01c28',h=120,ink=2); A.fit(760,752,'BLOOD','fjalla-one',120,'#b01c28',44); A.fit(760,790,'type 0 · fresh','special-elite',136,'#3a2a2a',24)
    # notes on the refrigerator
    A.rect(842,626,1022,822,'#cfcabb',h=100,g=110,ink=0); A.poly([(856,640),(930,646),(924,730),(852,722)],'#e8d47a',h=116); A.text(890,672,'buy','permanent-marker',22,'#3a2018'); A.text(888,700,'plasters','permanent-marker',19,'#3a2018'); A.poly([(944,650),(1010,640),(1016,744),(950,752)],'#e4dcc8',h=116); A.fit(981,676,'day shift:','special-elite',58,'#3a2018',18); A.fit(983,704,'nobody','permanent-marker',56,'#7a1420',22); A.disc(890,646,8,'#b01c28',h=170,g=150,ink=2); A.disc(978,650,8,'#2c4a7a',h=170,g=150,ink=2); A.poly([(868,744),(936,750),(930,812),(862,806)],'#d8b8a8',h=116); A.fit(900,778,'IOU 1 bag','permanent-marker',60,'#3a2018',19)
    # cooker
    A.rect(2,802,318,1022,'#d0cabc',h=130,g=140); [A.disc(36+i*48,834,15,'#2a2624',h=200,g=110,ink=2) for i in range(6)]; A.rect(26,864,294,1006,'#c0b9a8',r=8,h=160,g=140,ink=2); A.rect(56,904,264,982,'#1c1614',r=8,h=110,g=180,ink=2); A.rect(48,878,272,890,'#8a8478',h=220,g=170,ink=2)
    # newspaper
    parch(A,326,828,596,1020,'#c9bea2',r=3,seed=9); A.fit(461,850,'THE NIGHT POST','unifrakturcook',240,'#1c1414',34); A.fit(461,880,'A CITY WITHOUT SLEEP','fjalla-one',236,'#1c1414',30); A.rect(340,900,452,968,'#8a8274',h=80,ink=2); A.disc(396,934,22,'#c8bca0',ink=2)
    [A.line([(462,904+i*11),(584,904+i*11)],'#6a6254',3) for i in range(10)]; [A.line([(340,978+i*11),(452,978+i*11)],'#6a6254',3) for i in range(4)]
    # piano keys: two octaves, repeated
    A.rect(600,826,1022,922,'#e4dcc4',h=150,g=170)
    for i in range(14):
        x=600+i*422/14; A.line([(x,826),(x,922)],'#3a2a20',2,h=60,ink=2)
        if i%7 in(0,1,3,4,5): A.rect(x+20,826,x+40,884,'#17120f',h=230,g=180,ink=2)
    # number plates of the flats
    for i,t in enumerate('123456'): x=602+i*70; A.rect(x,928,x+66,1020,'#b08a40',r=8,h=180,g=170); A.rect(x+6,934,x+60,1014,'#2c3e5a',r=6,h=150,g=170,ink=2); A.text(x+33,974,t,'cinzel',58,'#f0e6c8',h=180)
    A.done('bits',(1.33,1.33),3)
@mat.mat
def bits2(): # the page about the child (the clue behind the Keeper), blood bag, box, keyboard of the porter, day calendar, window pane with curtain light
    # framed on dark velvet: the page from the old book (painted with n11/it/py/th5.py txt_birth, kept as ho/tex/birthpage.png)
    A=Art('#241812'); A.rect(0,0,640,640,'#3c0d16',h=60,g=14,ink=0); A.rect(16,16,624,624,'#a8782c',h=80,g=150,ink=3); A.rect(24,24,616,616,'#430f19',h=60,g=14,ink=3)
    pg=Image.open(S+'ho/tex/birthpage.png').convert('RGBA'); w=430; h=w*pg.height/pg.width; x=(640-w)/2; y=(640-h)/2; al=np.asarray(pg.resize((int(w*k),int(h*k)),Image.LANCZOS)); X,Y=int(x*k),int(y*k); m=Image.fromarray(al[...,3])
    page=(x,y,x+w,y+h); sh=Image.new('L',(S2,S2),0); sh.paste(m,(X+8,Y+12)); sh=sh.filter(ImageFilter.GaussianBlur(9)); s_=Image.new('RGB',(S2,S2),'#12050a'); A.c.paste(s_,(0,0),sh.point(lambda v:int(v*.75))); q=pg.convert('RGB').resize((int(w*k),int(h*k)),Image.LANCZOS); A.c.paste(q,(X,Y),m); A.d[2].rectangle([X,Y,X+w*k,Y+h*k],fill=92); A.d[3].rectangle([X,Y,X+w*k,Y+h*k],fill=12)
    e=np.asarray(m)>127; ed=e&~(cv2.erode(e.astype(np.uint8),np.ones((5,5),np.uint8))>0); A.i.paste(Image.fromarray((ed*255).astype(np.uint8)),(X,Y)); A.d[:]=[ImageDraw.Draw(v) for v in(A.c,A.i,A.h,A.g,A.e)]
    for qx in(60,580): # two golden pins with ribbons
        for qy in(60,580): A.disc(qx,qy,13,'#d8ac5c',h=150,g=190,ink=2)
    # blood bag, front (x 640-830, y 0-300) and back
    for x0,lab in((640,1),(832,0)):
        A.rect(x0,0,x0+190,300,'#241812',ink=0); A.rect(x0+12,16,x0+178,284,'#c8a8a4',r=22,h=100,g=190); A.rect(x0+20,64,x0+170,276,'#8e0f1c',r=18,h=190,g=215,ink=2); A.line([(x0+34,84),(x0+34,250)],'#c8404a',7); A.rect(x0+78,18,x0+112,38,'#2a1a1a',r=8,h=70,ink=2)
        if lab: A.rect(x0+48,112,x0+142,214,'#e8e2d4',r=6,h=220,g=90,ink=2); A.poly([(x0+95,124),(x0+108,146),(x0+104,158),(x0+95,162),(x0+86,158),(x0+82,146)],'#b01c28',ink=1.5); A.fit(x0+95,184,'BLOOD','fjalla-one',78,'#b01c28',30)
    # calendar, porter's key cupboard, drawer front, wardrobe mirror (dark), cloth with stitches
    A.rect(640,304,830,560,'#ddd2b4',h=110,g=20); A.rect(640,304,830,350,'#7a1420',h=120,ink=2); A.fit(735,328,'OCTOBER','fjalla-one',160,'#f0e2c0',34); [A.line([(640,350+i*35),(830,350+i*35)],'#6a5a48',2) for i in range(1,6)]; [A.line([(640+i*27.1,350),(640+i*27.1,560)],'#6a5a48',2) for i in range(1,7)]; [A.line([(644+i*27.1,356+j*35),(662+i*27.1,380+j*35)],'#a8202a',4,ink=2) for j in range(6) for i in range(7) if j*7+i<30]
    A.rect(836,304,1022,560,'#4a2e1c',h=150,g=110); A.rect(848,316,1010,548,'#2c4436',h=90,g=10,ink=2)
    for j in range(4):
        for i in range(5): x=864+i*32; y=336+j*56; A.disc(x,y,4,'#c8a050',h=200,g=170,ink=2)
    for i,j in((0,0),(3,1),(1,2)): x=864+i*32; y=336+j*56; A.disc(x,y+12,8,'#c8a050',h=190,g=180,ink=2); A.line([(x,y+18),(x,y+40)],'#c8a050',5,h=190,ink=0); A.line([(x,y+38),(x+7,y+38)],'#c8a050',4,h=190)
    # drawers and doors of furniture (4 fields): x 0-640, y 640-1024
    A.rect(0,640,316,1024,'#5e3822',h=130,g=120)
    for j in range(4): y=652+j*92; A.rect(14,y,302,y+82,'#6e4228',h=185,g=130,ink=2.5); [A.disc(x,y+41,9,'#c8a050',h=250,g=190,ink=2) for x in(92,224)]
    A.rect(322,640,634,1024,'#5e3822',h=130,g=120)
    for i in(0,1):
        x=334+i*148; A.rect(x,652,x+140,1012,'#6e4228',h=170,g=130,ink=2.5); A.rect(x+20,676,x+120,988,'#5a3420',h=130,g=130,ink=2.5); A.disc(x+(126 if i==0 else 14),832,8,'#c8a050',h=250,g=190,ink=2)
    # box (cardboard) and wooden crate
    A.rect(640,566,830,790,'#a07a4c',h=120,g=12); A.rect(716,566,754,790,'#c0a070',h=135,g=80,ink=2); A.poly([(664,700),(686,700),(686,740),(664,740)],'#7a1a1a',ink=1.5); A.text(790,726,'0-','fjalla-one',42,'#5a3a24')
    A.rect(836,566,1022,790,'#7a5a3a',h=110,g=20); [A.rect(838,570+i*44,1020,608+i*44,'#8a6844',h=165,g=25,ink=2) for i in range(5)]; [A.rect(x,568,x+22,788,'#6a4c30',h=215,g=25,ink=2) for x in(838,998)]
    # floor drain / vent grille and stairs sign
    A.rect(640,796,830,1022,'#5a5a56',h=150,g=110); [A.rect(656,812+i*25,814,826+i*25,'#100e10',h=40,g=20,ink=2) for i in range(8)]
    A.rect(836,796,1022,1022,'#d8c9a0',h=110,g=20); A.fit(929,836,'STAIRS','fjalla-one',150,'#5a1418',50); A.fit(929,880,'locked at night','special-elite',160,'#3a2018',30); A.fit(929,920,'Key: ask the','special-elite',150,'#3a2018',28); A.fit(929,950,'Keeper. Quietly.','special-elite',160,'#3a2018',28); A.poly([(900,980),(960,980),(960,972),(980,990),(960,1008),(960,1000),(900,1000)],'#5a1418',ink=2)
    fp=Image.open(S+'ho/tex/birthflat.png').convert('RGBA'); c_=N/1024
    def over(col,fl,ink): # comic style: the clean page without stains, so that no patches appear in steps of light
        x0,y0,x1,y1=[int(round(v*c_)) for v in page]; r=np.asarray(fp.resize((x1-x0,y1-y0),Image.LANCZOS),np.float32)/255; a=r[...,3:]; c=np.where(r[...,:3]<=.04045,r[...,:3]/12.92,((r[...,:3]+.055)/1.055)**2.4); fl[y0:y1,x0:x1]=fl[y0:y1,x0:x1]*(1-a)+c*a; return col,fl,ink
    A.done('bits2',(1.33,1.33),4,over=over)
if __name__=='__main__':
    for n in (sys.argv[1:] or ['pics1','pics2','bits','bits2']): mat.R[n]()

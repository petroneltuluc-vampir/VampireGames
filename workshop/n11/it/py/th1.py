from kit import *; from pap import *; import pap
T={}
def thing(name,el=18,az=-26,paper=False,**k):
    def w(f): T[name]=(f,dict(el=el,az=az),paper,k); return f
    return w
def sheet(name,f,**k): # a picture painted once
    p=pap.IMG+name+'.png'; f().save(name); return name+'.png'
# ---- night 1
@thing('bank',el=16,az=-30)
def bank():
    b=plastic('#27303c',.42); box(1.05,2.1,.30,b,r=.13,seg=6); box(.96,1.9,.31,solid('#1b222c',.55,bump=.12,bs=220.),r=.10,seg=5)
    for i in range(4): cyl(.040,.02,glow('#3aa0ff',9.),axis='z',x=-.24+i*.16,y=-.72,z=.158)
    text('POWER',.17,solid('#8fa0b4',.4),'fjalla-one',d=.006,y=.40,z=.158); text('20 h',.12,solid('#5f7084',.4),'fjalla-one',d=.006,y=.20,z=.158)
    plate([(.02,.36),(-.13,-.06),(-.01,-.06),(-.05,-.40),(.14,.07),(.02,.07)],.012,solid('#ffc23a',.35),b=.003,x=0,y=-.26,z=.160)
    box(.34,.07,.13,metal('#3c4148',.3),r=.02,y=1.04); c=plastic('#15171b',.5); tube([(0,1.05,0),(0,1.35,.02),(.32,1.52,.10),(.72,1.30,.20),(.84,.72,.26),(.78,.18,.30),(.80,-.22,.30)],.045,c); box(.17,.30,.11,c,r=.04,x=.80,y=-.32,z=.30); box(.10,.16,.045,metal('#c9ccd2',.25),r=.012,x=.80,y=-.54,z=.30)
def scr_phone(on):
    p=Pg(560,1180,'#05070a' if not on else '#0a141c',clean=True)
    if on:
        p.rect(0,0,560,1180,c='#0c1a22'); p.rect(0,0,560,150,c='#12303a'); p.oval(70,82,34,c='#48c98a'); p.t(125,52,'The nurse',46,SANS,'#eafff2'); p.t(40,190,'1 voice message',34,SANS,'#7fb7a4')
        p.rect(36,240,524,350,c='#16323c',r=40); p.poly([(76,268),(76,322),(122,295)],'#7dffb4'); r=np.random.default_rng(4); [p.rect(150+i*13,295-h,158+i*13,295+h,c='#7dffb4',r=4) for i,h in enumerate((8+34*np.abs(np.sin(np.arange(27)*.7))*r.uniform(.4,1,27)).astype(int))]
        for y,h,w,tx in((400,150,430,'You switched\nit on!'),(585,150,470,'I am a nurse. I\nknew you.'),(770,200,480,'Do not talk to\nthe voice about\nme.')): p.rect(36,y,36+w,y+h,c='#1f7a55',r=36); p.t(66,y+26,tx,46,SANS,'#f2fff8',lead=1.14)
        p.rect(36,1040,524,1130,c='#10262e',r=44); p.t(76,1062,'...',46,SANS,'#6f9c90')
    r=np.random.default_rng(8); cx,cy=430,300
    for i in range(17): # cracks
        a=i/17*TAU+r.uniform(-.15,.15); P=[(cx,cy)]; L=r.uniform(200,900); s=0
        while s<L: s+=r.uniform(30,90); a+=r.uniform(-.22,.22); P.append((P[-1][0]+math.cos(a)*70,P[-1][1]+math.sin(a)*70))
        p.line(P,c='#dfe9ee' if not on else '#e9fff6',w=3 if i%3 else 4,al=.75 if not on else .55,rough=.6)
        if i%2: q=r.uniform(60,260); p.line([(cx+math.cos(a+t)*q,cy+math.sin(a+t)*q) for t in(-.5,-.2,.1,.4)],c='#dfe9ee',w=2,al=.5,rough=.5)
    return p
def phone(on):
    box(1.12,2.3,.15,metal('#5a5f68',.3),r=.07,seg=6); box(1.075,2.255,.155,plastic('#050607',.18,coat=.6),r=.06,seg=5); im=sheet('scr_phone%d'%on,lambda:scr_phone(on))
    flatpic(im,1.02,2.16,z=.0815,glow=1.5 if on else 0.,rough=.10,coat=1.,bump=0); [box(.02,.22,.05,metal('#5a5f68',.3),r=.008,x=.565,y=y) for y in(.52,.24)]
thing('phone',el=14,az=-28)(lambda:phone(0)); thing('phoneOn',el=14,az=-28)(lambda:phone(1))
def txt_letter():
    p=Pg(760,1040,'#f1e6cc',seed=11,age=.45); y=70; 
    for l in ('You came to us and said:','take my blood.','Nobody forced you.','I was there.','I held your hand.','','Whatever they tell you','tomorrow,','do not forget this.'): p.t(70,y,l,62,HAND,'#23304e',rough=.35); y+=88
    p.t(560,890,'I.',96,HAND,'#23304e'); return p.folds(H=(.335,.665),V=(.5,))
@thing('letter',el=12,az=-16,paper=True)
def letter(): page(sheet('letter',txt_letter),1.56,2.13,curl=.06,folds=(.335,.665),vfolds=(.5,),seed=3)
# ---- others for the test
@thing('box',el=26,az=-32)
def steelbox():
    m=solid('#4d6a63',.5,0.,wear=1.,bump=.05); s=metal('#9a9ea4',.35); box(2.3,1.05,1.5,m,r=.09,seg=4); box(2.36,.30,1.56,m,r=.09,seg=4,y=.52); [box(.10,1.40,1.60,s,r=.03,x=x,y=.02) for x in(-.86,.86)]
    box(.34,.40,.08,s,r=.03,y=.30,z=.80); cyl(.055,.03,iron(),axis='z',y=.36,z=.845); box(.035,.12,.03,iron(),r=.01,y=.29,z=.845); tube([(-.36,.70,.0),(-.36,.86,.0),(.36,.86,.0),(.36,.70,.0)],.045,s,smooth=False); text('DRONE',.24,solid('#e8d9b0',.5),'fjalla-one',d=.006,x=0,y=-.08,z=.756); text('SERVICE',.17,solid('#e8d9b0',.5),'fjalla-one',d=.006,x=0,y=-.31,z=.756)
@thing('tape',el=30,az=-22)
def tape():
    with at(rx=-52):
        c=plastic('#2b2a30',.35); box(2.4,1.5,.26,c,r=.05); 
        def lab(): p=Pg(1000,560,'#f3e2b8',seed=5,age=.3); p.rect(0,0,1000,86,c='#c23a3a'); p.t(40,14,'A',62,SANS,'#fff3dc'); p.t(120,18,'60',52,SANS,'#fff3dc'); p.line([(40,196),(960,196)],'#8a6a50',2,.6); p.t(500,150,'For the one who wakes up',68,MARK,'#24304a','mm'); return p
        flatpic(sheet('tape',lab),2.14,1.0,y=.16,z=.1325,rough=.55); box(1.12,.40,.03,plastic('#15151a',.2),r=.05,y=.02,z=.135); box(.52,.24,.032,clear(.3),r=.02,y=.02,z=.142)
        for x in(-.40,.40): cyl(.135,.05,plastic('#e9e4d8',.4),axis='z',x=x,y=.02,z=.135); cyl(.085,.055,plastic('#0c0c0e',.5),axis='z',x=x,y=.02,z=.136); [box(.03,.05,.02,plastic('#e9e4d8',.4),r=.005,x=x+.07*math.cos(a),y=.02+.07*math.sin(a),z=.160) for a in np.arange(6)/6*TAU]
        plate([(-.80,-.74),(.80,-.74),(.70,-.42),(-.70,-.42)],.10,c,b=.02,z=.12); [cyl(.045,.02,metal('#8d9096',.35),axis='z',x=x,y=y,z=.135) for x in(-1.1,1.1) for y in(-.65,.65)]; [cyl(.06,.02,plastic('#050506',.6),axis='z',x=x,y=-.62,z=.172) for x in(-.45,.45)]
@thing('key4',el=16,az=-14)
def key4():
    with at(rz=38):
        b=brass(.3,wear=0); torus(.36,.085,b,y=.92,k=(1.,1.)); torus(.17,.05,b,y=.92+.02); lathe([(0,.60),(.13,.60),(.15,.56),(.10,.50),(.14,.44),(.10,.38),(.085,.34),(.080,-.95),(.10,-.98),(.10,-1.06),(0,-1.08)],b); plate([(0,-.52),(.42,-.52),(.42,-.66),(.26,-.66),(.26,-.72),(.42,-.72),(.42,-.90),(.32,-.90),(.32,-.82),(.20,-.82),(.20,-.92),(0,-.92)],.09,b,b=.015)
    tube([(-.60,.98,.02),(-.80,.95,.16),(-.98,.62,.16),(-.86,.30,.12)],.018,cloth('#b9402f'),smooth=True)
    def tag(): p=Pg(420,640,'#e6d2a4',seed=21,age=.5); p.oval(210,64,26,c='#120d0c'); p.oval(210,64,38,o='#b0803c',w=10); p.t(210,250,'DOOR',104,SANS,'#3a2420','mm'); p.t(210,420,'4',230,SANS,'#8f1c1c','mm'); return p
    with at(-.84,-.18,.12,rz=-8,ry=6): page(sheet('tag4',tag),.72,1.08,curl=.03,wr=.004,thick=.02)
@thing('candleOn',el=14,az=-20)
def candleOn(): candle(1)
def candle(on):
    w=solid('#141116',.35,coat=.5,sss=.0,dirt=.2,var=.2); r=np.random.default_rng(3); P=[(.44+.012*math.sin(i*1.7),-1.05+i*.1) for i in range(19)]
    lathe([(0,-1.05),(.44,-1.05)]+P[1:]+[(.40,.80),(.30,.74),(.10,.70),(0,.70)],w,fx=lambda a,i:1+.02*math.sin(3*a+i*.4)); [tube([(.445*math.sin(a),.80,.445*math.cos(a)),(.462*math.sin(a),.80-l*.5,.462*math.cos(a)),(.462*math.sin(a),.80-l,.462*math.cos(a))],.045,w,rad=[.7,.8,1.6]) for a,l in((.86,.42),(-.92,.8),(1.3,.95),(-1.45,.62),(2.2,.6),(.05,.22),(-.45,.16))]
    lathe([(0,-1.20),(.78,-1.20),(.84,-1.16),(.86,-1.02),(.80,-.98),(.76,-1.06),(0,-1.08)],iron(.4)); torus(.16,.045,iron(.4),x=.98,y=-1.08); g=glow('#ffb040',7.) if on else solid('#2b2530',.4)
    for i,l in enumerate(('FOUR','HAVE TO','BURN')):
        for j,q in enumerate(l):
            a=(j-(len(l)-1)/2)*.215+.04; 
            with at(.448*math.sin(a),.30-i*.33,.448*math.cos(a),ry=math.degrees(a)): text(q,.205,g,'cinzel',d=.012)
    tube([(0,.68,0),(.01,.84,.01),(.04,.94,.0)],.022,solid('#0b0908',.9))
    if on: lathe([(0,.86),(.07,.90),(.125,1.02),(.12,1.14),(.075,1.30),(.03,1.44),(0,1.54)],glow('#ff6a08',1.25),smooth=80); lathe([(0,.88),(.05,.94),(.075,1.04),(.045,1.18),(0,1.30)],glow('#ffd458',2.4),smooth=80,z=.10); l=bpy.data.lights.new('f','POINT'); l.energy=60; l.color=(1.,.55,.18); l.shadow_soft_size=.12; o=bpy.data.objects.new('f',l); bpy.context.collection.objects.link(o); o.location=B((0,1.15,.35))
thing('candle',el=14,az=-20)(lambda:candle(0))
@thing('jar',el=14,az=-20)
def jar():
    g=glass('#eef7f2',.01,1.18); P=[(0,-1.0),(.70,-1.0),(.80,-.94),(.82,-.80),(.82,.42),(.76,.62),(.60,.74),(.58,.92)]; lathe(P,clear(.10,.04)); lathe([(.60,.80),(.65,.80),(.65,.86),(.60,.86)],clear(.35,.05)); lathe([(0,.90),(.66,.90),(.68,.94),(.68,1.10),(.64,1.14),(0,1.14)],solid('#b8433a',.4,wear=.7)); r=np.random.default_rng(5); C=['#ffd76a','#ff8fa0','#8fd0ff','#a7e59a','#fff0d2','#ffb067','#c9a4ff']
    for i in range(46):
        a=r.uniform(0,TAU); q=.62*math.sqrt(r.uniform(0,1)); y=-.86+1.25*(i/46)+r.uniform(-.05,.05)
        with at(q*math.sin(a),y,q*math.cos(a),r.uniform(-70,70),r.uniform(0,360),r.uniform(-50,50)): box(r.uniform(.26,.40),r.uniform(.16,.26),.035,solid(C[i%7],.8,var=.06,dirt=.5),r=.012,seg=2)
    def lab(): p=Pg(700,420,'#fff6e0',seed=9,age=.25); p.rect(16,16,684,404,o='#c8574a',w=8,r=30); p.t(350,150,'I wish for',108,KID,'#2d5fa8','mm'); p.t(350,280,'a dog',130,KID,'#c23a3a','mm'); return p
    im=pmat(sheet('jarlab',lab),rough=.8); grid(lambda u,v:(.832*np.sin((u-.5)*1.25),-.42+(v-.5)*.62,.832*np.cos((u-.5)*1.25)),30,4,im)
def front(name,f,w=1.56,h=2.13,el=8,az=0,**k): # a sheet seen from the front (it is torn in the middle)
    kk={q:k.pop(q) for q in('amb','key','rim') if q in k}; T[name]=(lambda:page(sheet(name,f),w,h,**k),dict(el=el,az=az),True,kk)
def paper(name,f,**k): front(name,f,**{'el':12,'az':-16,**k})
T['letter']=(T['letter'][0],dict(el=8,az=0),True,{})
@thing('bracelet',el=24,az=-10)
def bracelet():
    def lab(): p=Pg(1100,420,'#f4f6f4',seed=2,clean=True); p.rect(0,0,1100,70,c='#2a6fb0'); p.t(40,8,'CITY HOSPITAL',46,SANS,'#ffffff'); p.t(40,96,'VOLUNTEER 1',120,SANS,'#1c2430'); p.t(40,250,'Blood type: unknown',62,SANS,'#1c2430'); p.barcode(640,110,400,110,seed=4); p.t(700,250,'0000-0001',62,SANS,'#b02430'); p.t(40,335,'Night 0',50,TYPE,'#4a5866'); return p
    b=solid('#e4ebe8',.35,coat=.5,var=.03); K=(1.0,.72); a=math.radians(58); f=lambda a0,a1,r:(lambda u,v:(r*K[0]*np.sin(a0+(a1-a0)*u),(v-.5)*.62,r*K[1]*np.cos(a0+(a1-a0)*u)))
    grid(f(a,TAU-a,1.),90,4,b,thick=.03); grid(f(-a,a,1.0),60,4,pmat(sheet('bracelet',lab),rough=.35,coat=.6,back='#dfe6e3',bump=.03),thick=.03)
    for s in(-1,1): cyl(.07,.06,plastic('#c9d3d2',.3),axis='z',x=.0+s*.14,y=0,z=-.74)
def txt_list():
    p=Pg(760,1040,'#eceae0',seed=13,age=.35); p.t(60,56,'DELIVERY LIST',74,SANS,'#22242a'); p.line([(60,150),(700,150)],w=5); y=176
    for i,(a,b) in enumerate((('AMBULANCE','BAGS'),('1  North','10'),('2  Market','10'),('3  Station','10'),('4  Park','10'),('5  Church','10'),('6  River','10'),('7  Tower','10'))): p.t(70,y,a,44 if i else 38,TYPE,'#22242a'); p.t(690,y,b,44 if i else 38,TYPE,'#22242a','ra'); y+=62; p.line([(60,y-8),(700,y-8)],w=2,al=.5)
    p.t(70,y+22,'Refill every minute.',50,TYPE,'#a3202a'); p.t(70,y+150,'Signed: ............',44,TYPE,'#22242a'); p.stamp(560,y+205,112,'AUTO','MACHINE 01','#6a2fb0'); return p.folds(H=(.5,))
paper('list',txt_list,folds=(.5,),seed=4)
# ---- night 2
def txt_photo():
    p=Pg(1000,760,'#efe9da',seed=17,age=.35); W,H=900,600; im=Image.new('RGB',(W,H)); a=np.zeros((H,W,3)); y=np.linspace(0,1,H)[:,None,None]; a[:]=np.array([.22,.30,.44])*(1-y)+np.array([.62,.56,.50])*y; im=Image.fromarray((a*255).astype(np.uint8)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((60,70,840,470),26,fill='#d9dcda'); d.rectangle((60,300,840,352),fill='#b8242c'); d.rectangle((90,110,300,260),fill='#26313f'); d.rectangle((640,110,810,260),fill='#26313f'); d.rectangle((415,120,485,250),fill='#b8242c'); d.rectangle((385,150,515,220),fill='#b8242c'); d.ellipse((110,400,260,550),fill='#17181b'); d.ellipse((640,400,790,550),fill='#17181b'); d.rectangle((0,540,W,H),fill='#4b4640'); im=im.filter(ImageFilter.GaussianBlur(4)).convert('RGBA')
    from cut import cutout
    for n,x,co in(('me',88,(38,52,84)),('ilka',428,None)):
        f=np.asarray(cutout(n).resize((400,400),Image.LANCZOS)).astype(np.float32).copy(); f[...,:3]=np.clip((f[...,:3]/255)**.80*1.22,0,1)*255
        if co: # a plain jacket instead of the armour, and no red eyes: this was before the end
            red=(f[...,0]>f[...,1]*1.7)&(np.mgrid[0:400,0:400][0]<200); f[...,:3][red]=f[...,:3][red].mean(-1,keepdims=True)*np.array([.75,.6,.5])
        f=Image.fromarray(f.astype(np.uint8),'RGBA')
        if co: L=Image.new('RGBA',(400,480),(0,0,0,0)); q=ImageDraw.Draw(L); q.polygon([(8,480),(26,340),(92,284),(150,262),(196,330),(246,262),(306,284),(374,340),(392,480)],fill=co+(255,)); q.polygon([(150,262),(196,330),(246,262),(226,250),(166,250)],fill=(226,222,214,255)); q.line([(196,330),(196,480)],fill=(22,30,52,255),width=5); q.polygon([(150,262),(196,330),(160,352),(126,280)],fill=(48,64,100,255)); q.polygon([(246,262),(196,330),(234,352),(270,280)],fill=(48,64,100,255)); h=np.asarray(f).copy(); yy,xx=np.mgrid[0:400,0:400]; cutl=(yy>252)&((np.abs(xx-196)>66-(yy-252)*.55)); h[...,3][cutl]=0; L=L.filter(ImageFilter.GaussianBlur(.8)); L.alpha_composite(Image.fromarray(h)); f=L
        im.alpha_composite(f,(x,190))
    im=tone(im,1.02,1.05,.15,'#fff0d8'); p.paste(im,50,46); p.t(500,708,'the two of us',56,HAND,'#2a3350','mm'); return p
front('photo',txt_photo,2.1,1.6,curl=.05,seed=6,rough=.35,coat=.4,trans=0.,wr=.006,back='#e8e4da')
@thing('badge',el=12,az=-22)
def badge():
    def idc(): p=Pg(620,900,'#f2f4f4',seed=3,clean=True); p.rect(0,0,620,170,c='#1f7f8c'); p.t(180,42,'CITY',56,SANS,'#ffffff'); p.t(180,98,'HOSPITAL',44,SANS,'#d5f2f2'); p.rect(56,66,136,96,c='#ffffff'); p.rect(81,41,111,121,c='#ffffff'); p.paste(tone(face('ilka'),1.35,1.),135,200,350,350); p.t(310,618,'ILKA',120,SANS,'#1c2a30','mm'); p.t(310,718,'NIGHT SHIFT',62,SANS,'#1f7f8c','mm'); p.barcode(120,780,380,70); return p
    box(1.0,1.46,.05,plastic('#e8ecec',.3),r=.02); flatpic(sheet('badge',idc),.96,1.40,z=.027,rough=.28,coat=.8,bump=0); box(.30,.07,.06,solid('#0e1013',.6),r=.02,y=.655,z=.0); m=metal('#c4c8ce',.25); tube([(-.09,.66,.04),(-.09,.84,.04),(.09,.84,.04),(.09,.66,.04)],.018,m,smooth=False); box(.20,.24,.07,m,r=.03,y=.95); r=cloth('#1f6f8f',160.)
    for s in(-1,1): grid(lambda u,v:(s*.05+s*(.62*np.sin(v*2.2))*.75+(u-.5)*.14,1.04+v*.92-(v**3)*.18,.02+s*.05+.10*np.sin(v*3)),3,40,r,thick=.015)
    grid(lambda u,v:(-.46+.92*v,1.80+.10*np.sin(v*PI)+(u-.5)*.14,.03+.05*np.cos(v*PI)),3,30,r,thick=.015)
@thing('batt',el=18,az=-22)
def batt():
    def lab(): p=Pg(700,520,'#15181f',seed=3,clean=True); p.t(350,120,'NEW',110,SANS,'#ffb02e','mm'); p.t(350,265,'1.5 V',150,SANS,'#ffffff','mm'); p.t(350,420,'BATTERY',84,SANS,'#ffb02e','mm'); return p
    battery(.52,1.9,'#15181f','#d98a2b',sheet('batt',lab)); r=np.random.default_rng(5); ph=r.uniform(0,TAU,9); f=metal('#dfe3e8',.20,bump=.10,bs=20.)
    def V(u,v): a=u*TAU; w=sum(np.abs(np.sin((3+i)*a+ph[i]+v*(1.5+i*.6)))*(.6 if i<4 else .35) for i in range(9))/3.4; rad=.545+.050*w*(.4+.6*v)+.20*np.clip(v-.74,0,1)**1.2*2.2*(.5+w*.6); return rad*np.sin(a),-1.0+v*(.86+.10*np.sin(5*a+1)+.07*np.sin(11*a)),rad*np.cos(a)
    grid(V,220,40,f,thick=.01,smooth=20)
def torch(on):
    with at(rz=62,ry=0,rx=18):
        b=metal('#30343c',.32); k=solid('#17191d',.55,bump=.3,bs=60.); lathe([(0,-1.5),(.20,-1.5),(.25,-1.45),(.26,-1.30),(.22,-1.25),(.22,-.10),(.26,0),(.26,.10),(.42,.38),(.46,.44),(.46,.72),(.42,.74),(.405,.71),(.39,.60),(0,.60)],b); [torus(.225,.018,k,y=-1.12+i*.075,axis='y') for i in range(12)]; torus(.455,.03,metal('#c4c8ce',.2),y=.60,axis='y'); box(.12,.22,.07,solid('#8a2be2' if on else '#5a2f80',.35,emit='#9a3cff' if on else None,es=2. if on else 0),r=.03,z=.235,y=.02)
        lathe([(.40,.66),(.10,.45),(0,.45)],metal('#c9b8ff',.12)); cyl(.40,.03,glow('#a64dff',7.) if on else solid('#5a22b4',.35,spec=.3,emit='#5a14d0',es=1.5,dirt=0.),y=.70)
        if on: lathe([(.42,.74),(.58,1.10),(.74,1.45),(.86,1.72)],beamY('#a24dff',3.6),seg=64)
@cached
def beamY(c,s): # light that fades along y (Generated: 0 near, 1 far)
    g=G('beamy'); y=g.n('ShaderNodeSeparateXYZ',Vector=g.n('ShaderNodeTexCoord').outputs['Generated']).outputs['Y']; lw=g.n('ShaderNodeLayerWeight',Blend=.5).outputs['Facing']; k=g.mul(g.m('POWER',g.m('SUBTRACT',1.,y),1.3),g.map(lw,.95,.25,0,1,True)); e=g.n('ShaderNodeEmission',Color=col(c),Strength=s).outputs[0]; t=g.n('ShaderNodeBsdfTransparent').outputs[0]; return g.out(g.n('ShaderNodeMixShader',i0=g.mul(k,.42),i1=t,i2=e).outputs[0])
thing('lamp',el=16,az=-20,rim=.35)(lambda:torch(0)); thing('lampOn',el=16,az=-20,rim=.35)(lambda:torch(1))
def txt_poster(uv=0):
    p=Pg(760,1080,'#efe3c6' if not uv else '#5a249c',seed=19,age=.45 if not uv else .2); ink='#2a2420' if not uv else '#12062e'; p.t(380,96,'MISSING',150,SANS,ink,'mm',sp=8); f=tone(face('me'),1.25,1.05,.75,'#ffe6c0') if not uv else tone(face('me'),1.05,1.1,1.,'#c06aff'); p.rect(118,186,642,710,c=ink); p.paste(f,130,198,500,500)
    if not uv: p.t(380,790,'NOT DANGEROUS',92,SANS,ink,'mm',sp=3); p.line([(84,806),(262,776)],'#c01c1c',17,.92,rough=.5); p.line([(90,776),(256,808)],'#c01c1c',14,.92,rough=.5); p.t(380,900,'Have you seen this man?',44,TYPE,ink,'mm'); p.t(380,960,'Tell the voice.',44,TYPE,ink,'mm')
    else: [p.t(380,788+i*66,l,56,ILKA,'#ffffff','mm',al=1.,rough=0,sw=1) for i,l in enumerate(('Somebody helps him.','It is a nurse.','She lives on a roof.','Find her.'))]
    return p.folds(H=(.5,),V=(.5,))
paper('poster',lambda:txt_poster(0),1.5,2.13) if False else paper('poster',lambda:txt_poster(0),w=1.5,h=2.13,folds=(.5,),vfolds=(.5,),seed=5); paper('posterUV',lambda:txt_poster(1),w=1.5,h=2.13,folds=(.5,),vfolds=(.5,),seed=5,glow=1.35)
@thing('keyS',el=16,az=-14)
def keyS():
    with at(rz=40): m=metal('#c3c7cd',.24,wear=0); key(m,'trefoil',L=1.15,bits=((-.80,.30),(-.98,.20)),r=.07)
def drone2d(p,cx,cy,R,c='#3a3f4a',w=5):
    for a in(45,135,225,315):
        x,y=cx+R*.78*math.cos(math.radians(a)),cy+R*.62*math.sin(math.radians(a)); p.line([(cx,cy),(x,y)],c,w*1.6); p.oval(x,y,R*.34,R*.28,o=c,w=w); p.line([(x-R*.26,y+R*.05),(x+R*.26,y-R*.05)],c,w)
    p.oval(cx,cy,R*.30,R*.26,c='#e9e4d6',o=c,w=w); p.oval(cx,cy,R*.12,c='#8a2be2')
def txt_manual():
    p=Pg(760,1040,'#efeadb',seed=23,age=.4); p.rect(0,0,760,104,c='#4b2a86'); p.t(56,26,'DRONE SERVICE',54,SANS,'#f3eaff'); p.t(704,30,'p. 41',44,SANS,'#cbb4f2','ra'); drone2d(p,380,330,250); y=p.para(60,580,650,'Violet drones obey one voice only.',56,TYPE,c='#22242a'); p.para(60,y+26,650,'This voice cannot be switched off from outside.',56,TYPE,c='#a3202a'); return p.tear('l',.985,.012)
paper('manual',txt_manual,seed=8,alpha=True)
# ---- night 3
@thing('bookN',el=20,az=24)
def bookN():
    with at(rx=-14): book(leather('#1b1719',22.,.38,.5,'#6a5a50')); g=gold(.22); text('N',1.0,g,'cinzel',d=.03,b=.004,x=.02,y=.10,z=.165)['noink']=0; corners(g,1.5,2.05,.158); tube(rrect3(1.22,1.72,.05,.158),.010,g,closed=True,smooth=False); box(.40,.40,.46,g,r=.05,x=.68,y=-.02); cyl(.055,.02,iron(),axis='z',x=.68,y=.02,z=.232); box(.035,.12,.02,iron(),r=.01,x=.68,y=-.05,z=.232)
def rrect3(w,h,r,z,x=0,y=0): return [(a,b,z) for a,b in rrect(w,h,r,x,y)]
@thing('keyG',el=16,az=-14)
def keyG():
    with at(rz=36): g=gold(.18); key(g,'disc',L=1.1,bits=((-.78,.32),(-.98,.32)),r=.075); text('N',.58,solid('#6b420f',.4,metal=.8),'cinzel',d=.03,y=.46,z=.075)
def hand2(name,L,R,c='#2a2236',f=HAND,s=78,paper_='#eadfc4',seed=31,lead=1.24,red=()):
    def one(tx,sd,fold): p=Pg(760,1040,paper_,seed=sd,age=.4); [p.line([(60,150+i*96),(700,150+i*96)],'#8f8468',2,.35) for i in range(9)]; p.para(66,64,650,tx,s,f,lead=lead,c=c); return p
    return sheet(name+'L',lambda:one(L,seed,1)),sheet(name+'R',lambda:one(R,seed+1,0))
def diary(name,L,R,cover,**k): a,b=hand2(name,L,R,**k); 
@thing('diaryN',el=48,az=-8,paper=True)
def diaryN():
    a,b=hand2('diaryN','I drink ten bags every night.','And every night I dream the memories of somebody else.',s=138,lead=1.02)
    with at(rx=-62): openbook(a,b,leather('#1b1719',22.,.38,.5,'#6a5a50')); g=gold(.24); corners(g,2.52,1.76,.012,s=.20); tube([(.02,.80,.30),(.06,.2,.36),(-.04,-.5,.34),(.0,-1.0,.10)],.02,cloth('#8f1420'),flat=.4)
def txt_rep(n):
    p=Pg(760,1040,'#ece9de',seed=33+n,age=.35); p.t(60,60,'REPORT',84,SANS,'#22242a'); p.t(700,72,'page %d'%n,48,TYPE,'#22242a','ra'); p.line([(60,166),(700,166)],w=5)
    if n==1: y=p.para(60,210,640,'The blood in the bags is old.',66,TYPE,c='#22242a'); y=p.para(60,y+34,640,'Fresh blood of the volunteer was never',66,TYPE,c='#22242a'); [p.line([(60,q),(60+w,q)],'#22242a',9,.32) for q,w in((y+60,620),(y+104,560),(y+148,640),(y+192,300))]
    else: p.t(60,206,'tested.',92,TYPE,'#22242a'); [p.t(80,400+i*104,l,96,ILKA,'#1f3f9a') for i,l in enumerate(('Because','the volunteer','ran away.'))]; p.line([(80,730),(560,716)],'#1f3f9a',6); p.stamp(560,880,100,'SECRET','','#b02430')
    return p
paper('rep1',lambda:txt_rep(1),seed=9); paper('rep2',lambda:txt_rep(2),seed=10)
@thing('report',el=12,az=-14,paper=True)
def report():
    a,b=sheet('rep1',lambda:txt_rep(1)),sheet('rep2',lambda:txt_rep(2))
    with at(-.42,.10,-.10,rz=7): page(a,1.45,1.98,seed=9,curl=.05)
    with at(.42,-.10,.10,rz=-6): page(b,1.45,1.98,seed=10,curl=.05)
    clip(-.02,.86,.12,k=1.2,rz=8)
def txt_draw():
    p=Pg(900,760,'#f6f2e6',seed=41,age=.18); C=p.crayon
    C([(0,640),(900,640),(900,760),(0,760)],'#4f9a4a',20,.75,True); C([(480,300),(860,300),(860,640),(480,640)],'#a9b0bb',18,.85,True); C([(480,640),(480,300),(860,300),(860,640)],'#3a3f4a',12); C([(480,300),(670,196),(860,300)],'#3a3f4a',12); C([(644,252),(696,252)],'#d8232c',18); C([(670,226),(670,280)],'#d8232c',18)
    for x,y in((516,370),(636,370),(756,370),(516,500),(756,500)):
        C([(x,y),(x+66,y),(x+66,y+80),(x,y+80)],'#ffd23c',12,.95,True); C([(x-6,y+84),(x+10,y+10),(x+26,y+46),(x+38,y-34),(x+52,y+40),(x+70,y+2),(x+76,y+84)],'#f2641e',13); C([(x+16,y+80),(x+34,y+20),(x+54,y+80)],'#d8232c',11)
    C([(622,640),(622,520),(718,520),(718,640)],'#3a3f4a',12)
    # the good vampire
    C([(200,360),(300,360),(370,640),(130,640)],'#1f1f29',16,.95,True); C([(205,250),(295,250),(305,340),(195,340)],'#f3cda6',13,.95,True); p.crayon(circle(58,250,295),'#1f1f29',9); C([(196,262),(210,226),(250,214),(292,226),(306,262)],'#1f1f29',18); C([(228,290),(230,292)],'#d8101c',19); C([(270,290),(272,292)],'#d8101c',19); C([(226,322),(250,334),(276,322)],'#8f1420',7); C([(210,400),(80,430)],'#1f1f29',20); C([(290,400),(420,430)],'#1f1f29',20)
    for x,c in((86,'#2d7fd0'),(414,'#e0569a')): p.crayon(circle(30,x,372),'#f3b98c',11); C([(x,404),(x,500)],c,30); C([(x,500),(x-18,560)],'#3a3f4a',9); C([(x,500),(x+18,560)],'#3a3f4a',9); C([(x-8,368),(x-7,369)],'#2a2a2a',7); C([(x+9,368),(x+10,369)],'#2a2a2a',7)
    x=60
    for q,c in zip('THANK YOU',('#d8232c','#f2641e','#f0b818','#4f9a4a','#2d7fd0','','#7a4bc8','#e0569a','#d8232c')): p.t(x,22,q,170,KID,c or '#000000',rough=.5,sw=3) if c else 0; x+=92 if q!=' ' else 50
    return p
paper('draw',txt_draw,w=2.1,h=1.77,az=-12,seed=12,curl=.08)
def walkman(on):
    b=solid('#4c7fae',.32,coat=.5,wear=.35); d=plastic('#20242b',.4); box(1.25,1.75,.40,b,r=.09,seg=5); box(1.27,.34,.41,d,r=.08,y=-.66,seg=4); box(1.02,.98,.03,plastic('#2b3038',.25),r=.05,y=.10,z=.20); box(.74,.44,.02,clear(.35,.03) if on else solid('#0a0b0e',.12,coat=1.),r=.04,y=.10,z=.217)
    if on: flatpic('tape.png',.72,.42,y=.10,z=.216,rough=.4); [cyl(.075,.02,plastic('#f2efe6',.4),axis='z',x=x,y=.05,z=.225) for x in(-.17,.17)]
    text('AUTO STEREO',.10,solid('#d9dee4',.4),'fjalla-one',y=-.62,z=.208); cyl(.035,.02,glow('#ff3040',8.) if on else solid('#5a1418',.3),axis='z',x=.48,y=-.62,z=.21); [box(.16,.10,.14,metal('#cfd4da',.25),r=.02,x=-.38+i*.25,y=.90,z=.02) for i in range(4)]
    o=solid('#f0762a',.95,bump=.6,bs=70.,sheen=.4); s=metal('#c9cdd3',.22)
    with at(.10,.42,-.55,rz=-4): torus(1.12,.030,s,a0=8,a1=172,k=(1.,1.12)); [ (cyl(.34,.16,plastic('#15171b',.45),axis='x',x=x,y=.0),cyl(.33,.16,o,axis='x',x=x-.10*np.sign(x),y=.0,b=.07)) for x in(-1.12,1.12)]
    tube([(1.20,.05,-.55),(1.30,-.55,-.30),(1.05,-1.10,.0),(.45,-1.18,.10),(-.05,-1.02,.05),(-.10,-.90,.0)],.022,plastic('#15171b',.5))
thing('player',el=14,az=-20)(lambda:walkman(0)); thing('playerOn',el=14,az=-20)(lambda:walkman(1))
def citymap():
    p=Pg(1000,1000,'#ead9b4',seed=47,age=.55); r=np.random.default_rng(4); X=[60,190,300,430,570,690,820,940]; Y=[60,180,310,440,560,700,810,940]
    for i in range(7):
        for j in range(7):
            a=9; q=(X[i]+a,Y[j]+a,X[i+1]-a,Y[j+1]-a)
            if (i,j)==(3,3): continue
            if (i,j) in((1,5),(5,1)): p.rect(*q,c='#8fae78',al=.75,rough=.3); continue
            n=r.integers(1,4); w=(q[2]-q[0])/n; [p.rect(q[0]+k*w+2,q[1],q[0]+(k+1)*w-2,q[1]+(q[3]-q[1])*r.uniform(.7,1.),c='#c9ab7c',o='#6a4e34',w=3,al=.8,rough=.25) for k in range(n)]
    c=(500,500); A=[(125,120),(370,125),(760,120),(130,620),(245,880),(630,880),(885,630),(880,250)]
    for x,y in A: p.line([(x,y),((x+c[0])/2+14,(y+c[1])/2-10),c],'#c01c1c',8,.92,wob=5,rough=.35); p.oval(x,y,25,c='#fff6e8',o='#c01c1c',w=6); p.rect(x-14,y-5,x+14,y+5,c='#c01c1c'); p.rect(x-5,y-14,x+5,y+14,c='#c01c1c')
    p.oval(*c,56,c='#ead9b4',o='#c01c1c',w=10); p.poly([(478,535),(488,470),(500,445),(512,470),(522,535)],'#2a2022'); p.t(500,970,'CITY',50,FRAK,'#4a3324','mm'); return p.folds(H=(.25,.75),V=(.25,.75))
front('map',citymap,1.95,1.95,folds=(.25,.75),vfolds=(.25,.75),seed=14,wr=.008,curl=.03)

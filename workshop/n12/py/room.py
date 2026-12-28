# the ambulance around him. x right, y up, z to the viewer; the eye is the origin; 1 = 10 cm
FOV,PITCH=75.,-8.
FL,CE,WX,ZB=-13.7,5.5,9.4,-21.; OX,OT=6.9,4.4 # floor, ceiling, walls, back; half width and top of the door opening
at=K.at; HY=float(at_('Root')[1]); MY=HY-1.12 # top of the mattress
white=K.solid('#c9d2d6',.42,coat=.35,bump=.02,bs=60.,var=.05,dirt=.45,wear=.0); white2=K.solid('#aab6bc',.40,coat=.3,bump=.02,var=.05,dirt=.5); grey=K.solid('#59646c',.5,coat=.15,dirt=.5); floor=K.solid('#3a4148',.55,coat=.15,bump=.25,bs=26.,dirt=.6); black=K.solid('#15171a',.5,coat=.2,dirt=.3); vinyl=K.solid('#16283e',.38,coat=.35,bump=.12,bs=30.,dirt=.4); yell=K.solid('#e0a91c',.32,coat=.6,dirt=.4,wear=.5,wc='#8a8478'); steel=K.metal('#b4bac0',.26); alu=K.metal('#9aa0a6',.42); red=K.solid('#b01a1e',.34,coat=.7,dirt=.35); sheet=K.cloth('#8d98a4',150.,.9,.3,.05,.2)
Z0=3.; LZ=Z0-ZB; ZC=(Z0+ZB)/2
# floor, walls, ceiling
K.box(2*WX,.4,LZ,floor,r=.02,y=FL-.2,z=ZC)
for sx in(-1,1):
    K.box(.4,CE-FL,LZ,white,r=.02,x=sx*(WX+.2),y=(CE+FL)/2,z=ZC)
    with at(sx*WX,CE,ZC): K.lathe([(1.5,-LZ/2),(1.5,LZ/2)],white2,axis='z',x=-sx*0,y=0,seg=48,cap=False) # rounded corner under the ceiling
K.box(2*WX,.4,LZ,white,r=.02,y=CE+.2,z=ZC)
for z in(-5,-10.4,-15.8): K.box(2*WX,.10,.16,grey,r=.03,y=CE-.03,z=z)
# two light strips, one of them half dead
led=K.glow('#dff0ff',9.); dead=K.solid('#8f9aa2',.3,coat=.6)
for sx,m in((-1,led),(1,dead)): K.box(1.7,.14,10.6,alu,r=.05,x=sx*3.9,y=CE-.04,z=-13.2); K.box(1.25,.10,10.0,m,r=.04,x=sx*3.9,y=CE-.12,z=-13.2)
K.box(1.25,.11,2.4,led,r=.04,x=3.9,y=CE-.12,z=-17.0)
# the yellow rail under the ceiling
K.tube([(0.5,CE-1.05,1),(.5,CE-1.05,-19.4)],.17,yell,smooth=False); [K.tube([(.5,CE-1.05,z),(.5,CE+.1,z)],.12,yell,smooth=False) for z in(-9.2,-14.3,-19.3)]
# the back wall with the opening
for sx in(-1,1): K.box(WX-OX,CE-FL,.7,white,r=.10,x=sx*(WX+OX)/2,y=(CE+FL)/2,z=ZB); K.box(.34,OT-FL,1.0,black,r=.12,x=sx*(OX-.05),y=(OT+FL)/2,z=ZB); K.box(1.0,2.2,.10,red,r=.08,x=sx*(WX+OX)/2,y=1.9,z=ZB+.40)
K.box(2*WX,CE-OT,.7,white,r=.10,y=(CE+OT)/2,z=ZB); K.box(2*OX,.34,1.0,black,r=.12,y=OT-.05,z=ZB); K.box(2*OX,.30,1.6,alu,r=.05,y=FL+.05,z=ZB-.3)
# the two doors stand open
for sx in(-1,1):
    with at(sx*OX,(OT+FL)/2,ZB-.45,ry=sx*(-86)):
        W=OX-.15; q=-sx*W/2; H_=OT-FL-.3; K.box(W,H_*.52,.5,white2,r=.12,x=q,y=-H_*.24); K.box(W,H_*.10,.5,white2,r=.10,x=q,y=H_*.45); [K.box(.8,H_*.40,.5,white2,r=.1,x=q+t*(W/2-.4),y=H_*.21) for t in(-1,1)]; K.box(W-1.4,H_*.40,.06,K.clear(.2,.05,dust=.10),r=.02,x=q,y=H_*.21); K.tube([(q-1.6,-1.8,.35),(q-1.6,-1.8,.75),(q+1.6,-1.8,.75),(q+1.6,-1.8,.35)],.12,yell,smooth=False)
# left: a worktop with drawers, shelves with glove boxes, frosted window
def cab(sx,z0,z1,y0,y1,d,m,r=.12): K.box(d,y1-y0,z0-z1,m,r=r,x=sx*(WX-d/2),y=(y0+y1)/2,z=(z0+z1)/2)
cab(-1,-3,-19.6,FL,-5.2,3.1,white2); cab(-1,-3,-19.7,-5.2,-4.85,3.3,grey,.08)
for z in(-7.5,-10.6,-13.7,-16.8):
    for y in(-6.7,-8.9,-11.3): K.box(.14,1.9 if y>-11 else 2.4,2.7,white,r=.06,x=-(WX-3.17),y=y,z=z); K.box(.16,.16,1.3,alu,r=.05,x=-(WX-3.32),y=y+.55,z=z)
cab(-1,-3,-18.9,1.2,5.3,2.7,white2)
for i,z in enumerate((-8.4,-12.4,-16.4)): K.box(.10,3.3,3.7,K.clear(.45,.04,c='#cfe4ee',dust=.30),r=.03,x=-(WX-2.76),y=3.25,z=z); K.box(.16,.9,.16,alu,r=.05,x=-(WX-2.86),y=2.6,z=z-1.4)
for i,(c1,z) in enumerate((('#3d6f92',-10.4),('#3f7a58',-12.7),('#8a5a78',-15.0))): K.box(1.1,1.35,2.0,K.solid('#b9c0c2',.55,coat=.2,dirt=.4),r=.05,x=-(WX-.65),y=-.9,z=z); K.box(.05,.42,1.9,K.solid(c1,.5,coat=.2,dirt=.3),r=.02,x=-(WX-1.21),y=-1.28,z=z); K.box(.05,.34,1.0,black,r=.02,x=-(WX-1.21),y=-.72,z=z); K.box(.5,.34,.8,K.cloth('#dfe5ea',120.,.9,.3,.05,.2),r=.12,x=-(WX-1.4),y=-.74,z=z+.1) if i!=1 else 0
K.box(.10,1.9,1.9,K.solid('#e6c22a',.4,coat=.3),r=.06,x=-(WX-.10),y=-1.0,z=-17.6); [(K.lathe([(0,-.7),(.40,-.7),(.44,-.62),(.44,.30),(.38,.48),(.20,.60),(.17,.72),(.17,.80)],K.solid(c_,.18,coat=.9,dirt=.2),x=x_,y=-4.15,z=z_,seg=40),K.cyl(.23,.34,K.solid('#dfe4e6',.4,dirt=.3),x=x_,y=-3.28,z=z_,seg=32),K.lathe([(.447,-.42),(.447,.12)],K.solid('#e6e2d4',.6,dirt=.3),x=x_,y=-4.15,z=z_,seg=40,cap=False)) for c_,x_,z_ in(('#6a2c12',-(WX-1.5),-11.2),('#1f5a4a',-(WX-2.1),-12.6),('#6a2c12',-(WX-1.2),-13.4))]; K.cyl(.62,.7,sheet,x=-(WX-1.5),y=-4.5,z=-15.0); K.cyl(.62,.7,sheet,x=-(WX-1.5),y=-4.5,z=-16.5)
# right: wall rail with the monitor, seat, extinguisher
cab(1,-3,-18.9,1.2,5.3,2.7,white2)
for i,z in enumerate((-8.4,-12.4,-16.4)): K.box(.10,3.3,3.7,K.clear(.45,.04,c='#cfe4ee',dust=.30),r=.03,x=(WX-2.76),y=3.25,z=z); K.box(.16,.9,.16,alu,r=.05,x=(WX-2.86),y=2.6,z=z-1.4)
rr=np.random.default_rng(4)
for sx in(-1,1):
    z=-6.6
    while z>-18.2: w=float(rr.uniform(.7,1.6)); hh=float(rr.uniform(.8,2.2)); K.box(1.5,hh,w,K.solid(['#c9b48a','#d8dde0','#7fa8c4','#b04a4a','#6fa080'][int(rr.integers(5))],.6,dirt=.3),r=.05,x=sx*(WX-1.3),y=1.65+hh/2,z=z-w/2); z-=w+.12
K.box(.5,.5,14.5,alu,r=.10,x=WX-.25,y=-1.9,z=-12.2)
SCR=S+'n12/p/wk/ecg.png'
if not os.path.exists(SCR):
    from PIL import Image,ImageDraw,ImageFilter
    im=Image.new('RGB',(640,440),(2,8,10)); d=ImageDraw.Draw(im); X=np.arange(20,620); y=250+0*X.astype(float)
    for c0 in(110,270,430,590): y+=-120*np.exp(-((X-c0)/6.)**2)+34*np.exp(-((X-c0-13)/6.)**2)-16*np.exp(-((X-c0+34)/12.)**2)-24*np.exp(-((X-c0-52)/17.)**2)
    [d.line((20,q,620,q),fill=(4,34,28),width=2) for q in range(60,420,60)]; [d.line((q,40,q,410),fill=(4,34,28),width=2) for q in range(20,640,60)]; d.line(list(zip(X.tolist(),y.tolist())),fill=(60,255,150),width=8,joint='curve'); from PIL import ImageFont; d.text((600,70),'31',font=ImageFont.truetype(S+'ct/fonts/fjalla-one.ttf',96),fill=(255,190,60),anchor='rm'); im.save(SCR)
with at(WX-1.9,-.55,-13.4,ry=-52): K.box(3.6,2.9,1.0,K.solid('#d5dadd',.42,coat=.3,dirt=.4),r=.22); K.box(3.05,2.15,.08,black,r=.10,z=.50,y=.10); K.flatpic(SCR,2.85,1.95,z=.56,y=.10,glow=2.2,rough=.2,coat=.6); [K.cyl(.12,.10,m,axis='z',x=-1.1+.44*i,y=-1.18,z=.52,seg=24) for i,m in enumerate((red,grey,grey,yell,grey))]
K.tube([(WX-1.9,-1.9,-13.0),(WX-2.6,-3.4,-12.0),(WX-3.4,-4.6,-10.8),(4.4,-5.6,-9.6)],.07,black)
K.box(4.2,1.0,12.5,vinyl,r=.35,x=WX-2.1,y=-8.2,z=-13.0); K.box(4.1,FL+13.7+4.6,12.4,white2,r=.1,x=WX-2.1,y=-11.1,z=-13.0); K.box(.9,3.6,12.5,vinyl,r=.35,x=WX-.5,y=-5.4,z=-13.0)
K.cyl(.75,3.6,red,x=WX-1.2,y=-5.7,z=-19.4,b=.35); K.cyl(.24,.6,black,x=WX-1.2,y=-3.6,z=-19.4)
# the stretcher
K.box(5.6,.95,13.4,vinyl,r=.38,y=MY-.47,z=-11.6); K.box(5.5,.10,13.2,sheet,r=.05,y=MY+.01,z=-11.6)
with at(0,MY-.47,-5.0,rx=40): K.box(5.6,.95,8.2,vinyl,r=.38,z=4.0); K.box(5.5,.10,8.1,sheet,r=.05,y=.49,z=4.0)
K.box(5.9,.35,13.6,steel,r=.12,y=MY-1.15,z=-11.6)
for sx in(-1,1): K.tube([(sx*3.0,MY-.9,-5.2),(sx*3.05,MY+1.25,-5.7),(sx*3.05,MY+1.45,-6.4),(sx*3.05,MY+1.45,-11.0),(sx*3.05,MY+1.25,-11.7),(sx*3.0,MY-.9,-12.2)],.13,yell,smooth=False); [K.tube([(sx*3.05,MY+1.45,z),(sx*3.0,MY-.9,z)],.07,steel,smooth=False) for z in(-7.4,-8.7,-10.0)]
K.tube([(-2.7,MY-1.0,-18.2),(-2.7,MY+.6,-18.7),(2.7,MY+.6,-18.7),(2.7,MY-1.0,-18.2)],.13,yell,smooth=False)
# the blood bag with his name, its hose goes to the bandage in the crook of the left arm
with at(*BAGP,ry=8,rz=-1.5,k=1.12): bag5.bag(K)
hk=np.array(BAGP); K.tube([(hk[0],hk[1]+1.16,hk[2]),(hk[0],hk[1]+1.46,hk[2]-.02),(hk[0]+.10,hk[1]+1.64,hk[2]),(hk[0]+.02,hk[1]+1.84,hk[2]),(hk[0]+.02,CE,hk[2])],.035,steel)
E_=at_('L_Forearm'); W_a=at_('L_Hand'); ax=nz(E_-W_a); Q_=f.bend(f.b.V); t_=(Q_-W_a)@ax; R_=Q_-W_a-t_[:,None]*ax; r_=np.linalg.norm(R_,axis=1); e1=nz(np.cross(ax,[0,1,0])); e2=np.cross(ax,e1); an=np.arctan2(R_@e2,R_@e1)
def wrap(t0,t1,m,off=.035,seg=64,rows=14,wob=.010): # gauze around the forearm, follows its shape
    V=[]; ts=np.linspace(t0,t1,rows); A_=np.linspace(-np.pi,np.pi,seg,endpoint=False)
    for i,t in enumerate(ts):
        k=(np.abs(t_-t)<.16)&(r_<.85); P_=np.stack([an[k],r_[k]]); rad=np.array([(lambda d:np.sum(np.exp(-(d/.35)**2)*P_[1])/np.sum(np.exp(-(d/.35)**2)))((P_[0]-a+np.pi)%(2*np.pi)-np.pi) for a in A_]); rad=rad+off*(1 if 0<i<rows-1 else -.4)+wob*np.sin(i*2.1+A_*1.0); V+=[tuple(W_a+ax*(t+.05*np.sin(a+.6))+(e1*np.cos(a)+e2*np.sin(a))*r) for a,r in zip(A_,rad)]
    F=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(rows-1) for j in range(seg)]; K.put(K.raw(V,F),m,smooth=60)
gauze=K.cloth('#d9d2c2',95.,.9,.3,.10,.35); wrap(.42,1.12,gauze); wrap(.62,.86,K.cloth('#ece6da',60.,.7,.2,.05,.1),off=.062,rows=6)
def on(t,a,o=.0): k=(np.abs(t_-t)<.16)&(r_<.85); d=(an[k]-a+np.pi)%(2*np.pi)-np.pi; r=np.sum(np.exp(-(d/.35)**2)*r_[k])/np.sum(np.exp(-(d/.35)**2)); return W_a+ax*t+(e1*np.cos(a)+e2*np.sin(a))*(r+o)
va=nz(-W_a-((-W_a)@ax)*ax); a0=math.atan2(va@e2,va@e1) # the side of the arm that he sees
P0=hk+np.array([0,-1.44,.0]); K.cyl(.14,.66,K.clear(.4,.05,dust=.3),x=P0[0],y=P0[1]-.27,z=P0[2],seg=32); K.cyl(.11,.36,K.solid('#7a0a12',.2,coat=.9,dirt=0.),x=P0[0],y=P0[1]-.41,z=P0[2],seg=32)
c1=on(1.02,a0,.05); c2=on(.78,a0,.085); hose=K.solid('#8c0c14',.18,coat=1.,dirt=0.,bump=0.); K.tube([tuple(P0+[0,-.55,0]),tuple(P0+[.06,-1.25,.12]),tuple(P0+[-.25,-1.95,.45]),tuple(P0*.45+c1*.55+[-.02,-1.55,.45]),tuple(c1+ax*.55+[.05,-.05,.12]),tuple(c1+ax*.12),tuple(c2)],.045,hose)
# light: the cold lamp inside, the red moon outside
ar=lambda p,t,sz,pw,c,sy=None,**k:area(p,t,sz,pw,rgb(c),size_y=sy,**k)
ar((-3.9,CE-.3,-13.2),(-3.9,-20,-13.2),1.3,700.,'#bfe0ff',10.); ar((3.9,CE-.3,-17.),(3.9,-20,-17.),1.3,200.,'#bfe0ff',2.4); ar((-1.5,4.6,1.2),(-.6,-4,-8.),3.2,300.,'#c4deff'); ar((2.5,1.6,-26.),(0,-6.2,-10.),8.,3000.,'#ff4a24',7.,spread=math.radians(95)); ar((-3.,-3,-25.),(0,3.,-14.),7.,90.,'#ff7a4a',6.); ar((-2.6,3.4,-.6),BAGP,1.1,75.,'#eaf4ff',spread=math.radians(60))
world(top=(.08,.12,.18),bot=(.04,.045,.06),hor=(.07,.09,.12),k=.45)

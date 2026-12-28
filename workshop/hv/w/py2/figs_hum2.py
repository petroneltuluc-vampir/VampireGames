from kit import *
PROG='crowd'
def OP(y): return .34+.20*ss(10.5,13.0,y)-.12*ss(13.6,14.6,y)
def build(q=1):
    f=Fig('hum2',CAST['hum2'](),'m',curl=[.3,.38,.42,.46,.5],spread=.03,headk=1.02); pants(f,10.25,1.9,.15,.10,wide=.08,frames=30); shirt(f,'shirt',nk=-.12,sleeve=.4,bot=9.8,off=.08,grow=.05,frames=18); shirt(f,'coat',nk=.02,sleeve=1.80,bot=9.25,off=.17,grow=.10,opening=OP,over=('shirt','pants'),frames=32,pinbot=False); f.grids(); return f
def mats_(f):
    f.M=dict(pants=denim('pants',(.030,.042,.075),fade=.35),shirt=cloth('shirt',(.66,.62,.54),k=.14),coat=cloth('coat',(.30,.30,.30),pat=plaid([(.045,)*3,(.60,)*3,(.95,)*3,(.02,)*3]),k=.2,tint=True,weave=80,sheen=.35),red=cloth('red',(.045,.055,.085),k=.2),white=cloth('white',(.60,.54,.44),k=.12),belt=LEA('belt',(.055,.030,.018)),leather=LEA('leather',(.16,.085,.040),.55),metal=mats.steel('metal',rough=.32),boot=LEA('boot',(.20,.105,.045),.55),dark=LEA('dark',(.020,.016,.014)))
    f.M['coat']['pq']=1
def head(f,Q=1.,seed=6):
    hb=hm(.98,.1,.4,name='hairb'); s=face(f,Q,seed,scalp=(hline(HS),'17100d',0.75),base='7a4a34',lips='7c4640',socket=.22,socketcol='4a2a22',flush=.20,flushcol='8a4034',veins=.0,iris='24140c',inner='4a2c16',glow=0.,brow=BROWH,browm=hb,lashm=hb,tone=(1.03,.80,.72),lipgloss=.34,rough=.40); h0=hline(HS); cropped(s,f,Q,hm(.99,.1,.4,name='hair'),lambda P:h0(P)*ss(8.85,8.70,P[:,1]),L=.07,D=comb('mess'),lift=.6,clump=.03,spread=.3,n=60000,grav=.0,seg=6); beard(s,f,Q,hb,n=60000,L=.085,mo=.05,frizz=.10,spread=.22,clump=.03,grey=lambda P:.10*ss(.3,.1,np.abs(P[:,0])),gmat=hc((.45,.44,.44))); return s
def rigid(f): rig(f,boots=2.6,head=('red',),belt=('belt','metal'))
LOW=dict(tris=5000,far=1400,close=.17)

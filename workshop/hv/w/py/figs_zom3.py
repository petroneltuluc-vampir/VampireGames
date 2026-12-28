from kit import *
from figs_zom0 import ZF
PROG='crowd'
def OP(y): return .12+.42*ss(11.2,13.4,y)-.12*ss(13.7,14.7,y)
def build(q=1):
    f=Fig('zom3',CAST['zom3'](),'m',curl=[.3,.45,.62,.66,.6],spread=.09,headk=1.03,shape=slim(belly=-.12)); pants(f,10.25,1.35,.14,.09,wide=.06,ragged=.45,frames=30,tuck=False); shirt(f,'shirt',nk=.05,sleeve=.4,bot=9.8,off=.08,grow=.06,frames=20); shirt(f,'coat',nk=.0,sleeve=1.72,bot=8.95,off=.17,grow=.10,opening=OP,ragged=.16,cuff=False,over=('shirt','pants'),frames=34,pinbot=False); f.grids(); return f
def mats_(f): f.M=dict(pants=cloth('pants',(.050,.050,.060),k=.3,dirt=.75,weave=90),shirt=cloth('shirt',(.56,.52,.43),k=.2,dirt=.65,blood=1.),coat=cloth('coat',(.075,.075,.075),k=.3,dirt=.6,weave=90,tint=True),red=cloth('red',(.30,.025,.030),k=.3,dirt=.4,rough=.5),white=cloth('white',(.56,.52,.43),k=.2),dark=LEA('dark',(.018,.015,.014)),belt=LEA('belt',(.03,.02,.015)),metal=mats.steel('metal',rough=.4),boot=LEA('boot',(.035,.024,.018),.4))
def head(f,Q=1.,seed=14):
    hb=hm(.66,.3,.5,name='hairb'); s=face(f,Q,seed,scalp=(hline(HS),'3a3024',0.35),**{**ZF,'base':'98a48e'},brow=BROWM,browm=hb,brown=420,lashm=hb,lash=(.030,.008,40,.0012),extra=deadskin(5.1,.9)); cropped(s,f,Q,hm(.62,.3,.42,name='hair'),hline([y+(.16 if i<5 else 0) for i,y in enumerate(HS)],patch=patches(3.3,.30)),L=lambda P:.20+.45*ss(8.5,8.9,P[:,1]),D=comb('mess'),lift=.55,clump=.16,cl=.8,spread=.10,n=50000,grav=.45); return s
def rigid(f): rig(f,belt=('belt','metal'))
LOW=dict(tris=5000,far=1400,close=.17,plugcol=(.020,.008,.010))

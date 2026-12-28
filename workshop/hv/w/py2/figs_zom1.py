from kit import *
from figs_zom0 import ZF
PROG='crowd'
def build(q=1):
    f=Fig('zom1',CAST['zom1'](),'m',curl=[.3,.55,.6,.5,.62],spread=.08,headk=1.03); pants(f,10.25,1.9,.17,.11,wide=.08,frames=30); shirt(f,'shirt',nk=-.12,sleeve=.86,bot=9.6,off=.13,grow=.09,ragged=.20,cuff=False,over=('pants',),frames=30); f.grids(); return f
def mats_(f): f.M=dict(pants=cloth('pants',(.075,.070,.050),k=.35,dirt=.8,weave=70),shirt=cloth('shirt',(.30,.30,.30),k=.3,dirt=.8,blood=.7,tint=True),vest=cloth('vest',(.75,.17,.015),k=.22,dirt=.55,blood=.4,rough=.6),band=cloth('band',(.62,.62,.46),k=.12,dirt=.45,rough=.3,weave=120),plast=coated('plast',(.72,.44,.030),rough=.34,dirt=.55),belt=LEA('belt',(.050,.030,.020)),leather=LEA('leather',(.075,.042,.024),.5),metal=mats.steel('metal',rough=.45),red=coated('red',(.35,.03,.02),dirt=.4),glove=LEA('glove',(.16,.11,.055),.6),boot=LEA('boot',(.085,.052,.030),.6),dark=LEA('dark',(.016,.014,.013)))
def head(f,Q=1.,seed=12):
    hb=hm(.85,.2,.5,name='hairb'); s=face(f,Q,seed,scalp=(hline(HS),'1c1614',0.35),**{**ZF,'base':'84907c'},brow=BROWM,browm=hb,brown=380,lashm=hb,lash=(.030,.008,40,.0012),extra=deadskin(2.2,.8),stub=.5,stubcol='3a4038'); h0=hline(HS); cropped(s,f,Q,hm(.88,.2,.45,name='hair'),lambda P:h0(P)*ss(8.95,8.8,P[:,1])*patches(2.1,.35)(P),L=.16,D=comb('mess'),lift=.4,clump=.08,n=40000); return s
def rigid(f): rig(f,boots=2.6,head=('plast',),belt=('belt','metal','leather','red'))
LOW=dict(tris=5000,far=1400,close=.17,plugcol=(.020,.008,.010))

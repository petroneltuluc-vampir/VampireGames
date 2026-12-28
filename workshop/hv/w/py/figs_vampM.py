from kit import *
PROG='crowd'
def OP(y): return .30+.42*ss(10.6,13.2,y)-.18*ss(13.6,14.8,y)
def build(q=1):
    f=Fig('vampM',CAST['vampM'](),'m',curl=[.2,.3,.36,.42,.46],spread=.05,headk=1.03,shape=slim(waist=.10,belly=.15,chest=.04)); pants(f,10.3,2.2,.11,.07); shirt(f,'shirt',nk=.30,sleeve=.35,bot=9.9,off=.07,grow=.03,over=(),frames=16); shirt(f,'coat',nk=.10,sleeve=1.84,bot=9.95,off=.19,grow=.085,opening=OP,over=('shirt','pants'),frames=30); f.grids(); return f
def mats_(f): f.M=dict(pants=cloth('pants',(.020,.018,.022),k=.35),shirt=cloth('shirt',(.030,.026,.030),k=.3),coat=LEA('coat',(.030,.022,.024),.36),lining=cloth('lining',(.30,.010,.018),rough=.45,sheen=.4,k=.35,tint=True),vest=cloth('vest',(.26,.012,.020),rough=.6,sheen=.6,k=.3,tint=True),boot=LEA('boot',(.020,.016,.017),.34),belt=LEA('belt',(.050,.028,.020)),leather=LEA('leather',(.040,.026,.022)),dark=LEA('dark',(.012,.010,.011)),metal=mats.steel('metal',rough=.24),horn=mats.horn('horn',rough=.22))
def sheets(f): full(f,PROG); coatskirt(f,'sk',10.35,3.2,gap=.34,flare=.95,folds=5,amp=.16,wave=.75)
def head(f,Q=1.,seed=3):
    hb=hm(.96,.2,.3,name='hairb'); s=face(f,Q,seed,scalp=(hline(HM),'15100f',0.85),**{**VAMP,'socket':.60,'socketcol':'5c3c48','stub':.12,'stubcol':'7a7478'},lines=.12,brow=BROWM,browm=hb,lashm=hb); swept(s,f,Q,hm(.97,.15,.22,coat=.15),hline(HM),L=1.7,top=.15,lay=.11); s.fangs(mats.tooth(col=(.9,.84,.72)),x=.120,L=.135,r=.024,out=.006); return s
def rigid(f): rig(f,boots=4.95,belt=('belt','metal'),collar=('coat','vest','metal'))
LOW=dict(tris=5000,far=2000,close=.19,sheets=dict(skl=(7,5),skr=(7,5)))

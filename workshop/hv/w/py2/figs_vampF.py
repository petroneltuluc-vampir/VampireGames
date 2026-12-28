from kit import *
PROG='crowd'
def OP(y): return .58+.20*ss(11.0,12.8,y)-.36*ss(13.0,14.1,y)
def build(q=1):
    f=Fig('vampF',CAST['vampF'](),'f',curl=[.2,.28,.33,.38,.42],spread=.13,handk=1.06,headk=1.02,shape=slim(waist=.08,yw=11.0)); pants(f,10.7,2.2,.05,.02,frames=14); shirt(f,'shirt',nk=.42,sleeve=.35,bot=10.2,off=.045,grow=.02,frames=14); shirt(f,'coat',nk=.02,sleeve=1.84,bot=10.3,off=.13,grow=.06,opening=OP,over=('shirt','pants'),frames=30); f.grids(); return f
def mats_(f): f.M=dict(pants=LEA('pants',(.022,.018,.021),.38),shirt=cloth('shirt',(.022,.018,.024),k=.5,sheen=.5,sheencol=(.6,.5,.7)),coat=LEA('coat',(.026,.019,.022),.36),lining=cloth('lining',(.30,.010,.018),rough=.45,sheen=.4,k=.35,tint=True),vest=cloth('vest',(.28,.012,.020),rough=.42,sheen=.6,k=.3,tint=True),boot=LEA('boot',(.018,.014,.016),.28),belt=LEA('belt',(.040,.022,.018)),leather=LEA('leather',(.032,.020,.021)),dark=LEA('dark',(.012,.010,.011)),metal=mats.steel('metal',rough=.22),gem=mats.gem('gem',(.75,.01,.03)),horn=mats.horn('horn',rough=.2))
def sheets(f): full(f,PROG); coatskirt(f,'sk',10.36,2.8,gap=.55,flare=1.0,folds=5,amp=.16,wave=.8)
def head(f,Q=1.,seed=5):
    hb=hm(.97,.2,.3,name='hairb'); e=f.hv.eyes['l'][0]; s=face(f,Q,seed,scalp=(hline(HF),'15100f',0.8),**{**VAMP,'base':'e2c4b4','lips':'6e0a18','socket':.35,'socketcol':'7a4a5a','flush':.16,'flushcol':'c98078','veins':.12,'lipgloss':.24},liner=.75,rough=.40,pores=.42,mottle=.35,brow=BROWF,browm=hb,browL=.070,brown=560,lashm=hb,lash=(.085,.026,80,.0014),extra=makeup(e)); longhair(s,f,Q,hm(.97,.2,.22,coat=.15),hline(HF),part=-.10,L=3.0,wave=.07); s.fangs(mats.tooth(col=(.9,.84,.72)),x=.115,L=.095,r=.019,out=.004); return s
def rigid(f): rig(f,boots=6.6,belt=('belt','metal'),collar=('coat','vest','metal'))
LOW=dict(tris=5200,far=1500,close=.17,sheets=dict(skl=(7,5),skr=(7,5)))

from kit import *
PROG='crowd'
def build(q=1):
    f=Fig('hum1',CAST['hum1'](),'f',curl=[.3,.38,.42,.46,.5],spread=.10,handk=1.04,headk=1.03); pants(f,10.6,2.0,.06,.035,frames=16); shirt(f,'coat',nk=-.05,sleeve=1.90,bot=9.55,off=.21,grow=.12,over=('pants',),frames=34); f.grids(); return f
def mats_(f):
    f.M=dict(pants=cloth('pants',(.030,.032,.045),k=.3),coat=cloth('coat',(.40,.38,.35),k=.24,weave=70,tint=True,rough=.7),lining=cloth('lining',(.055,.045,.040)),dark=cloth('dark',(.055,.045,.040)),red=knit('red',(.34,.050,.045)),vest=knit('vest',(.62,.50,.30),rib=7.),fur=cloth('fur',(.42,.32,.22)),metal=mats.steel('metal',rough=.35),glove=cloth('glove',(.05,.03,.03)),boot=LEA('boot',(.10,.048,.024),.5),white=cloth('white',(.60,.54,.44),k=.12),belt=LEA('belt',(.05,.03,.02)))
def sheets(f): full(f,PROG); skirt(f,'sk',f.dress,.03,2*math.pi-.03,9.95,7.15,off=.06,flare=.22,folds=9,amp=.05,nu=81,nv=19,mat='coat',lining='lining',over=('pants',),frames=26,wave=.25,follow=.8)
def head(f,Q=1.,seed=4):
    hb=hm(.95,.2,.35,name='hairb'); s=face(f,Q,seed,scalp=(hline(HF),'15100f',0.8),base='dcab88',lips='b45c58',socket=.18,socketcol='a8685c',flush=.36,flushcol='cc6a58',veins=.0,iris='2c1a10',inner='5a3418',glow=0.,brow=BROWH,browm=hb,lashm=hb,lash=(.075,.022,76,.0013),pores=.4); h0=hline(HF); longhair(s,f,Q,hm(.95,.2,.24,coat=.1),lambda P:h0(P)*ss(8.82,8.66,P[:,1]),part=.0,L=1.9,dL=.5,wave=.02,fwd=.42,lay=.10,n=70000,drop=6.9); hf=hair2('nfur',G,rough=.5) ; furon(f,'fur',hf,.26,9000,D=lambda q:nz(q-np.array([0,14.6,-.6]))*np.array([1,.2,1])+np.array([0,.25,0]),lift=.8,r=.006,Q=Q,where=lambda P:(P[:,1]>12.)*1.,col=lambda q,r:np.array([.50,.38,.26])*(.6+.7*r.rand(len(q),1))); return s
def rigid(f): rig(f,boots=2.9,head=('red',))
LOW=dict(tris=5000,far=1400,close=.17,sheets=dict(sk=(8,6)))

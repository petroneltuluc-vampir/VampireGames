from kit import *
PROG='story'
def build(q=1):
    f=Fig('ilka',CAST['ilka'](),'f',curl=[.3,.38,.42,.46,.5],spread=.10,handk=1.04,headk=1.03); pants(f,10.6,1.05,.09,.06,wide=.07,frames=28,tuck=False); shirt(f,'shirt',nk=.04,sleeve=.80,bot=9.35,off=.13,grow=.08,neckv=1.05,neckw=.55,over=('pants',),frames=30,cuff=False,pinbot=False); f.grids(); return f
TE=(.030,.205,.200)
def mats_(f): f.M=dict(pants=cloth('pants',TE,k=.28,weave=80,dirt=.25),shirt=cloth('shirt',TE,k=.28,weave=80,dirt=.12),lining=cloth('lining',(.45,.42,.37),k=.15),white=cloth('white',(.74,.69,.60),k=.12,weave=80,dirt=.10),apron=cloth('apron',(.74,.69,.60),k=.14,weave=80,dirt=.40,dirtcol=(.24,.15,.10)),red=cloth('red',(.52,.012,.018),k=.15),metal=mats.steel('metal',rough=.3),dark=LEA('dark',(.02,.02,.022)),leather=LEA('leather',(.15,.075,.035),.5),belt=LEA('belt',(.08,.040,.020)),glove=cloth('glove',(.09,.09,.10),k=.3),plast=cloth('plast',(.60,.56,.48),k=.12,rough=.55))
def sheets(f): full(f,PROG); skirt(f,'ap',f.dress,-1.02,1.02,10.45,6.5,off=.06,flare=.22,folds=3,amp=.05,nu=45,nv=25,mat='apron',lining='lining',over=('pants','shirt'),frames=28,wave=.35,follow=.72)
def head(f,Q=1.,seed=27):
    hb=hm(.70,.45,.35,name='hairb'); hr=hm(.66,.55,.27,coat=.10); s=face(f,Q,seed,browcol='2e1c12',scalp=(hline(HF),'3a2417',0.8),base='e4b89c',lips='b8685e',socket=.22,socketcol='a06c62',flush=.38,flushcol='cf6e5c',veins=.0,iris='4a5c2c',inner='a08a40',glow=0.,brow=BROWH,browm=hb,browL=.066,brown=560,lashm=hm(.9,.3,.35,name='hairl'),lash=(.078,.022,78,.0013),pores=.42,liner=.18); T0=(0,8.55,-1.02); pulled(s,f,Q,hr,hline(HF),T0,n=95000,lay=.09); bun(s,f,Q,hr,(0,8.62,-1.30),R=(.40,.38,.32),n=12000); h0=hline(HF); longhair(s,f,Q*.8,hr,lambda P:h0(P)*ss(.10,.02,np.abs(np.abs(P[:,0])-.62))*ss(.55,.75,P[:,2]),part=0.,L=1.15,dL=.5,wave=.09,wavef=2.,lay=.12,lift=.3,clump=.9,n=16000,ng=160,fwd=.35,drop=9.5,name='hairx',facefree=False); return s
def rigid(f): rig(f,belt=('leather','belt','metal'))
LOW=dict(tris=6000,far=1700,close=.17,sheets=dict(ap=(6,5)))

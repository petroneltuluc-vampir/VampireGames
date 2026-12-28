from kit import *
PROG='crowd'
def build(q=1):
    f=Fig('zom0',CAST['zom0'](),'m',curl=[.25,.5,.62,.55,.7],spread=.10,headk=1.04,armk=.96,legk=.94); shirt(f,'shirt',nk=-.12,sleeve=.80,bot=9.7,off=.15,grow=.13,ragged=.22,cuff=False,frames=34); f.grids(); return f
def mats_(f): f.M=dict(shirt=cloth('shirt',(.40,.46,.42),k=.25,dirt=.75,blood=.8,tint=True),lining=cloth('lining',(.30,.34,.31),k=.3,dirt=.6,tint=True),band=cloth('band',(.50,.44,.33),k=.25,dirt=.7,blood=.5,weave=90),white=cloth('white',(.60,.55,.46),k=.1))
def sheets(f): full(f,PROG); skirt(f,'sk',f.dress,.04,2*math.pi-.04,10.1,lambda a:5.35+.55*rag(a,2.,11),off=.05,flare=.42,folds=8,amp=.10,nu=89,nv=25,mat='shirt',lining='lining',over=(),frames=30,wave=.4,follow=.7)
ZF=dict(base='93a08c',lips='4e3a40',socket=.92,socketcol='22161c',flush=.12,flushcol='6a4a50',veins=.55,veincol=(.05,.10,.075),iris='e8d880',inner='fff0a0',glow=.35,pupil=.14,sclera=(.72,.70,.52),mottle=.9,lines=.30,tone=(.80,.98,.78),sss=.25,lipgloss=.35)
def head(f,Q=1.,seed=11):
    hb=hm(.60,.3,.5,name='hairb'); s=face(f,Q,seed,**ZF,brow=BROWM,browm=hb,brown=260,lashm=hb,lash=(.030,.008,40,.0012),extra=deadskin(1.,.6)); longhair(s,f,Q,hm(.55,.35,.45,name='hair'),hline([y+.10 for y in HM],patch=patches(1.3,.62)),part=.1,L=.9,dL=.7,wave=.03,lay=.05,lift=.10,clump=.92,n=26000,ng=420,drop=7.2,facefree=False); return s
def rigid(f): rig(f,head=('band',))
LOW=dict(tris=5000,far=1400,close=.15,sheets=dict(sk=(8,6)),plugcol=(.020,.008,.010))

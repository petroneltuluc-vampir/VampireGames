from kit import *
PROG='crowd'
def build(q=1):
    f=Fig('hum3',CAST['hum3'](),'f',curl=[.3,.38,.42,.46,.5],spread=.10,handk=1.04,headk=1.03); pants(f,10.6,2.4,.07,.04,frames=18); shirt(f,'coat',nk=-.05,sleeve=1.93,bot=9.9,off=.19,grow=.12,over=('pants',),frames=34); f.grids(); return f
def stripes(g): x=g.n('ShaderNodeSeparateXYZ',Vector=g.pos()).outputs['Z']; return g.mix(g.ss(.44,.56,g.m('FRACT',g.mul(x,4.2))),(.62,.58,.50),(.035,.075,.19))
def mats_(f): f.M=dict(pants=denim('pants',(.055,.090,.19)),coat=coated('coat',(.62,.60,.56),tint=True),lining=cloth('lining',(.45,.42,.36),tint=True),vest=cloth('vest',(.5,.5,.5),pat=stripes,k=.2,weave=40),white=cloth('white',(.60,.55,.46),k=.1,rough=.5),rubber=coated('rubber',(.055,.17,.10),rough=.30),metal=mats.steel('metal',rough=.3))
def sheets(f): full(f,PROG); skirt(f,'sk',f.dress,.02,2*math.pi-.02,10.3,5.8,off=.06,flare=.62,folds=7,amp=.10,nu=81,nv=25,mat='coat',lining='lining',over=('pants',),frames=30,wave=.35,follow=.7)
def head(f,Q=1.,seed=7):
    hb=hm(.52,.9,.35,name='hairb'); s=face(f,Q,seed,browcol='6a3418',scalp=(hline(HF),'7a3c1c',0.6),base='e6b79c',lips='bc6a62',socket=.15,socketcol='b87868',flush=.45,flushcol='d46a58',veins=.0,iris='2f6a72',inner='8aa06a',glow=0.,brow=BROWH,browm=hb,lashm=hm(.75,.5,.35,name='hairl'),lash=(.070,.020,76,.0013),pores=.4,extra=freckles(.55)); longhair(s,f,Q,hm(.46,1.1,.28,name='hair',coat=.08),hline(HF),part=.16,L=1.75,dL=.5,wave=.10,wavef=2.2,lay=.22,fwd=.50,drop=6.9); return s
def rigid(f): rig(f,boots=4.4)
LOW=dict(tris=4800,far=1400,close=.17,sheets=dict(sk=(8,6)))

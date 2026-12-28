from kit import *
from figs_zom0 import ZF
PROG='crowd'
def build(q=1):
    f=Fig('zom2',CAST['zom2'](),'f',curl=[.25,.45,.6,.62,.7],spread=.15,handk=1.05,headk=1.04,armk=.94,legk=.95); shirt(f,'shirt',nk=-.35,sleeve=.34,bot=10.0,off=.11,grow=.07,neckv=.30,neckw=.8,ragged=.10,cuff=False,frames=24); f.grids(); return f
def floral(g): p=g.pos(); v=g.voro(p,2.6,'F1',out='Color'); d=g.voro(p,2.6,'F1'); x=g.n('ShaderNodeSeparateColor',Color=v).outputs[0]; return g.mix(g.mul(g.ss(.30,.20,d),g.ss(.45,.55,x)),(.42,.42,.42),(.09,.09,.09))
def mats_(f): f.M=dict(shirt=cloth('shirt',(.36,.36,.36),pat=floral,k=.25,dirt=.65,blood=.7,tint=True),lining=cloth('lining',(.22,.22,.22),k=.3,dirt=.6,tint=True),belt=cloth('belt',(.16,.020,.030),k=.3,dirt=.4,rough=.5),boot=LEA('boot',(.14,.016,.022),.35),dark=LEA('dark',(.02,.015,.015)),metal=mats.gold('metal'),gem=mats.gem('gem',(.03,.35,.20),glow=.3))
def sheets(f): full(f,PROG); skirt(f,'sk',f.dress,.04,2*math.pi-.04,10.34,lambda a:4.7+.9*rag(a,5.,9),off=.045,flare=.75,folds=9,amp=.14,nu=89,nv=29,mat='shirt',lining='lining',over=(),frames=34,wave=.6,follow=.6)
def head(f,Q=1.,seed=13):
    hb=hm(.92,.2,.5,name='hairb'); s=face(f,Q,seed,scalp=(hline(HF),'1a1614',0.45),**{**ZF,'base':'9aa694','lips':'52343c'},brow=BROWF,browm=hb,brown=300,lashm=hb,lash=(.050,.014,50,.0013),extra=deadskin(3.7,.65)); longhair(s,f,Q,hm(.93,.2,.42,name='hair'),hline(HF,patch=patches(4.2,.22)),part=.22,L=2.4,dL=1.2,wave=.05,lay=.10,lift=.18,clump=.94,n=60000,ng=700,fwd=.75,drop=8.0,facefree=True); return s
def rigid(f): rig(f,belt=('belt',))
LOW=dict(tris=4800,far=1400,close=.13,sheets=dict(sk=(8,6)),plugcol=(.020,.008,.010))

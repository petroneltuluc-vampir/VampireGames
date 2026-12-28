from kit import *
PROG='story'
def build(q=1):
    f=Fig('nero',CAST['nero'](),'m',curl=[.25,.33,.38,.42,.46],spread=.05,headk=1.0); pants(f,10.2,2.2,.08,.04,frames=20); shirt(f,'shirt',nk=.02,sleeve=.86,bot=9.8,off=.11,grow=.09,over=('pants',),cuff=False,frames=32); f.grids(); return f
def mats_(f):
    dk=velv((.016,.012,.018),(.4,.3,.5)); gt=goldt(); cr=velv((.27,.008,.016),(1.,.28,.30),k=.7)
    f.M=dict(pants=cloth('pants',(.020,.017,.020),k=.3),shirt=mats.velvet('shirt',(.020,.014,.020),sheen=(.5,.35,.5),k=.45),lining=mats.satin('lining',(.20,.006,.012)),skirt=edge('skirt',dk,gt,uw=.0,vw=.075,both=False,inner=(1.5,1.9)),cape=mats.velvet('cape',(.27,.008,.016),sheen=(1.,.28,.30),k=.7),toga=edge('toga',cr,gt,uw=.022,vw=.022,inner=(1.6,2.0)),gold=mats.gold(),gem=mats.gem('gem',(.80,.01,.03)),blood=coated('blood',(.42,.006,.010),rough=.12),red=coated('red',(.40,.008,.012),rough=.14),white=cloth('white',(.72,.68,.60),k=.08,rough=.5),plast=coated('plast',(.62,.60,.55),rough=.3),boot=LEA('boot',(.050,.022,.015),.36),dark=LEA('dark',(.018,.014,.013)),belt=LEA('belt',(.075,.030,.018)),horn=mats.horn('horn',rough=.22))
def sheets(f):
    full(f,PROG); skirt(f,'sk',f.dress,.02,2*math.pi-.02,10.15,5.3,off=.06,flare=.45,folds=13,amp=.11,nu=97,nv=25,mat='skirt',lining='lining',over=('pants',),frames=30,wave=.4,follow=.75); capew(f,'cape',capetop(f,2.0),hidetop=True,mat='toga',lining='lining',over=('nero_u','@sk'),out=.15,flare=1.75,folds=7,back=1.5,amp=.34,frames=40,quality=4,nu=61,nv=49,y0=1.3)
def head(f,Q=1.,seed=21):
    hb=hm(.88,.3,.35,name='hairb'); s=face(f,Q,seed,scalp=(hline(HS),'1e1512',0.85),**{**VAMP,'base':'e2c0ae','lips':'8c2c30','socket':.42,'socketcol':'74404a','flush':.42,'flushcol':'c4584c'},lines=.30,lipgloss=.28,stub=.22,stubcol='6e6266',brow=BROWM,browm=hb,browL=.095,brown=900,lashm=hb); curls(s,f,Q,hm(.86,.35,.28,coat=.12),hline([y+.02 for y in HS]),L=.62,n=80000); s.fangs(mats.tooth(col=(.9,.84,.72)),x=.130,L=.13,r=.026,out=.006); return s
def rigid(f): rig(f,head=('gold',),boots=4.95,bootm=('boot','dark','belt','gold'),belt=('gold','gem','blood','white','red','plast'),extra=[chestr(('gold','gem'),13.4,15.2)])
LOW=dict(tris=7400,far=2100,close=.17,sheets=dict(sk=(6,5),cape=(4,4)))

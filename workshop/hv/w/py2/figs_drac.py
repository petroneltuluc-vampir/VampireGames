from kit import *
PROG='story'
def OP(y): return .04+.05*ss(12.5,14.3,y)
def build(q=1):
    f=Fig('drac',CAST['drac'](),'m',curl=[.22,.32,.38,.44,.48],spread=.05,headk=1.03,shape=slim(waist=.10,belly=.16,chest=.02)); pants(f,10.3,2.2,.10,.06,frames=20); shirt(f,'coat',nk=.12,sleeve=1.80,bot=9.8,off=.16,grow=.075,over=('pants',),frames=30); f.grids(); return f
def mats_(f):
    dm=lambda g:(lambda p,q:g.pbr(base=g.mix(1.,q,g.mix(g.noise(p,4.,4.,.6),(.7,)*3,(1.2,)*3),'MULTIPLY'),rough=.55,sheen=.5,sheentint=(1.,.35,.35),spec=.35,normal=g.bump(g.noise(p,60.,2.,.5),.25,.012)))(g.pos(),damask((.016,.010,.014),(.125,.008,.014))(g)); gt=goldt(); vb=velv((.013,.010,.017),(.35,.35,.6))
    f.M=dict(pants=mats.velvet('pants',(.020,.016,.022),sheen=(.4,.3,.5),k=.35),coat=cloth('coat',(.06,.01,.015),pat=damask((.016,.010,.014),(.125,.008,.014)),k=.25,rough=.55,sheen=.5,sheencol=(1.,.35,.35)),coat2=edge('coat2',dm,gt,uw=.040,vw=.030,inner=(1.5,1.9)),cape2=edge('cape2',vb,gt,uw=.018,vw=.020,inner=(1.6,1.95)),lining=mats.satin('lining',(.34,.008,.014)),red=mats.satin('red',(.36,.010,.016)),gold=mats.gold(),metal=mats.steel('metal',rough=.26),gem=mats.gem('gem',(.85,.01,.03),glow=.9),fur=cloth('fur',(.035,.028,.030)),horn=mats.horn('horn',rough=.2),boot=LEA('boot',(.020,.014,.016),.32),dark=LEA('dark',(.012,.010,.011)))
def sheets(f):
    full(f,PROG); coatskirt(f,'sk',10.3,2.3,gap=.16,flare=1.0,folds=5,amp=.17,mat='coat2',wave=.7); capew(f,'cape',capetop(f,2.1),hidetop=True,mat='cape2',lining='lining',over=('drac_u','@skl','@skr'),out=.12,flare=2.15,folds=7,back=1.9,amp=.36,frames=40,quality=4,nu=61,nv=49,y0=.7)
def head(f,Q=1.,seed=25):
    hb=hc((.40,.39,.41),.32,.25,name='hairb'); sm=hc((.74,.74,.78),.24,.08,name='hair'); s=face(f,Q,seed,browcol='6a6664',scalp=(hline(HM),'9a9894',0.6),**{**VAMP,'base':'d8c4b6','lips':'905a56','socket':.72,'socketcol':'553842','veins':.42,'glow':.45},lines=.62,brow=BROWM,browm=hb,browL=.120,brown=1000,lashm=hb); ex_=s.b.extra; s.b.extra=None; swept(s,f,Q,sm,hline([y+.03 for y in HM]),L=2.9,top=.0,lay=.045,neck=2.4,clump=.86,wave=.045); x_=lambda P:np.abs(P[:,0]); beard(s,f,Q,hb,n=80000,L=.13,chinL=.78,chinw=.36,mo=.15,curlg=.10,frizz=.015,spread=.05,clump=.10,cheek=1.02,sideL=.10,grey=lambda P:np.clip(.55+.5*ss(.45,.15,np.abs(P[:,0])),0,1),gmat=hc((.76,.76,.80),.24,.08)); s.b.extra=ex_; s.fangs(mats.tooth(col=(.88,.80,.66)),x=.128,L=.16,r=.027,out=.006)
    hf=hair2('nfur',G,rough=.45); furon(f,'fur',hf,.30,46000,D=lambda q:np.stack([np.sign(q[:,0])*.6,-.6*np.ones(len(q)),.1*np.sign(q[:,2])],1),lift=.6,clump=.14,r=.0058,Q=Q,col=lambda q,r:np.where(r.rand(len(q),1)<.16,.20,.032)*np.array([1.,.92,.95])*(.6+.8*r.rand(len(q),1))); return s
def rigid(f): rig(f,head=('metal','gold','gem'),boots=5.7,bootm=('boot','dark','gold'),belt=('gold','gem','red'),extra=[chestr(('gold','gem','red'),11.0,14.6)])
LOW=dict(tris=7600,far=2100,close=.17,sheets=dict(skl=(6,5),skr=(6,5),cape=(4,4)))

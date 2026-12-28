from kit import *
PROG='story'
def build(q=1):
    f=Fig('ada',CAST['ada'](),'f',curl=[.2,.28,.32,.36,.40],spread=.12,handk=1.05,headk=1.02,shape=slim(waist=.09,yw=11.0)); pants(f,10.7,2.2,.05,.02,frames=12); shirt(f,'shirt',nk=.10,sleeve=.42,bot=10.2,off=.045,grow=.02,over=('pants',),frames=14,cuff=False); f.grids(); return f
def lace(name='shirt'):
    g=G(name); p=g.pos(); v=g.voro(p,9.,'DISTANCE_TO_EDGE'); w=g.voro(p,3.2,'F1'); k=g.m('MAXIMUM',g.ss(.10,.04,v),g.mul(g.ss(.22,.16,w),.9)); return g.out(g.pbr(base=g.mix(k,(.045,.022,.026),(.010,.007,.010)),rough=.7,sheen=.4,spec=.2,normal=g.bump(k,.3,.02)))
DRESS=dict(ada=(.30,.008,.030),mira=(.74,.70,.72))
def mats_(f):
    who=getattr(f,'sis',None); dc=DRESS.get(who,(.42,.40,.41)); lo=tuple(x*.55 for x in dc); hi=tuple(min(1,x*1.15) for x in dc)
    st=lambda g:(lambda p:(lambda n,w:g.pbr(base=g.mix(n,lo,hi),rough=g.add(.27,g.mul(n,.15)),sheen=.4,sheentint=tuple(min(1,x*2+.25) for x in dc),spec=.6,normal=g.bump(g.add(g.mul(w,.4),n),.2,.03)))(g.noise(p,1.8,3.,.5),g.noise(g.vscale(p,(1,1,18)),5.,2.,.5)))(g.pos()); lc=lambda g:(lambda p:(lambda v:g.pbr(base=g.mix(g.ss(.10,.04,v),(.09,.010,.018),(.012,.008,.010)),rough=.7,sheen=.3))(g.voro(p,8.,'DISTANCE_TO_EDGE')))(g.pos())
    f.M=dict(pants=cloth('pants',(.014,.011,.014),k=.3),shirt=lace(),red=mats.satin('red',(.36,.008,.024),rough=.26),vest=g_('vest',st),dress=edge('dress',st,lc,uw=.0,vw=.10,both=False),lining=mats.satin('lining',(.050,.010,.016)),gold=mats.gold(tint=(.90,.55,.32)),dark=cloth('dark',(.012,.008,.011),k=.3),glove=mats.satin('glove',(.022,.012,.018),rough=.34),coat=cloth('coat',(.03,.08,.03)),boot=LEA('boot',(.022,.012,.015),.26),horn=mats.horn('horn',rough=.2))
    if not who: f.M['vest']['tn']=f.M['dress']['tn']=.36
def g_(name,fn): g=G(name); return g.out(fn(g))
def sheets(f): full(f,PROG); skirt(f,'sk',f.dress,math.pi+.03,3*math.pi-.03,10.55,lambda a:5.6-4.1*ss(.35,2.5,np.abs((np.asarray(a)+np.pi)%(2*np.pi)-np.pi)),off=.05,flare=1.35,folds=9,amp=.20,nu=101,nv=37,mat='dress',lining='lining',over=('pants',),frames=40,wave=.8,follow=.55)
def head(f,Q=1.,seed=26):
    who=getattr(f,'sis',None); hb=hm(.95,.3,.32,name='hairb'); e=f.hv.eyes['l'][0]; s=face(f,Q,seed,scalp=(hline(HF),'15100f',0.8),**{**VAMP,'base':'e6c8b8','lips':'9c1626','socket':.30,'socketcol':'84525c','flush':.24,'flushcol':'d07c74','veins':.10,'lipgloss':.20},liner=.70,rough=.40,pores=.40,mottle=.35,brow=BROWF,browm=hb,browL=.068,brown=520,lashm=hm(.98,.1,.3,name='hairl'),lash=(.090,.028,84,.0014),extra=makeup(e,'3c1420','b0505c')); m=hm(.97,.2,.22,name='hair',coat=.15); longhair(s,f,Q,m,hline(HF),part=.13 if who!='mira' else -.13,L=3.1,wave=.15,wavef=1.7,lay=.27,lift=.34,clump=.76,n=115000,fwd=.45); s.fangs(mats.tooth(col=(.92,.87,.76)),x=.115,L=.095,r=.019,out=.004); return s
def rigid(f): rig(f,boots=5.2,bootm=('boot','dark','red'),belt=('red','coat'))
LOW=dict(tris=6400,far=1800,close=.17,sheets=dict(sk=(6,5)))

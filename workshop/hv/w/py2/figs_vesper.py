from kit import *
PROG='story'
def build(q=1):
    f=Fig('vesper',CAST['vesper'](),'m',curl=[.2,.28,.34,.38,.42],spread=.09,headk=1.05,shape=slim(waist=.18,belly=.16,chest=.02),neckk=1.03); pants(f,10.3,2.2,.06,.03,frames=16); shirt(f,'shirt',nk=.10,sleeve=1.86,bot=9.8,off=.075,grow=.045,over=('pants',),frames=22); f.grids(); return f
def mats_(f):
    def ribs(g,u,v,d):
        k=None
        for i in range(1,6): q=g.ss(.0085,.0040,g.m('ABSOLUTE',g.add(u,-i/6.))); k=q if k is None else g.m('MAXIMUM',k,q)
        return k
    mem=lambda g:(lambda p:(lambda n,v:g.pbr(base=g.mix(n,(.030,.018,.030),(.070,.036,.058)),rough=g.add(.36,g.mul(n,.2)),spec=.5,sheen=.25,sheentint=(.6,.4,.8),normal=g.bump(g.add(g.mul(v,.8),n),.35,.02)))(g.noise(p,3.,5.,.65),g.voro(p,5.,'DISTANCE_TO_EDGE')))(g.pos()); bone=lambda g:(lambda p:g.pbr(base=g.mix(g.noise(p,9.,4.,.6),(.16,.10,.11),(.30,.21,.20)),rough=.4,spec=.5))(g.pos())
    f.M=dict(pants=LEA('pants',(.022,.020,.028),.38),shirt=LEA('shirt',(.030,.026,.038),.40),lining=mats.satin('lining',(.12,.020,.085)),vest=LEA('vest',(.050,.040,.060),.32),wing=edge('wing',mem,bone,uw=.012,vw=.010,pat=ribs),fur=cloth('fur',(.055,.040,.050)),metal=mats.steel('metal',rough=.24),gem=mats.gem('gem',(.38,.03,.75)),horn=mats.horn('horn',rough=.22),belt=LEA('belt',(.045,.030,.036)),leather=LEA('leather',(.036,.026,.034),.34),boot=LEA('boot',(.020,.016,.022),.32),dark=LEA('dark',(.012,.010,.013)))
def sheets(f): full(f,PROG); capew(f,'cape',capetop(f,2.05,up=-.45),hidetop=True,mat='wing',lining='lining',over=('vesper_u',),out=.12,flare=2.35,folds=6,back=1.75,amp=.30,frames=40,quality=4,nu=73,nv=49,y0=1.1,bot=lambda u:1.75*np.abs(np.sin(np.pi*6*u))**.8,key='scallop')
def head(f,Q=1.,seed=22):
    hb=hm(.97,.1,.35,name='hairb'); s=face(f,Q,seed,**{**VAMP,'base':'a4a7b6','lips':'5c4454','socket':.70,'socketcol':'352a40','flush':.40,'flushcol':'7c5a72','veins':.42,'iris':'e06808','inner':'ffd040','glow':.55},veincol=(.10,.06,.20),sclera=(.40,.20,.14),pupil=.24,lines=.24,brow=[(.095,8.345),(.20,8.395),(.36,8.490),(.50,8.555),(.62,8.520)],browm=hb,browL=.060,brown=420,lashm=hb,extra=lambda V,c:c*(1-(ss(8.55,9.1,V[:,1])*.25)[:,None])+np.array(rgb('6a6880'))*(ss(8.55,9.1,V[:,1])*.25)[:,None]); s.fangs(mats.tooth(col=(.88,.82,.68)),x=.105,L=.20,r=.024,out=.008); hf=hair2('nfur',G,rough=.5); furon(f,'fur',hf,.30,22000,D=lambda q:nz((q-np.array([0,14.9,-.3]))*np.array([1,.1,1]))+np.array([0,-.25,0]),lift=.7,r=.0055,Q=Q,col=lambda q,r:np.array([.075,.052,.066])*(.5+.9*r.rand(len(q),1))); return s
def rigid(f): rig(f,boots=5.7,bootm=('boot','dark','horn'),belt=('belt','metal','gem'),extra=[chestr(('metal','gem'),13.3,14.8)]+[lambda P,k,s=s:((k in('horn','vest'))&(P[:,1]>13.6)&(P[:,0]*s>1.4)&(f.bare.d(P)>.20),{('L' if s>0 else 'R')+'_UpperArm':.5,('L' if s>0 else 'R')+'_Clavicle':.5}) for s in(1,-1)])
LOW=dict(tris=7200,far=2100,close=.15,ucell=.036,sheets=dict(cape=(4,4)))

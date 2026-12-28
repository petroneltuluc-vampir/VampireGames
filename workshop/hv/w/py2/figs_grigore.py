from kit import *
PROG='story'
def build(q=1):
    f=Fig('grigore',CAST['grigore'](),'m',curl=[.25,.40,.48,.52,.58],spread=.10,headk=1.02); pants(f,10.2,2.2,.08,.04,frames=14); A=f.A; shirt(f,'shirt',nk=.20,sleeve=1.70,bot=9.7,off=lambda P:.13+.30*ss(1.0,1.7,A.arm(P))*(A.armness(P)>0),grow=.12,over=('pants',),cuff=False,ragged=.14,frames=36); f.grids(); return f
CG=(.030,.050,.030)
def mats_(f): f.M=dict(pants=cloth('pants',(.018,.018,.015),k=.3),shirt=cloth('shirt',CG,k=.35,weave=45,dirt=.65,dirtcol=(.022,.018,.012),wear=.25),robe=cloth('robe',CG,k=.35,weave=45,dirt=.8,dirtcol=(.022,.018,.012),wear=.25),lining=cloth('lining',(.020,.024,.017),k=.3),cape=cloth('cape',(.040,.064,.038),k=.35,weave=45,dirt=.6,dirtcol=(.022,.018,.012),wear=.3),dark=cloth('dark',(.014,.016,.012)),belt=cloth('belt',(.22,.165,.090),k=.4,weave=30,dirt=.5),bone=mats.horn('bone',rough=.42),metal=mats.steel('metal',rough=.42),glow=mats.glow('glow',(.10,1.,.28),3.),band=cloth('band',(.34,.29,.20),k=.3,dirt=.6,weave=80),horn=mats.horn('horn',rough=.3),boot=LEA('boot',(.040,.028,.018),.55))
def sheets(f): full(f,PROG); skirt(f,'sk',f.dress,.03,2*math.pi-.03,10.2,lambda a:1.15+.75*np.abs(rag(a,3.,13)),off=.06,flare=1.05,folds=9,amp=.20,nu=97,nv=37,mat='robe',lining='lining',over=('pants',),frames=36,wave=.7,follow=.60)
def head(f,Q=1.,seed=23):
    hb=hc((.50,.50,.48),.4,.2,name='hairb'); s=face(f,Q,seed,browcol='8a887e',base='b7b09a',lips='6a5650',socket=.95,socketcol='2a2024',flush=.15,flushcol='7c5a50',veins=.60,veincol=(.08,.12,.10),iris='18b048',inner='c8ff80',glow=.80,pupil=.16,sclera=(.62,.62,.46),mottle=1.0,lines=.75,rough=.46,brow=BROWM,browm=hb,browL=.130,brown=460,lashm=hb,lash=(.028,.008,36,.0012)); s.fangs(mats.tooth(col=(.80,.70,.48)),x=.110,L=.12,r=.022,out=.006); return s
def rigid(f): rig(f,head=('cape','dark'),boots=2.7,belt=('belt','bone','dark'),extra=[chestr(('bone','metal','glow','belt','dark'),11.9,14.7)])
LOW=dict(tris=7200,far=2100,close=.17,sheets=dict(sk=(5,5)))

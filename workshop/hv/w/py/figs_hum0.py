from kit import *
PROG='crowd'
def build(q=1):
    f=Fig('hum0',CAST['hum0'](),'m',curl=[.3,.38,.42,.46,.5],spread=.03,headk=1.03,shape=slim(waist=.05,belly=.08)); pants(f,10.2,.95,.10,.08,wide=.05,frames=30,tuck=False); shirt(f,'shirt',nk=.02,sleeve=1.92,bot=9.45,off=.15,grow=.10,over=('pants',),frames=34); f.grids(); return f
def mats_(f): f.M=dict(pants=denim('pants',(.040,.065,.15)),shirt=cloth('shirt',(.42,.40,.38),k=.22,weave=80,sheen=.4,tint=True),dark=cloth('dark',(.06,.06,.065)),band=cloth('band',(.040,.050,.032),k=.3),belt=cloth('belt',(.030,.028,.024)),metal=mats.steel('metal',rough=.35),white=cloth('white',(.62,.58,.50),k=.12,sheen=.05,rough=.6),plast=cloth('plast',(.36,.045,.035),k=.2,rough=.6))
def head(f,Q=1.,seed=2):
    hb=hm(.72,.5,.35,name='hairb'); s=face(f,Q,seed,browcol='281a11',scalp=(hline(HS),'2c1c12',0.8),base='dba684',lips='b0685c',socket=.18,socketcol='a86a5c',flush=.42,flushcol='c8604c',veins=.0,iris='3c5a3a',inner='8a7a3c',glow=0.,stub=.16,stubcol='8a6a5c',brow=BROWH,browm=hb,lashm=hb,browL=.075); hr=hm(.70,.55,.32,name='hair'); cropped(s,f,Q,hr,hline(HS),L=lambda P:.14+.50*ss(8.50,8.95,P[:,1]),D=lambda P:comb('side')(P)+ss(8.60,8.90,P[:,1])[:,None]*np.stack([.35*np.sin(P[:,2]*9),.45+0*P[:,1],.35*ss(.2,.9,P[:,2])],1),lift=lambda P:.18+.42*ss(8.6,9.,P[:,1]),clump=.13,cl=.75,spread=.10,n=90000,grav=.45); return s
def rigid(f): rig(f,back=('band','belt','metal'))
LOW=dict(tris=5000,far=1400,close=.17)

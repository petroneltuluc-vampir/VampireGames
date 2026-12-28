from kit import *
PROG='story'
def OP(y): return .30+.22*ss(10.6,13.3,y)-.20*ss(13.6,14.7,y)
def build(q=1):
    f=Fig('emil',CAST['emil'](),'m',curl=[.3,.38,.42,.46,.5],spread=.03,headk=1.03); pants(f,10.25,.95,.12,.08,wide=.05,frames=28,tuck=False); shirt(f,'shirt',nk=.05,sleeve=1.80,bot=9.8,off=.075,grow=.05,over=('pants',),frames=20); shirt(f,'coat',nk=.0,sleeve=1.44,bot=9.8,off=.165,grow=.10,opening=OP,over=('shirt','pants'),frames=32); f.grids(); return f
WH=(.72,.69,.63)
def clear():
    g=G('glass'); t=g.t; a=t.nodes.new('ShaderNodeBsdfTransparent'); b=t.nodes.new('ShaderNodeBsdfGlossy'); b.inputs['Roughness'].default_value=.02; f=t.nodes.new('ShaderNodeFresnel'); f.inputs['IOR'].default_value=1.35; m=t.nodes.new('ShaderNodeMixShader'); t.links.new(f.outputs[0],m.inputs[0]); t.links.new(a.outputs[0],m.inputs[1]); t.links.new(b.outputs[0],m.inputs[2]); return g.out(m.outputs[0])
def mats_(f): f.M=dict(pants=cloth('pants',(.062,.052,.042),k=.3,weave=80,dirt=.35),shirt=cloth('shirt',(.34,.43,.56),k=.16,weave=90),coat=cloth('coat',WH,k=.12,weave=90,dirt=.22,dirtcol=(.26,.17,.11)),coat2=cloth('coat2',WH,k=.12,weave=90,dirt=.45,dirtcol=(.26,.17,.11),blood=.35),lining=cloth('lining',(.58,.55,.49),k=.12),red=cloth('red',(.16,.030,.045),k=.3,rough=.5),metal=mats.steel('metal',rough=.28),dark=LEA('dark',(.018,.016,.016)),rubber=mats.rubber('rubber',(.016,.018,.024)),glass=clear(),belt=LEA('belt',(.045,.026,.016)),band=cloth('band',(.66,.60,.50),k=.18,weave=90,blood=.8),boot=LEA('boot',(.085,.040,.020),.36),white=cloth('white',WH))
def sheets(f): full(f,PROG); coatskirt(f,'sk',10.52,5.2,gap=.36,vent=False,flare=.55,folds=5,amp=.11,mat='coat2',nu=47,nv=27,wave=.55,frames=30)
def head(f,Q=1.,seed=28):
    hb=hm(.62,.4,.4,name='hairb'); hr=hm(.60,.45,.32); gm=hc((.42,.40,.38),.34,.2); s=face(f,Q,seed,browcol='33241a',scalp=(hline(HS),'3e2c20',0.65),base='d9ab8d',lips='a86a5e',socket=.42,socketcol='8a5e58',flush=.40,flushcol='bf6650',veins=.05,iris='3a5670',inner='7a9aa8',glow=0.,lines=.48,stub=.38,stubcol='7c7470',brow=BROWH,browm=hb,browL=.085,brown=640,lashm=hb,lash=(.040,.012,54,.0012)); cropped(s,f,Q,hr,lambda P:hline([y+.05 for y in HS])(P),L=lambda P:.15+.42*ss(8.55,8.95,P[:,1]),D=lambda P:comb('side')(P)*np.array([1,.4,1])+np.array([0,0,.25]),lift=lambda P:.14+.26*ss(8.6,9.,P[:,1]),clump=.12,cl=.7,spread=.07,frizz=.05,n=90000,grav=.40); cropped(s,f,Q,gm,lambda P:hline([y+.05 for y in HS])(P)*ss(8.75,8.35,P[:,1])*ss(-.35,.15,P[:,2]),L=.19,D=comb('back'),lift=.16,clump=.10,spread=.07,n=24000,name='silver'); return s
def rigid(f): rig(f,head=('metal','glass'),belt=('belt','metal'),extra=[chestr(('rubber','metal','red'),11.4,15.2)])
LOW=dict(tris=6000,far=1700,close=.17,sheets=dict(sk=(6,5)))

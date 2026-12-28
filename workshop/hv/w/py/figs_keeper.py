from kit import *
import person; person.FLOOD=True # very big thin ears
PROG='story'
def build(q=1):
    f=Fig('keeper',CAST['keeper'](),'m',curl=[.30,.42,.48,.52,.56],spread=.06,handk=1.10,headk=1.04); pants(f,10.35,2.2,.13,.08,frames=26); shirt(f,'shirt',nk=-.02,sleeve=1.02,bot=9.7,off=.10,grow=.09,over=('pants',),ragged=.05,frames=30); f.grids(); return f
def mats_(f): f.M=dict(pants=cloth('pants',(.034,.030,.028),k=.35,dirt=.5,weave=60),shirt=cloth('shirt',(.235,.205,.150),k=.34,weave=55,dirt=.65,dirtcol=(.055,.036,.020),wear=.2),apron=LEA('apron',(.105,.048,.022),.42),lining=cloth('lining',(.060,.042,.030)),leather=LEA('leather',(.105,.048,.022),.42),belt=LEA('belt',(.036,.020,.013),.42),metal=mats.steel('metal',rough=.34),steel2=mats.steel('steel2',rough=.30),gold=mats.gold('gold',rough=.26) if hasattr(mats,'gold') else mats.steel('gold',rough=.26),band=cloth('band',(.46,.39,.27),k=.24,dirt=.55,dirtcol=(.10,.050,.030),weave=80),horn=mats.horn('horn',rough=.28),dark=LEA('dark',(.012,.012,.013)),boot=LEA('boot',(.040,.024,.016),.44))
def sheets(f): full(f,PROG); skirt(f,'ap',f.dress,-1.30,1.30,10.45,lambda a:4.6+.22*rag(a,5.,13),off=.12,flare=.24,folds=3,amp=.05,nu=49,nv=31,mat='apron',lining='lining',over=('pants','shirt'),frames=32,wave=.3,follow=.70)
def head(f,Q=1.,seed=31):
    s=face(f,Q,seed,base='9a968e',lips='54403e',socket=.80,socketcol='3a3036',flush=.10,flushcol='6e4e4e',veins=.75,veincol=(.10,.09,.16),iris='b0a090',inner='d0c8b8',glow=0.,mottle=.95,lines=.75,rough=.44,stub=.30,stubcol='6a625c',pores=.75); s.fangs(mats.tooth(col=(.82,.72,.50)),x=.155,L=.17,r=.034,out=.008); return s
def rigid(f): rig(f,head=('band',),boots=4.8,bootm=('boot','dark','belt','metal'),belt=('belt','metal','leather','steel2'),extra=[chestr(('leather','steel2','gold','metal'),11.2,15.6)])
LOW=dict(hang=('ap0',('steel2','metal','belt'),6.,9.95),sheetk=.95,tris=7600,far=2100,close=.17,sheets=dict(ap=(6,5)))

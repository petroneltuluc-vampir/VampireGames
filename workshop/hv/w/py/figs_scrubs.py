from kit import *
import faces, figs_me
PATCH=(figs_me,); PROG='story' # the hero in his first night: blue scrubs, a plaster on the neck, a bandage in the crook of the arm where they took the blood
def build(q=1):
    f=Fig('scrubs',faces.vlad(2),'m',curl=[.25,.35,.42,.48,.52],spread=.05,headk=1.04,shape=figs_me.slim(waist=.13,belly=.20,chest=.03)); pants(f,10.45,1.0,.12,.08,wide=.10,frames=28,tuck=False); shirt(f,'shirt',nk=.02,sleeve=.84,bot=9.25,off=.15,grow=.09,neckv=1.10,neckw=.62,over=('pants',),frames=30,cuff=False,pinbot=False); f.grids(); return f
BL=(.036,.120,.270)
def stain(g): # dried blood on the collar, under the plaster
    d=g.n('ShaderNodeVectorMath',{'operation':'DISTANCE'},i0=g.warp(g.pos(),.35,2.2),i1=(.85,-.35,14.95)).outputs['Value']; q=g.noise(g.pos(),3.2,4.,.6); return g.mix(g.mul(g.ss(1.18,.88,g.add(d,g.mul(q,.7))),.78),BL,(.055,.007,.007))
def mats_(f): f.M=dict(pants=cloth('pants',BL,k=.30,weave=80,dirt=.45),shirt=cloth('shirt',BL,k=.30,weave=80,dirt=.22,pat=stain),white=cloth('white',(.74,.69,.60),k=.12,weave=80,dirt=.12),band=cloth('band',(.70,.62,.50),k=.18,weave=90,dirt=.20),red=cloth('red',(.36,.010,.014),k=.15),metal=mats.steel('metal',rough=.3),dark=LEA('dark',(.02,.02,.022)),plast=cloth('plast',(.56,.54,.50),k=.12,rough=.55,dirt=.35),rubber=LEA('rubber',(.05,.05,.055)))
def sheets(f): full(f,PROG)
def head(f,Q=1.,seed=1): return figs_me.head(f,Q,seed)
def rigid(f): rig(f)
LOW=dict(tris=6900,far=2050,close=.21)

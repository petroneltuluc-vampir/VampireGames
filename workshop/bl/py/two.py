import sys,os; sys.path.insert(0,'.')
from studio import *; from groom import *; import mats, sculpted
OUT=sys.argv[1]; W=int(sys.argv[2]); SPP=int(sys.argv[3]); Q=float(sys.argv[4]) if len(sys.argv)>4 else 1.; who=os.environ.get('WHO','gogmog'); F_=who=='idada'; NOHAIR='bald' in sys.argv
reset(W,W*5//4,SPP,threads=int(os.environ.get('TH','0'))); C='../cc/out/'+who; rng=np.random.RandomState(5)
class HD2(Head):
    def __init__(s,v): s.o=np.array(v[:3]); s.s,s.yaw,s.pit,s.rol=v[3:7]
    def g(s,p): return s.inn(p)+np.array([0,8.25,.35])
    def w(s,g): return s.out(np.asarray(g,float)-np.array([0,8.25,.35]))
HS=[HD2([float(x) for x in l.split()]) for l in open(C+'.hd')]
def alien(name,rough=.42,sss=.40,coat=.12):
    "old, wrinkled, slightly wet skin"
    g=G(name); p=g.pos(); c=g.attr('Col'); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); n1=g.noise(p,3.,5.,.6); n2=g.noise(p,15.,4.,.6); n3=g.noise(p,60.,2.,.5)
    c=g.mix(g.mul(g.ss(.44,.70,n1),.40),c,g.mix(1.,c,(.70,.60,.80),'MULTIPLY')); c=g.mix(g.mul(g.ss(.46,.72,n2),.45),c,g.mix(1.,c,(.62,.52,.66),'MULTIPLY')); c=g.mix(g.ss(.94,.55,cv),c,g.mix(1.,c,(.30,.17,.26),'MULTIPLY')); c=g.mix(g.mul(g.ss(.9,.55,ed),.22),c,g.mix(1.,c,(1.35,1.3,1.3),'MULTIPLY'))
    q=g.warp(p,.09,2.6); a=g.m('ABSOLUTE',g.add(g.noise(q,3.1,3.,.5),-.5)); c=g.mix(g.mul(g.ss(.014,.0,a),.35 if not F_ else .10),c,(.10,.05,.20))
    q2=g.warp(p,.05,11.); ln=g.voro(q2,13.,'DISTANCE_TO_EDGE'); ln2=g.voro(q2,27.,'DISTANCE_TO_EDGE'); po=g.voro(p,42.,'F1'); h=g.add(g.mul(g.ss(.0,.12,ln),.20 if not F_ else .10),g.add(g.mul(g.ss(.0,.12,ln2),.24),g.mul(g.ss(.0,.45,po),.55))); h=g.add(h,g.mul(n3,.35)); b1=g.bump(h,.40 if not F_ else .20,.013); b2=g.bump(n2,.22,.03,b1)
    r=g.add(rough,g.mul(g.add(n2,-.5),.34)); return g.out(g.pbr(base=c,rough=r,normal=b2,sss=sss,radius=(1.,.42,.36) if not F_ else (.9,.45,.60),sssscale=.075,spec=.48,coat=coat,coatrough=.16,coatnormal=b2))
def wet(n,rough=.16): g=G(n); return g.out(g.pbr(base=g.attr('Col'),rough=rough,sss=.4,radius=(1.,.3,.2),sssscale=.05,spec=.6,coat=.7,coatrough=.06))
M=dict(skin=alien('alien'),lip=wet('wet'),tooth=mats.tooth(col=(.86,.78,.58) if not F_ else (.90,.86,.78)),mouth=wet('mouth',.25),horn=mats.horn('horn',rough=.36),gold=mats.gold(),gem=mats.gem('gem',(.80,.02,.03) if not F_ else (.02,.72,.42)),dark=mats.leather('dark',(.050,.026,.016)),suit=mats.leather('lace',(.09,.055,.03)),metal=mats.steel('metal',rough=.27),fur=mats.rubber('under',(.05,.035,.028) if not F_ else (.05,.022,.075),rough=.8))
sculpted.parts(who,M)
for l,sd,k in zip(open(C+'.eyes'),(3,8),(0,1)):
    v=np.array([float(x) for x in l.split()]); col=(('d89a12','c8b41c') if not F_ else ('18a868','20b478'))[k]; eye(v[:3],v[3],v[4:7],rgb(col),glow=.16,pupil=(.34,.38)[k],seed=sd,sclera=(.72,.62,.56),inner=rgb('ffd860') if not F_ else rgb('a8ffb0'),dark=rgb('5a2c04') if not F_ else rgb('053c34'),iris_r=.56,limbal=.86)
if not NOHAIR: exec(open('two_hair.py').read())
lights(np.array([0,8.0,.5]),flip=F_); (camera([float(os.environ.get('ZX','0')),float(os.environ.get('ZY','8.1')),.6],float(os.environ.get('ZH','3.9'))) if 'zoom' in sys.argv else camera([0,7.35,.6],6.55)); render(OUT,bloom=.2)

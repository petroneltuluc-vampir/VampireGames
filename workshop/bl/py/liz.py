import sys,os; sys.path.insert(0,'.')
from studio import *; import mats, sculpted
OUT=sys.argv[1]; W=int(sys.argv[2]); SPP=int(sys.argv[3]); who=os.environ.get('WHO','ssar'); F_=who=='zsira'
reset(W,W*5//4,SPP,threads=int(os.environ.get('TH','0')))
def hide_mat(name,rough=.50,fine=26.,sss=.10,radius=(.5,.4,.2),coat=.06,sheen=0.,wet=.0,film=0.):
    g=G(name); p=g.pos(); c=g.attr('Col'); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); n1=g.noise(p,3.,6.,.65); n2=g.noise(p,16.,5.,.65); q=g.warp(p,.05,7.); v=g.voro(q,fine,'DISTANCE_TO_EDGE'); v2=g.voro(q,fine*2.3,'F1')
    c=g.mix(g.mul(g.ss(.45,.72,n2),.45),c,g.mix(1.,c,(.62,.58,.50),'MULTIPLY')); c=g.mix(g.ss(.93,.50,cv),c,g.mix(1.,c,(.14,.11,.10),'MULTIPLY')); c=g.mix(g.mul(g.ss(1.05,1.6,cv),.0),c,(1,1,1)); hl=g.ss(.90,.55,ed); c=g.mix(g.mul(hl,.35),c,g.mix(1.,c,(1.5,1.45,1.3),'MULTIPLY')); c=g.mix(g.mul(g.ss(.10,.0,v),.35),c,g.mix(1.,c,(.4,.36,.32),'MULTIPLY'))
    h=g.add(g.mul(g.ss(.0,.14,v),.7),g.add(g.mul(v2,-.35),g.mul(n2,.9))); b=g.bump(h,.42,.016); r=g.add(rough,g.mul(g.add(n1,-.5),.35)); r=g.add(r,g.mul(g.ss(.92,.6,cv),.2)); k=dict(film=film,filmior=1.6) if film else {}
    return g.out(g.pbr(base=c,rough=r,normal=b,sss=sss,radius=radius,sssscale=.05,spec=.42,coat=coat,coatrough=.22,coatnormal=b,**k))
wetm=lambda n,rough=.18:(lambda g:g.out(g.pbr(base=g.attr('Col'),rough=rough,sss=.4,radius=(1.,.3,.2),sssscale=.06,spec=.6,coat=.6,coatrough=.08,normal=g.bump(g.noise(None,20.,4.,.6),.25,.015))))(G(n))
def cloth(name,rough=.78,k=52.):
    g=G(name); p=g.pos(); c=g.attr('Col'); cv=g.attr('cav','Fac'); w=g.m('ABSOLUTE',g.m('SINE',g.mul(g.n('ShaderNodeSeparateXYZ',Vector=g.warp(p,.02,6.)).outputs[1],k))); n=g.noise(p,3.,5.,.65); c=g.mix(g.ss(.9,.5,cv),c,g.mix(1.,c,(.25,.2,.2),'MULTIPLY')); c=g.mix(g.mul(g.ss(.45,.7,n),.45),c,g.mix(1.,c,(.45,.38,.34),'MULTIPLY')); return g.out(g.pbr(base=c,rough=rough,sheen=.25,sheentint=(1.,.7,.5),spec=.25,normal=g.bump(g.add(g.mul(w,.6),g.mul(g.noise(p,40.,3.,.6),.6)),.45,.012)))
M=dict(skin=hide_mat('hide'),horn=mats.horn(),tooth=mats.tooth(col=(.84,.74,.54)),lip=wetm('lip'),mouth=wetm('mouth',.3),shirt=cloth('shirt'),cape=cloth('rib',.62,40.),metal=mats.steel('metal',rough=.36,scratch=.8),gold=mats.gold('gold',tint=(.86,.52,.24),rough=.32,old=.92),dark=mats.leather('dark',(.060,.030,.016)))
if F_:
    g=G('frill'); p=g.pos(); c=g.attr('Col'); n=g.noise(p,9.,5.,.6); q=g.warp(p,.12,4.); vv=g.m('ABSOLUTE',g.add(g.noise(q,4.5,3.,.5),-.5)); c=g.mix(g.mul(g.ss(.03,.0,vv),.55),c,g.mix(1.,c,(.45,.10,.12),'MULTIPLY')); b=g.bump(g.add(g.mul(n,.6),g.mul(g.ss(.0,.04,vv),-.5)),.35,.02)
    a_=g.n('ShaderNodeBsdfTranslucent',Color=c,Normal=b).outputs[0]; bb=g.pbr(base=c,rough=.42,spec=.45,normal=b,sss=.2,radius=(1.,.4,.2),sssscale=.05); g.out(g.n('ShaderNodeMixShader',i0=.42,i1=bb,i2=a_).outputs[0]); M['cape']=g.mat
    M['metal']=mats.steel('metal',rough=.24); M['gold']=mats.gold(); M['gem']=mats.gem('gem',(.02,.75,.42)); M['skin']=hide_mat('hide',rough=.40,coat=.14,film=330.)
sculpted.parts(who,M)
for l,sd in zip(open('../cc/out/%s.eyes'%who),(3,8)):
    v=np.array([float(x) for x in l.split()]); eye(v[:3],v[3],v[4:7],rgb('f07808') if not F_ else rgb('e0b414'),slit=.20,glow=.35,seed=sd,sclera=(.42,.30,.10),inner=rgb('ffd040') if not F_ else rgb('b8ff60'),dark=rgb('5a1804'),iris_r=.80,limbal=.86)
lights(np.array([0,8.0,.5]),flip=F_); (camera([float(os.environ.get('ZX','0')),float(os.environ.get('ZY','7.95')),.6],float(os.environ.get('ZH','3.2'))) if 'zoom' in sys.argv else camera([0,7.42,.6],5.95)); render(OUT,bloom=.5)

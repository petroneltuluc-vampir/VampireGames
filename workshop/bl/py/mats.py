from lib import *
def steel(name='steel',rough=.30,scratch=.5,col=None,bumpk=.25):
    g=G(name); p=g.pos(); c=col if col is not None else g.attr('Col'); n=g.noise(p,6.,6.,.6); f=g.noise(g.vscale(p,(3,40,3)),9.,3.,.6); e=g.attr('edge','Fac'); cv=g.attr('cav','Fac'); wear=g.ss(.86,.62,e); dirt=g.ss(.80,.45,cv)
    c=g.mix(g.mul(dirt,.75),c,(.012,.010,.010)); c=g.mix(g.mul(wear,.45),c,g.mix(.5,c,(.75,.75,.78))); r=g.add(rough,g.mul(g.add(n,-.5),.35)); r=g.add(r,g.mul(dirt,.25)); r=g.add(r,g.mul(g.add(f,-.5),.12*scratch*2)); b=g.bump(g.add(g.mul(n,.6),g.mul(f,.25*scratch)),bumpk*.4,.012); return g.out(g.pbr(base=c,metal=1.,rough=r,normal=b))
def gold(name='gold',tint=(.95,.62,.25),rough=.24,old=.8):
    g=G(name); p=g.pos(); n=g.noise(p,9.,5.,.6); cv=g.attr('cav','Fac'); d=g.ss(.92,.45,cv); c=g.mix(g.mul(d,old),g.mix(g.mul(n,.35),tint+(1,) if len(tint)==3 else tint,(tint[0]*.72,tint[1]*.62,tint[2]*.5)),(.045,.022,.010)); r=g.add(rough,g.mul(g.add(n,-.45),.30)); return g.out(g.pbr(base=c,metal=1.,rough=g.add(r,g.mul(d,.3)),normal=g.bump(n,.10,.015)))
def velvet(name,col,sheen=(1.,.35,.35),rough=.85,k=1.,weave=60.):
    g=G(name); p=g.pos(); n=g.noise(p,4.,5.,.6); w=g.noise(p,weave,2.,.5); c=g.mix(n,tuple(x*.7 for x in col),tuple(min(1,x*1.25) for x in col)); return g.out(g.pbr(base=c,rough=rough,sheen=k,sheenrough=.35,sheentint=sheen,spec=.2,normal=g.bump(g.add(w,g.mul(n,.6)),.25,.012)))
def satin(name,col,rough=.32,aniso=.5):
    g=G(name); p=g.pos(); n=g.noise(p,2.2,3.,.5); w=g.noise(g.vscale(p,(1,1,18)),5.,2.,.5); c=g.mix(n,tuple(x*.65 for x in col),tuple(min(1,x*1.2) for x in col)); return g.out(g.pbr(base=c,rough=g.add(rough,g.mul(g.add(n,-.5),.2)),sheen=.35,sheentint=tuple(min(1,x*3+.2) for x in col),spec=.6,normal=g.bump(g.add(g.mul(w,.5),n),.20,.05)))
def brocade(name,rough=.5):
    g=G(name); c=g.attr('Col'); n=g.noise(None,70.,2.,.5); return g.out(g.pbr(base=c,rough=rough,sheen=.5,sheentint=(1.,.4,.4),spec=.4,normal=g.bump(n,.25,.01)))
def leather(name,col,rough=.42):
    g=G(name); p=g.pos(); v=g.voro(p,30.,'DISTANCE_TO_EDGE'); n=g.noise(p,5.,5.,.6); cv=g.attr('cav','Fac'); c=g.mix(n,tuple(x*.55 for x in col),tuple(min(1,x*1.3) for x in col)); c=g.mix(g.ss(.8,.4,cv),c,(.004,.003,.003)); return g.out(g.pbr(base=c,rough=g.add(rough,g.mul(g.add(n,-.5),.3)),spec=.5,coat=.1,normal=g.bump(g.add(g.mul(g.ss(0,.08,v),.7),g.mul(n,.8)),.35,.012)))
def gem(name,col,glow=.6):
    g=G(name); p=g.pos(); f=g.voro(p,7.,'F1'); lw=g.n('ShaderNodeLayerWeight',Blend=.35).outputs['Facing']; c=g.mix(lw,tuple(min(1,x*1.8) for x in col),tuple(x*.18 for x in col)); return g.out(g.pbr(base=c,rough=.06,spec=.9,coat=1.,coatrough=.02,emit=col,emits=g.mul(g.ss(.75,.0,lw),glow),normal=g.bump(f,.12,.04)))
def tooth(name='tooth',col=(.82,.74,.58)):
    g=G(name); n=g.noise(None,7.,4.,.6); return g.out(g.pbr(base=g.mix(n,col,tuple(x*.75 for x in col)),rough=.18,sss=.35,radius=(.6,.4,.25),sssscale=.05,spec=.6,coat=.5,coatrough=.05,normal=g.bump(n,.08,.01)))
def horn(name='horn',rough=.38):
    g=G(name); c=g.attr('Col'); n=g.noise(None,12.,5.,.6); cv=g.attr('cav','Fac'); c=g.mix(g.mul(g.ss(.9,.5,cv),.8),c,g.mix(1.,c,(.25,.18,.14),'MULTIPLY')); return g.out(g.pbr(base=c,rough=g.add(rough,g.mul(g.add(n,-.5),.3)),spec=.5,sss=.12,radius=(.5,.35,.2),sssscale=.05,coat=.2,coatrough=.2,normal=g.bump(n,.2,.01)))
def glow(name,col,k=8.):
    g=G(name); lw=g.n('ShaderNodeLayerWeight',Blend=.3).outputs['Facing']; return g.out(g.pbr(base=(.01,.01,.01),rough=.15,emit=g.mix(g.ss(.50,.0,lw),col,tuple(.82*x+.18 for x in col)),emits=k,coat=1.))
def rubber(name,col=(.012,.012,.015),rough=.42):
    g=G(name); p=g.pos(); n=g.noise(p,8.,5.,.6); cv=g.attr('cav','Fac'); c=g.mix(n,tuple(x*.6 for x in col),tuple(x*1.5 for x in col)); c=g.mix(g.ss(.8,.4,cv),c,tuple(x*.25 for x in col)); return g.out(g.pbr(base=c,rough=g.add(rough,g.mul(g.add(n,-.5),.25)),spec=.5,normal=g.bump(n,.10,.01)))
def lens(name,col=(.004,.006,.012)):
    g=G(name); return g.out(g.pbr(base=col,rough=.04,spec=.9,coat=1.,coatrough=.01,film=380.,filmior=1.5))

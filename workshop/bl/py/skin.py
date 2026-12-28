from lib import *
import mh
def human_skin(name,base,deep=(.55,.08,.04),rough=.44,sss=.55,scale=.10,radius=(1.,.30,.16),pores=1.,mottle=.5,veins=0.,veincol=(.12,.10,.28),spec=.45,coat=.08,wr=1.,dark=None):
    "real skin: colour from the mesh (Col), pores, fine lines, mottling, light that goes under the surface"
    g=G(name); p=g.pos(); c=g.attr('Col'); 
    n1=g.noise(p,3.2,5.,.6); n2=g.noise(p,14.,4.,.6); n3=g.noise(p,60.,2.,.5)
    c=g.mix(g.mul(g.ss(.42,.72,n1),.55*mottle),c,g.mix(1.,c,tuple(deep)+(1,),'MULTIPLY') if False else g.mix(.5,c,g.mix(1.,c,(1.05,.72,.70),'MULTIPLY')))
    c=g.mix(g.mul(g.ss(.40,.70,n2),.35*mottle),c,g.mix(1.,c,(.86,.80,.86),'MULTIPLY'))
    if veins:
        q=g.warp(p,.35,2.6); v=g.m('ABSOLUTE',g.add(g.noise(q,2.7,3.,.55),-.5)); v2=g.m('ABSOLUTE',g.add(g.noise(q,6.5,2.,.5),-.5)); k=g.m('MAXIMUM',g.ss(.020,.0,v),g.mul(g.ss(.022,.0,v2),.55)); k=g.mul(k,g.attr('veins','Fac')); c=g.mix(g.mul(k,veins),c,g.mix(.75,c,tuple(veincol)+(1,)))
    # height: pores, tiny lines, larger unevenness
    po=g.voro(p,34.,'F1',1.); po2=g.voro(p,62.,'F1',1.); q2=g.warp(p,.05,20.); ln=g.voro(q2,20.,'DISTANCE_TO_EDGE',1.)
    h=g.add(g.mul(g.ss(.0,.42,po),.55),g.add(g.mul(g.ss(.0,.4,po2),.30),g.mul(g.ss(.0,.10,ln),.40))); h=g.add(h,g.mul(n3,.35)); pk=g.attr('pore','Fac'); b1=g.bump(g.mul(h,g.add(.35,g.mul(pk,.65))),.42*pores,.010); b2=g.bump(n2,.12*wr,.03,b1)
    r=g.add(rough,g.mul(g.add(n2,-.5),.22)); r=g.add(r,g.mul(g.attr('oil','Fac'),-.12))
    sh=g.pbr(base=c,rough=r,normal=b2,sss=sss,radius=radius,sssscale=scale,spec=spec,coat=coat,coatrough=.28,coatnormal=b2); return g.out(sh)
def subdiv(V,F,data,n=1):
    "Catmull-Clark in numbers is not needed: Blender does it"; return V,F,data

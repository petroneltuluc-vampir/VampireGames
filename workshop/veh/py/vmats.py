# materials for the vehicles
from lib import *
BOUT='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/out/'
def nz_up(g): # how much a place looks up, 0..1
    return g.map(g.n('ShaderNodeSeparateXYZ',Vector=g.n('ShaderNodeNewGeometry').outputs['Normal']).outputs['Z'],-1,1,0,1)
def paint(name='paint',wear=1.,flake=.35,coat=1.,rough=.34,dirt=.8,metalfl=.25,under=(.46,.47,.50),chips=1.,grime=(.018,.014,.010)):
    "car paint: colour from the mesh, flakes under clear lacquer, chips and scratches on the edges, dirt in the grooves"
    g=G(name); p=g.pos(); c=g.attr('Col'); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); n=g.noise(p,3.2,6.,.62); n2=g.noise(p,24.,5.,.65); n3=g.noise(p,70.,3.,.6)
    fl=g.voro(p,190.,'F1',out='Color'); fv=g.n('ShaderNodeSeparateColor',Color=fl).outputs[0]
    c0=g.mix(g.mul(g.ss(.40,.75,n),.22),c,g.mix(1.,c,(.70,.68,.62),'MULTIPLY')); c0=g.mix(g.mul(g.ss(.80,1.,fv),flake*.35),c0,g.mix(1.,c0,(1.9,1.9,1.8),'MULTIPLY'))
    # chips
    ew=g.add(g.mul(g.add(1.,g.mul(ed,-1.)),1.6),g.mul(g.add(n2,-.5),1.5)); ew=g.add(ew,g.mul(g.add(n,-.5),.8)); chip=g.mul(g.ss(.36,.42,ew),wear); sc=g.noise(g.vscale(g.warp(p,.03,3.),(5,60,8)),3.,2.,.5); scr=g.mul(g.mul(g.ss(.70,.74,sc),g.ss(.52,.66,n)),.8*wear); spk=g.mul(g.mul(g.ss(.72,.76,n3),g.ss(.55,.70,n)),wear*chips); bare=g.m('MINIMUM',g.add(g.add(chip,scr),spk),1.)
    prim=g.mul(g.ss(.28,.36,ew),wear) # a rim of primer round the bare metal
    c1=g.mix(g.mul(prim,.55),c0,g.mix(1.,c0,(.45,.42,.38),'MULTIPLY')); c1=g.mix(bare,c1,g.mix(n2,under,tuple(x*.55 for x in under)))
    d=g.mul(g.ss(.92,.45,cv),dirt); dd=g.mul(g.mul(g.ss(.45,.75,n),g.ss(1.0,.75,cv)),.35*dirt); c2=g.mix(g.m('MINIMUM',g.add(d,dd),1.),c1,tuple(grime))
    r=g.add(rough,g.mul(g.add(n,-.5),.24)); r=g.add(r,g.mul(d,.35)); met=g.m('MAXIMUM',g.mul(bare,.95),metalfl); met=g.mul(met,g.add(1.,g.mul(d,-.9)))
    b=g.bump(g.add(g.mul(bare,-.5),g.mul(n3,.05)),.35,.006); b=g.bump(n2,.05,.01,b)
    ct=g.mul(g.mul(coat,g.add(1.,g.mul(bare,-1.))),g.add(1.,g.mul(d,-.8)))
    return g.out(g.pbr(base=c2,metal=met,rough=r,normal=b,coat=ct,coatrough=g.add(.045,g.mul(g.ss(.4,.8,n),.12)),spec=.5))
def steel(name='steel',rough=.30,scratch=.6,k=1.,brushed=0.,dirt=.8):
    g=G(name); p=g.pos(); c=g.attr('Col'); n=g.noise(p,5.,6.,.62); n2=g.noise(p,30.,4.,.6); f=g.noise(g.vscale(p,(4,70,4)),7.,3.,.6); ed=g.attr('edge','Fac'); cv=g.attr('cav','Fac'); w=g.ss(.90,.62,ed); d=g.mul(g.ss(.90,.45,cv),dirt); dd=g.mul(g.ss(.55,.80,n),.25*dirt); d=g.m('MINIMUM',g.add(d,dd),1.)
    c=g.mix(g.mul(w,.5),c,g.mix(.6,c,(.85,.85,.88))); c=g.mix(d,c,(.016,.012,.009)); r=g.add(rough,g.mul(g.add(n,-.5),.30)); r=g.add(r,g.mul(d,.30)); r=g.add(r,g.mul(g.add(f,-.5),.22*scratch)); b=g.bump(g.add(g.mul(n2,.35),g.mul(f,.4*scratch)),.16,.008); return g.out(g.pbr(base=c,metal=g.add(1.,g.mul(d,-.7)),rough=r,normal=b,aniso=brushed))
def chrome(name='chrome',rough=.055,dirt=.7):
    g=G(name); p=g.pos(); c=g.attr('Col'); n=g.noise(p,4.,6.,.62); cv=g.attr('cav','Fac'); d=g.mul(g.ss(.88,.45,cv),dirt); c=g.mix(d,c,(.02,.015,.012)); return g.out(g.pbr(base=c,metal=g.add(1.,g.mul(d,-.8)),rough=g.add(g.add(rough,g.mul(g.ss(.45,.85,n),.10)),g.mul(d,.3)),normal=g.bump(g.noise(p,40.,3.,.6),.02,.004)))
def dark(name='dark',rough=.46,metal=.35):
    "dark cast metal and plastic"
    g=G(name); p=g.pos(); c=g.attr('Col'); n=g.noise(p,6.,6.,.62); n2=g.noise(p,60.,3.,.6); ed=g.attr('edge','Fac'); cv=g.attr('cav','Fac'); w=g.mul(g.ss(.86,.55,ed),g.ss(.35,.6,n)); c=g.mix(g.mul(w,.45),c,(.36,.35,.34)); c=g.mix(g.mul(g.ss(.9,.4,cv),.8),c,(.006,.005,.004)); c=g.mix(g.mul(g.ss(.5,.8,n),.3),c,(.05,.042,.034)); return g.out(g.pbr(base=c,metal=g.add(metal,g.mul(w,.5)),rough=g.add(rough,g.mul(g.add(n,-.5),.3)),normal=g.bump(n2,.22,.005),spec=.5))
def rubber(name='rubber',rough=.52):
    g=G(name); p=g.pos(); c=g.attr('Col'); n=g.noise(p,7.,5.,.6); cv=g.attr('cav','Fac'); c=g.mix(g.ss(.85,.4,cv),c,(.004,.004,.004)); c=g.mix(g.mul(g.ss(.5,.8,n),.35),c,(.045,.040,.034)); return g.out(g.pbr(base=c,rough=g.add(rough,g.mul(g.add(n,-.5),.3)),spec=.45,normal=g.bump(g.noise(p,50.,3.,.6),.12,.005)))
def leather(name='leather',rough=.40):
    g=G(name); p=g.pos(); c=g.attr('Col'); v=g.voro(g.warp(p,.02,8.),46.,'DISTANCE_TO_EDGE'); n=g.noise(p,5.,5.,.62); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); c=g.mix(g.mul(n,.8),c,g.mix(1.,c,(.45,.40,.36),'MULTIPLY')); c=g.mix(g.mul(g.ss(.9,.6,ed),.45),c,g.mix(1.,c,(2.2,1.9,1.6),'MULTIPLY')); c=g.mix(g.ss(.85,.4,cv),c,(.006,.004,.003)); return g.out(g.pbr(base=c,rough=g.add(rough,g.mul(g.add(n,-.5),.3)),spec=.5,coat=.12,coatrough=.3,normal=g.bump(g.add(g.mul(g.ss(0,.10,v),.7),g.mul(n,.8)),.40,.007)))
def brass(name='brass',rough=.24,old=.85):
    g=G(name); p=g.pos(); c=g.attr('Col'); n=g.noise(p,8.,5.,.62); cv=g.attr('cav','Fac'); d=g.ss(.92,.45,cv); c=g.mix(g.mul(d,old),g.mix(g.mul(n,.4),c,g.mix(1.,c,(.60,.48,.40),'MULTIPLY')),(.030,.016,.008)); r=g.add(rough,g.mul(g.add(n,-.45),.32)); return g.out(g.pbr(base=c,metal=1.,rough=g.add(r,g.mul(d,.3)),normal=g.bump(n,.10,.010)))
def glow(name,k=8.,white=.25):
    g=G(name); c=g.attr('Col'); lw=g.n('ShaderNodeLayerWeight',Blend=.3).outputs['Facing']; h=g.mix(white,c,(1,1,1)); return g.out(g.pbr(base=(.01,.01,.01),rough=.15,emit=g.mix(g.ss(.55,.0,lw),c,h),emits=k,coat=1.))
def glass(name='glass',tint=(.80,.93,1.),alpha=.10,rough=.02,film=0.):
    "a thin pane: mostly clear, with reflections"
    g=G(name); fr=g.n('ShaderNodeFresnel',IOR=1.5).outputs[0]; gb=g.n('ShaderNodeBsdfAnisotropic',Color=(1,1,1),Roughness=rough).outputs[0]; tr=g.n('ShaderNodeBsdfTransparent',Color=tint).outputs[0]; df=g.n('ShaderNodeBsdfDiffuse',Color=tint).outputs[0]; body=g.n('ShaderNodeMixShader',i0=alpha*.5,i1=tr,i2=df).outputs[0]; return g.out(g.n('ShaderNodeMixShader',i0=g.m('MINIMUM',g.add(g.mul(fr,.9),.01),.80),i1=body,i2=gb).outputs[0])
def bone(name='bone',rough=.56,crack=1.,sss=.18):
    "old bone: pores, fine cracks along the grain, brown in the hollows, polished edges"
    g=G(name); p=g.pos(); c=g.attr('Col'); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); n1=g.noise(p,2.4,6.,.65); n2=g.noise(p,11.,6.,.68); n3=g.noise(p,48.,4.,.65); q=g.warp(g.vscale(p,(1.,1.,.38)),.16,3.); cr=g.voro(q,5.5,'DISTANCE_TO_EDGE'); cr2=g.voro(g.warp(g.vscale(p,(1.6,1.6,.5)),.10,6.),13.,'DISTANCE_TO_EDGE'); k=g.mul(g.m('MAXIMUM',g.mul(g.ss(.022,.0,cr),g.ss(.38,.62,n1)),g.mul(g.ss(.030,.0,cr2),g.mul(g.ss(.50,.70,n2),.7))),crack)
    c=g.mix(g.mul(g.ss(.40,.72,n1),.60),c,g.mix(1.,c,(.62,.50,.38),'MULTIPLY')); c=g.mix(g.mul(g.ss(.52,.76,n2),.45),c,g.mix(1.,c,(.70,.58,.46),'MULTIPLY')); c=g.mix(g.mul(g.ss(.93,.45,cv),.92),c,(.050,.026,.013)); c=g.mix(g.mul(g.ss(.92,.60,ed),.40),c,g.mix(1.,c,(1.45,1.42,1.35),'MULTIPLY')); c=g.mix(k,c,(.035,.018,.010))
    po=g.voro(p,58.,'F1'); h=g.add(g.mul(k,-1.6),g.add(g.mul(n2,.8),g.add(g.mul(n3,.35),g.mul(g.ss(.0,.30,po),.35)))); b=g.bump(h,.55,.012); r=g.add(rough,g.mul(g.add(n1,-.5),.25)); r=g.add(r,g.mul(g.ss(.9,.6,ed),-.12)); return g.out(g.pbr(base=c,rough=r,normal=b,sss=sss,radius=(1.,.6,.35),sssscale=.05,spec=.42))
def tooth(name='tooth'):
    g=G(name); p=g.pos(); c=g.attr('Col'); n=g.noise(p,7.,5.,.62); st=g.noise(g.vscale(p,(26,3,26)),1.6,3.,.6); cv=g.attr('cav','Fac'); c=g.mix(g.mul(g.ss(.45,.75,n),.5),c,g.mix(1.,c,(.66,.50,.34),'MULTIPLY')); c=g.mix(g.ss(.88,.40,cv),c,(.09,.045,.02)); return g.out(g.pbr(base=c,rough=g.add(.20,g.mul(n,.14)),sss=.28,radius=(.8,.55,.35),sssscale=.05,spec=.55,coat=.45,coatrough=.08,normal=g.bump(st,.16,.008)))
def horn(name='horn',rough=.36):
    g=G(name); c=g.attr('Col'); n=g.noise(None,10.,5.,.62); cv=g.attr('cav','Fac'); c=g.mix(g.mul(g.ss(.9,.5,cv),.8),c,g.mix(1.,c,(.25,.18,.14),'MULTIPLY')); return g.out(g.pbr(base=c,rough=g.add(rough,g.mul(g.add(n,-.5),.3)),spec=.5,coat=.25,coatrough=.18,normal=g.bump(n,.2,.010)))
def white(name='white',rough=.32):
    g=G(name); p=g.pos(); c=g.attr('Col'); n=g.noise(p,6.,5.,.6); cv=g.attr('cav','Fac'); c=g.mix(g.ss(.9,.4,cv),c,g.mix(1.,c,(.12,.10,.08),'MULTIPLY')); return g.out(g.pbr(base=c,rough=g.add(rough,g.mul(g.add(n,-.5),.25)),spec=.5,coat=.4,coatrough=.1))
def chitin(name='chitin',film=430.,rough=.16,metal=.45):
    "beetle armour: deep colour under a shimmering skin that turns from green to blue and gold"
    g=G(name); p=g.pos(); c=g.attr('Col'); n=g.noise(p,3.,5.,.6); n2=g.noise(p,26.,4.,.62); pit=g.voro(p,64.,'F1'); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); fc=g.n('ShaderNodeLayerWeight',Blend=.42).outputs['Facing']
    c=g.mix(g.mul(g.ss(.2,.9,fc),.55),c,g.mix(1.,c,(.35,1.05,2.2),'MULTIPLY')); c=g.mix(g.mul(g.ss(.45,.75,n),.30),c,g.mix(1.,c,(.45,.62,.50),'MULTIPLY')); c=g.mix(g.ss(.93,.45,cv),c,(.004,.007,.004)); c=g.mix(g.mul(g.ss(.90,.60,ed),.30),c,g.mix(1.,c,(1.9,1.8,1.4),'MULTIPLY'))
    b=g.bump(g.add(g.mul(g.ss(.0,.34,pit),.55),g.mul(n2,.5)),.22,.005); return g.out(g.pbr(base=c,metal=g.mul(metal,g.ss(.6,.9,cv)),rough=g.add(rough,g.mul(g.add(n,-.5),.16)),spec=.6,coat=.8,coatrough=.05,film=g.add(film,g.mul(n,130.)),filmior=1.45,normal=b))
def facets(g,c,r,k):
    "distance to the middle of the nearest facet (0 middle, .5 edge) on an egg-shaped eye with the middle c and the radii r (left and right)"
    q=g.n('ShaderNodeSeparateXYZ',Vector=g.pos()); x=g.mul(g.add(g.m('ABSOLUTE',q.outputs[0]),-c[0]),1/r[0]); y=g.mul(g.add(q.outputs[2],-c[1]),1/r[1]); z=g.mul(g.add(g.mul(q.outputs[1],-1.),-c[2]),1/r[2]); l=g.m('SQRT',g.add(g.add(g.mul(x,x),g.mul(y,y)),g.mul(z,z))); u=g.mul(g.m('ARCTAN2',z,x),k); v=g.mul(g.m('ARCSINE',g.m('DIVIDE',y,l)),k); R=3**.5
    def near(a,b): m=lambda t,s: g.add(g.m('FLOORED_MODULO',t,s),-s/2); A,B=m(a,1.),m(b,R); return g.m('SQRT',g.add(g.mul(A,A),g.mul(B,B)))
    return g.m('MINIMUM',near(u,v),near(g.add(u,.5),g.add(v,R/2)))
def gemeye(name='eye',c=(.215,.235,1.66),r=(.120,.150,.170),k=8.5):
    "insect eye: deep red glass with light inside, made of many small lenses"
    g=G(name); co=g.attr('Col'); fc=g.n('ShaderNodeLayerWeight',Blend=.5).outputs['Facing']; d=facets(g,c,r,k); e=g.ss(.40,.52,d); c1=g.mix(g.ss(.60,.0,fc),co,g.mix(1.,co,(1.9,1.5,1.2),'MULTIPLY')); c1=g.mix(g.mul(e,.85),c1,(.012,.0,.003)); return g.out(g.pbr(base=c1,rough=.10,spec=.8,coat=1.,coatrough=.05,film=430.,filmior=1.6,normal=g.bump(g.mul(d,g.mul(d,-1.)),.9,.022),emit=co,emits=g.mul(g.mul(g.ss(.80,.0,fc),g.add(1.,g.mul(e,-1.))),1.0)))
def membrane(name='skin2',trans=.34,rough=.42,veins=1.):
    "thin skin of a bat's wing: branching veins, fine wrinkles, light shines through"
    g=G(name); p=g.pos(); c=g.attr('Col'); cv=g.attr('cav','Fac'); n=g.noise(p,3.,5.,.6); n2=g.noise(p,34.,4.,.6); q=g.warp(p,.16,2.2); v1=g.voro(q,3.1,'DISTANCE_TO_EDGE'); v2=g.voro(g.warp(p,.07,6.),9.,'DISTANCE_TO_EDGE'); v3=g.voro(g.warp(p,.03,14.),30.,'DISTANCE_TO_EDGE'); ve=g.m('MAXIMUM',g.ss(.030,.004,v1),g.m('MAXIMUM',g.mul(g.ss(.050,.008,v2),.65),g.mul(g.ss(.09,.0,v3),.28))); ve=g.mul(ve,veins)
    c1=g.mix(g.mul(ve,.72),c,g.mix(1.,c,(.42,.16,.24),'MULTIPLY')); c1=g.mix(g.mul(g.ss(.45,.75,n),.35),c1,g.mix(1.,c1,(.60,.50,.66),'MULTIPLY')); c1=g.mix(g.ss(.92,.45,cv),c1,g.mix(1.,c1,(.22,.12,.18),'MULTIPLY')); b=g.bump(g.add(g.mul(ve,1.),g.mul(n2,.45)),.30,.008); pb=g.pbr(base=c1,rough=g.add(rough,g.mul(g.add(n2,-.5),.3)),spec=.5,normal=b,coat=.10,coatrough=.25); tl=g.n('ShaderNodeBsdfTranslucent',Color=g.mix(1.,c1,(1.5,.80,.85),'MULTIPLY'),Normal=b).outputs[0]; return g.out(g.n('ShaderNodeMixShader',i0=trans,i1=pb,i2=tl).outputs[0])
def hide(name='skin',rough=.55):
    "skin below the fur"
    g=G(name); p=g.pos(); c=g.attr('Col'); cv=g.attr('cav','Fac'); st=g.noise(g.vscale(p,(3.,3.,1.)),14.,5.,.7); st2=g.noise(g.vscale(p,(3.,3.,1.)),42.,3.,.6); c=g.mix(g.ss(.35,.70,st),g.mix(1.,c,(.42,.36,.46),'MULTIPLY'),g.mix(1.,c,(1.45,1.35,1.35),'MULTIPLY')); c=g.mix(g.ss(.95,.5,cv),c,g.mix(1.,c,(.25,.2,.3),'MULTIPLY')); return g.out(g.pbr(base=c,rough=rough,spec=.3,normal=g.bump(g.add(st,g.mul(st2,.5)),.45,.012)))
def wet(name='gem',rough=.16):
    g=G(name); p=g.pos(); c=g.attr('Col'); n=g.noise(p,30.,4.,.6); return g.out(g.pbr(base=c,rough=g.add(rough,g.mul(n,.1)),spec=.6,sss=.3,radius=(1.,.3,.25),sssscale=.04,coat=.8,coatrough=.06,normal=g.bump(n,.25,.006)))
def squidskin(name='skin',rough=.20):
    "wet skin: thousands of small colour spots that can open and close, a shimmer of blue and green below them"
    g=G(name); p=g.pos(); c=g.attr('Col'); cv=g.attr('cav','Fac'); n=g.noise(p,2.6,5.,.6); n2=g.noise(p,12.,4.,.6); fc=g.n('ShaderNodeLayerWeight',Blend=.35).outputs['Facing']
    def spots(sc,a,b,sd): d=g.voro(g.warp(p,.02,9.),sc,'F1'); o=g.n('ShaderNodeSeparateColor',Color=g.voro(g.warp(p,.02,9.),sc,'F1',out='Color')); r=g.add(a,g.mul(g.mul(o.outputs[sd],g.ss(.30,.70,n)),b)); return g.ss(0,.07,g.add(r,g.mul(d,-1.)))
    s1=spots(17.,.10,.36,0); s2=spots(36.,.12,.34,1); s3=spots(74.,.14,.30,2); pale=g.mix(.07,g.mix(1.,c,(1.25,1.15,1.1),'MULTIPLY'),(.98,.42,.30)); c1=g.mix(g.mul(s3,.55),pale,c); c1=g.mix(g.mul(s2,.80),c1,g.mix(1.,c,(.80,.55,.60),'MULTIPLY')); c1=g.mix(g.mul(s1,.85),c1,g.mix(1.,c,(.42,.22,.34),'MULTIPLY')); c1=g.mix(g.ss(.92,.45,cv),c1,g.mix(1.,c1,(.30,.14,.18),'MULTIPLY')); c1=g.mix(g.mul(g.ss(.50,.75,n2),g.mul(g.ss(.1,.6,fc),.30)),c1,(.18,.55,.62))
    b=g.bump(g.add(g.mul(n2,.6),g.add(g.mul(s1,.25),g.mul(g.noise(p,60.,3.,.6),.25))),.20,.008); return g.out(g.pbr(base=c1,rough=g.add(rough,g.mul(g.add(n2,-.5),.22)),spec=.55,sss=.30,radius=(1.,.32,.28),sssscale=.07,coat=.85,coatrough=.06,film=g.mul(g.ss(.45,.8,n),420.),filmior=1.4,normal=b))
def bottle(name='gem',rough=.05):
    "dark ink in a glass bottle"
    g=G(name); c=g.attr('Col'); fc=g.n('ShaderNodeLayerWeight',Blend=.4).outputs['Facing']; return g.out(g.pbr(base=g.mix(g.ss(.4,1.,fc),c,(.30,.14,.70)),rough=rough,spec=.8,coat=1.,coatrough=.02,emit=(.10,.02,.32),emits=g.mul(g.ss(.6,.0,fc),.9)))
def fire(name,c,r,col=((1.,.07,.0),(1.,.26,.02),(1.,.62,.16)),k=42.,seed=0.,scale=5.):
    "flames in an egg-shaped space with the middle c and the radii r, blowing towards the nose. returns the object"
    g=G(name); q=g.n('ShaderNodeSeparateXYZ',Vector=g.pos()); x=g.mul(g.add(q.outputs[0],-c[0]),1/r[0]); y=g.mul(g.add(q.outputs[2],-c[1]),1/r[1]); z=g.mul(g.add(g.mul(q.outputs[1],-1.),-c[2]),1/r[2]); l=g.m('SQRT',g.add(g.add(g.mul(x,x),g.mul(y,y)),g.mul(z,z))); v=g.n('ShaderNodeCombineXYZ',X=g.add(g.mul(q.outputs[0],1.),seed),Y=g.mul(q.outputs[1],.34),Z=q.outputs[2]).outputs[0]; n=g.noise(g.warp(v,.10,3.),scale,4.,.6); t=g.map(z,-1,1,1.,0.); f=g.add(g.mul(n,1.9),g.mul(l,-1.)); f=g.add(f,-.42); d=g.ss(.0,.45,f)
    e=g.n('ShaderNodeEmission',Color=g.ramp(g.add(g.mul(d,.75),g.mul(t,.25)),[(0,col[0]),(.45,col[1]),(1,col[2])]),Strength=g.mul(g.mul(d,d),g.mul(g.add(.25,g.mul(t,.9)),k))).outputs[0]; o=g.n('ShaderNodeOutputMaterial'); g.link(e,o.inputs['Volume']); a=np.linspace(0,math.pi,20); b=np.linspace(0,2*math.pi,33)[:-1]; A,B_=np.meshgrid(a,b,indexing='ij'); P=np.stack([np.sin(A)*np.cos(B_)*r[0]+c[0],np.cos(A)*r[1]+c[1],np.sin(A)*np.sin(B_)*r[2]+c[2]],-1).reshape(-1,3); i=np.arange(P.shape[0]).reshape(20,32); F=np.stack([i[:-1],np.roll(i,-1,1)[:-1],np.roll(i,-1,1)[1:],i[1:]],-1).reshape(-1,4); return mesh(name,P,F,g.mat)
def surfart(name='paint',f='art-surf.png',box=(-.60,.60,-2.10,2.46),rough=.30,weave=70.):
    "the painted and glossed surfboard: the artwork lies on it from above; the black ends are carbon fibre"
    g=G(name); p=g.pos(); q=g.n('ShaderNodeSeparateXYZ',Vector=p); u=g.mul(g.add(q.outputs[0],-box[0]),1/(box[1]-box[0])); v=g.mul(g.add(g.mul(q.outputs[1],-1.),-box[2]),1/(box[3]-box[2])); im=bpy.data.images.load(BOUT+(__import__('os').environ.get('ARTSURF') or f)); im.alpha_mode='CHANNEL_PACKED'; t=g.n('ShaderNodeTexImage',{'image':im,'interpolation':'Cubic'},Vector=g.n('ShaderNodeCombineXYZ',X=u,Y=v).outputs[0]); c=t.outputs[0]; ca=t.outputs[1]; n=g.noise(p,3.,5.,.6); n2=g.noise(p,60.,3.,.6); fl=g.n('ShaderNodeSeparateColor',Color=g.voro(p,230.,'F1',out='Color')).outputs[0]
    a=g.mul(q.outputs[0],weave); b=g.mul(q.outputs[1],weave); sgn=lambda x: g.add(g.mul(g.m('GREATER_THAN',g.m('FLOORED_MODULO',x,2.),1.),2.),-1.); tw=g.mul(sgn(g.add(a,g.m('FLOOR',b))),1.); warp=g.map(tw,-1,1,0.,1.); fib=g.noise(g.vscale(p,(300,18,18)),1.,2.,.5); cf=g.mix(warp,(.010,.010,.013),(.060,.058,.072)); cf=g.mix(g.mul(fib,.5),cf,g.mix(1.,cf,(1.6,1.6,1.7),'MULTIPLY'))
    c1=g.mix(g.mul(g.ss(.80,1.,fl),.30),c,g.mix(1.,c,(1.7,1.55,1.4),'MULTIPLY')); c1=g.mix(ca,c1,cf); met=g.mix(ca,.28,.55); r=g.add(g.mix(ca,rough,g.mix(warp,.42,.30)),g.mul(g.add(n,-.5),.12)); sc=g.noise(g.vscale(g.warp(p,.03,3.),(9,40,8)),3.,2.,.5); scr=g.mul(g.ss(.735,.765,sc),g.ss(.55,.70,n)); return g.out(g.pbr(base=c1,metal=met,rough=r,spec=.5,coat=1.,coatrough=g.add(.030,g.add(g.mul(g.ss(.45,.8,n),.05),g.mul(scr,.22))),normal=g.bump(n2,.03,.004)))
def crystal(name='gem',k=2.2):
    "a clear coloured crystal with light inside"
    g=G(name); c=g.attr('Col'); p=g.pos(); fc=g.n('ShaderNodeLayerWeight',Blend=.35).outputs['Facing']; n=g.noise(g.warp(p,.05,14.),16.,3.,.6); h=g.mix(g.ss(.55,.80,n),c,(1.,.78,.96)); return g.out(g.pbr(base=c,rough=.04,spec=.9,coat=1.,coatrough=.01,emit=h,emits=g.mul(g.add(g.ss(.75,.0,fc),g.mul(g.ss(.50,.80,n),.8)),k)))
def hullmetal(name='paint',rough=.27):
    "old polished hull plates, brushed in circles: scratches from space dust, stains that run outwards, small burns"
    g=G(name); p=g.pos(); c=g.attr('Col'); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); q=g.n('ShaderNodeSeparateXYZ',Vector=p); rr=g.m('SQRT',g.add(g.mul(q.outputs[0],q.outputs[0]),g.mul(q.outputs[1],q.outputs[1]))); an=g.m('ARCTAN2',q.outputs[0],q.outputs[1]); v=g.n('ShaderNodeCombineXYZ',X=g.mul(rr,26.),Y=g.mul(an,1.1),Z=g.mul(q.outputs[2],8.)).outputs[0]; ring=g.noise(v,3.,4.,.65); st=g.noise(g.n('ShaderNodeCombineXYZ',X=g.mul(rr,.9),Y=g.mul(an,9.),Z=0.).outputs[0],1.6,5.,.62); n=g.noise(p,3.2,6.,.62); n2=g.noise(p,26.,5.,.62); n3=g.noise(p,80.,3.,.6)
    c1=g.mix(g.mul(g.ss(.48,.78,st),.42),c,g.mix(1.,c,(.52,.46,.42),'MULTIPLY')); c1=g.mix(g.mul(g.ss(.50,.80,n),.30),c1,g.mix(1.,c,(.62,.70,.86),'MULTIPLY')); d=g.ss(.92,.45,cv); c1=g.mix(g.mul(d,.9),c1,(.012,.012,.014)); w=g.ss(.90,.60,ed); c1=g.mix(g.mul(w,.5),c1,(.80,.82,.86)); sc=g.noise(g.vscale(g.warp(p,.03,3.),(7,46,8)),3.,2.,.5); scr=g.mul(g.ss(.735,.77,sc),g.ss(.52,.70,n)); c1=g.mix(g.mul(scr,.30),c1,(.70,.72,.76)); spot=g.mul(g.ss(.74,.80,n3),g.ss(.55,.70,n)); c1=g.mix(g.mul(spot,.7),c1,(.06,.05,.05))
    r=g.add(rough,g.mul(g.add(ring,-.5),.26)); r=g.add(r,g.mul(g.add(n,-.5),.28)); r=g.add(r,g.mul(d,.3)); b=g.bump(g.add(g.mul(ring,.45),g.add(g.mul(n2,.20),g.mul(scr,-.6))),.12,.006); return g.out(g.pbr(base=c1,metal=g.add(.95,g.mul(d,-.8)),rough=r,normal=b,coat=.12,coatrough=.12))
def anodised(name='dark',rough=.30):
    "black anodised aluminium, a little worn on the edges"
    g=G(name); p=g.pos(); c=g.attr('Col'); n=g.noise(p,4.,6.,.62); n2=g.noise(p,90.,3.,.6); ed=g.attr('edge','Fac'); cv=g.attr('cav','Fac'); w=g.mul(g.ss(.84,.62,ed),g.ss(.40,.62,n)); c=g.mix(g.mul(w,.35),c,(.32,.32,.34)); c=g.mix(g.mul(g.ss(.9,.4,cv),.8),c,(.003,.003,.003)); f=g.noise(g.vscale(p,(3,80,3)),6.,3.,.6); return g.out(g.pbr(base=c,metal=.75,rough=g.add(rough,g.add(g.mul(g.add(n,-.5),.22),g.mul(g.add(f,-.5),.08))),spec=.5,normal=g.bump(n2,.06,.003)))
def board(s,k=1.):
    "all materials of one circuit board: the board itself, chips with print, tin, gold, copper, heat sinks, lamps"
    img=lambda e,nc=False: bpy.data.images.load(BOUT+'board%d-%s.png'%(s,e)); C,X,P=img('c'),img('x'),img('p'); X.colorspace_settings.name='Non-Color'; M={}
    def new(n):
        g=G(n+'%d'%s); u=g.attr('P0','Vector'); return g,u
    g,u=new('board'); c=g.n('ShaderNodeTexImage',{'image':C,'extension':'EXTEND'},Vector=u).outputs[0]; x=g.n('ShaderNodeSeparateColor',Color=g.n('ShaderNodeTexImage',{'image':X,'extension':'EXTEND'},Vector=u).outputs[0]); m,h,l=[x.outputs[i] for i in range(3)]; n=g.noise(None,5.,5.,.6); n2=g.noise(None,120.,2.,.5); base=g.mix(g.mul(n,.35),c,g.mix(1.,c,(.70,.78,.66),'MULTIPLY')); gold=g.ss(.35,.65,m); M['board']=g.out(g.pbr(base=base,metal=gold,rough=g.add(g.mix(gold,.30,.22),g.mul(g.add(n,-.5),.15)),spec=.5,coat=g.mul(g.add(1.,g.mul(gold,-1.)),.35),coatrough=.12,normal=g.bump(n2,.03,.002,g.bump(h,.7,.004)),emit=(.10,1.,.38),emits=g.mul(g.ss(.25,.9,l),2.6*k)))
    def solid(n,rough,metal,pr=False,bump=.10,sc=160.,coat=0.):
        g,u=new(n); c=g.attr('Col'); t=g.noise(None,6.,4.,.6)
        if pr: q=g.n('ShaderNodeTexImage',{'image':P,'extension':'EXTEND'},Vector=u); nz=g.n('ShaderNodeNewGeometry').outputs['Normal']; ax=g.n('ShaderNodeVectorMath',{'operation':'DOT_PRODUCT'}); g.link(nz,ax.inputs[0]); ax.inputs[1].default_value=[(0,-1,0),(1,0,0),(0,1,0),(-1,0,0),(0,0,1),(0,0,-1)][s]; up=g.ss(.8,.95,ax.outputs['Value']); c=g.mix(g.mul(g.mul(q.outputs[1],up),.92),c,q.outputs[0])
        return g.out(g.pbr(base=c,metal=metal,rough=g.add(rough,g.mul(g.add(t,-.5),.18)),spec=.5,coat=coat,coatrough=.15,normal=g.bump(g.noise(None,sc,3.,.6),bump,.003)))
    M['chip']=solid('chip',.46,0.,True,.16); M['spread']=solid('spread',.24,1.,True,.05); M['tin']=solid('tin',.24,1.,False,.05); M['gold']=solid('gold',.18,1.,False,.02); M['copper']=solid('copper',.22,1.,False,.02,coat=.5); M['fin']=solid('fin',.34,.9,False,.04); g,u=new('die'); M['die']=g.out(g.pbr(base=(.16,.17,.22),metal=1.,rough=.05,film=560.,filmior=1.7,coat=1.,coatrough=.02)); g=G('glowled%d'%s); M['glow']=g.out(g.pbr(base=(.01,.01,.01),rough=.15,emit=g.attr('Col'),emits=7.,coat=1.)); return M
def mirror(name='mirror',rough=.018):
    "polished silver"
    g=G(name); n=g.noise(None,2.2,3.,.5); return g.out(g.pbr(base=(.94,.945,.955),metal=1.,rough=g.add(rough,g.mul(g.ss(.45,.8,n),.018)),spec=.5))
def painteye(name,c,gaze,ir=.80,pupil=(.30,.30),iris=(.9,.5,.05),inner=(1.,.75,.2),white=(.6,.5,.4),rim=(.05,.01,.01)):
    "a painted eye for the light copies: iris and pupil lie where the eye looks"
    g=G(name); q=g.n('ShaderNodeSeparateXYZ',Vector=g.pos()); X,Y,Z=g.add(g.m('ABSOLUTE',q.outputs[0]),-c[0]),g.add(q.outputs[2],-c[1]),g.add(g.mul(q.outputs[1],-1.),-c[2]); n=np.array(gaze,float); n/=np.linalg.norm(n); u=np.cross([0,1,0],n); u/=np.linalg.norm(u); v=np.cross(n,u); l=g.m('SQRT',g.add(g.add(g.mul(X,X),g.mul(Y,Y)),g.mul(Z,Z))); dot=lambda a: g.m('DIVIDE',g.add(g.add(g.mul(X,float(a[0])),g.mul(Y,float(a[1]))),g.mul(Z,float(a[2]))),l); a,b,f=dot(u),dot(v),dot(n); r=g.m('SQRT',g.add(g.mul(a,a),g.mul(b,b))); r=g.add(r,g.mul(g.ss(.1,-.1,f),2.)); pu=g.m('SQRT',g.add(g.mul(g.mul(a,1/pupil[0]),g.mul(a,1/pupil[0])),g.mul(g.mul(b,1/pupil[1]),g.mul(b,1/pupil[1])))); ray=g.noise(g.n('ShaderNodeCombineXYZ',X=g.mul(g.m('ARCTAN2',b,a),3.),Y=g.mul(r,.6),Z=0.).outputs[0],4.,3.,.6)
    ci=g.mix(g.ss(.1*ir,.95*ir,r),inner,iris); ci=g.mix(g.mul(g.ss(.45,.65,ray),.35),ci,g.mix(1.,ci,(.45,.35,.30),'MULTIPLY')); co=g.mix(g.ss(ir*.96,ir*1.02,r),ci,white); co=g.mix(g.mul(g.ss(ir*.84,ir*.95,r),g.ss(ir*1.10,ir*1.0,r)),co,rim); co=g.mix(g.ss(1.05,.92,pu),co,(.004,.002,.003)); return g.out(g.pbr(base=co,rough=.08,spec=.6,coat=1.,coatrough=.03))
def shell(name='bone',rough=.30,crack=.55):
    "a shell that grew: pale and smooth like a sea shell, violet in the hollows, fine growth lines, a shimmer like mother-of-pearl"
    g=G(name); p=g.pos(); c=g.attr('Col'); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); n1=g.noise(p,2.2,6.,.62); n2=g.noise(p,10.,6.,.66); n3=g.noise(p,46.,4.,.62); gl=g.noise(g.vscale(g.warp(p,.05,2.4),(22.,2.2,22.)),1.6,4.,.62); q=g.warp(g.vscale(p,(1.,.42,1.)),.14,3.); cr=g.voro(q,6.5,'DISTANCE_TO_EDGE'); k=g.mul(g.mul(g.ss(.016,.0,cr),g.ss(.52,.70,n1)),crack); fc=g.n('ShaderNodeLayerWeight',Blend=.35).outputs['Facing']
    c1=g.mix(g.mul(g.ss(.46,.78,n2),.40),c,g.mix(1.,c,(.62,.60,.78),'MULTIPLY')); c1=g.mix(g.mul(g.ss(.44,.74,gl),.34),c1,g.mix(1.,c1,(.66,.68,.80),'MULTIPLY')); c1=g.mix(g.mul(g.ss(.94,.42,cv),.92),c1,(.030,.014,.052)); c1=g.mix(g.mul(g.ss(.92,.58,ed),.42),c1,g.mix(1.,c1,(1.55,1.6,1.55),'MULTIPLY')); c1=g.mix(k,c1,(.030,.016,.045)); c1=g.mix(g.mul(g.ss(.2,.9,fc),.22),c1,g.mix(1.,c1,(.80,1.05,1.25),'MULTIPLY'))
    b=g.bump(g.add(g.mul(k,-1.4),g.add(g.mul(gl,.55),g.add(g.mul(n2,.45),g.mul(n3,.20)))),.34,.010); r=g.add(rough,g.mul(g.add(n1,-.5),.24)); r=g.add(r,g.mul(g.ss(.94,.5,cv),.25)); return g.out(g.pbr(base=c1,rough=r,normal=b,sss=.14,radius=(.8,.75,1.),sssscale=.05,spec=.5,coat=.55,coatrough=.10,film=g.mul(g.ss(.40,.85,n1),420.),filmior=1.36))
def web(name='skin2',trans=.26,rough=.38):
    "a stiff web between the thorns: thicker threads, thin skin between them, light shines through a little"
    g=G(name); p=g.pos(); c=g.attr('Col'); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); n=g.noise(p,3.,5.,.6); n2=g.noise(p,30.,4.,.6); v1=g.voro(g.warp(p,.05,7.),12.,'DISTANCE_TO_EDGE'); v2=g.voro(g.warp(p,.03,14.),34.,'DISTANCE_TO_EDGE'); ve=g.m('MAXIMUM',g.mul(g.ss(.05,.0,v1),.8),g.mul(g.ss(.08,.0,v2),.4))
    c1=g.mix(g.mul(ve,.55),c,g.mix(1.,c,(1.7,1.75,1.6),'MULTIPLY')); c1=g.mix(g.mul(g.ss(.45,.75,n),.35),c1,g.mix(1.,c1,(.62,.55,.80),'MULTIPLY')); c1=g.mix(g.ss(.92,.45,cv),c1,g.mix(1.,c1,(.20,.14,.30),'MULTIPLY')); c1=g.mix(g.mul(g.ss(.92,.6,ed),.35),c1,g.mix(1.,c1,(1.6,1.65,1.6),'MULTIPLY')); b=g.bump(g.add(g.mul(ve,1.),g.mul(n2,.35)),.40,.007); pb=g.pbr(base=c1,rough=g.add(rough,g.mul(g.add(n2,-.5),.25)),spec=.5,normal=b,coat=.35,coatrough=.16,film=g.mul(g.ss(.45,.85,n),430.),filmior=1.36); tl=g.n('ShaderNodeBsdfTranslucent',Color=g.mix(1.,c1,(1.3,1.1,1.5),'MULTIPLY'),Normal=b).outputs[0]; return g.out(g.n('ShaderNodeMixShader',i0=trans,i1=pb,i2=tl).outputs[0])
def blackglass(name='gem',rough=.03):
    "black glass with a violet shimmer"
    g=G(name); p=g.pos(); c=g.attr('Col'); n=g.noise(p,2.4,3.,.5); fc=g.n('ShaderNodeLayerWeight',Blend=.45).outputs['Facing']; return g.out(g.pbr(base=g.mix(g.mul(g.ss(.3,1.,fc),.6),g.mix(.62,c,(.002,.001,.004)),(.09,.04,.16)),rough=g.add(rough,g.mul(g.ss(.5,.85,n),.05)),spec=.8,coat=1.,coatrough=.015,film=g.add(300.,g.mul(n,160.)),filmior=1.5))
def bronze(name='trim',rough=.25):
    "old dark bronze: polished to gold on the edges, black in the grooves, a shimmer of old heat"
    g=G(name); p=g.pos(); c=g.attr('Col'); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); n=g.noise(p,3.4,6.,.62); n2=g.noise(p,22.,5.,.62); f=g.noise(g.vscale(p,(26,26,3)),2.2,4.,.6); w=g.mul(g.ss(.92,.58,ed),g.ss(.25,.55,n)); d=g.ss(.93,.45,cv)
    c1=g.mix(g.mul(g.ss(.45,.78,n),.45),c,g.mix(1.,c,(.55,.44,.40),'MULTIPLY')); c1=g.mix(g.mul(g.ss(.50,.80,f),.30),c1,g.mix(1.,c1,(1.5,1.35,1.15),'MULTIPLY')); c1=g.mix(g.mul(w,.80),c1,(.86,.60,.30)); c1=g.mix(g.mul(d,.94),c1,(.012,.007,.004)); r=g.add(rough,g.add(g.mul(g.add(n,-.5),.26),g.mul(g.add(f,-.5),.16))); r=g.add(r,g.mul(d,.35)); return g.out(g.pbr(base=c1,metal=g.add(1.,g.mul(d,-.8)),rough=r,normal=g.bump(g.add(g.mul(n2,.4),g.mul(f,.5)),.14,.006),coat=.15,coatrough=.12))
def oldstone(name='dark',rough=.62):
    "dark stone, thousands of years old: pale worn edges, dust in the hollows, a dull shine"
    g=G(name); p=g.pos(); c=g.attr('Col'); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); n=g.noise(p,3.1,6.,.62); n2=g.noise(p,19.,6.,.68); n3=g.noise(p,64.,4.,.6); w=g.mul(g.ss(.95,.62,ed),g.ss(.30,.58,n2)); d=g.ss(.94,.50,cv)
    c1=g.mix(g.mul(g.ss(.52,.74,n2),.55),c,g.mix(1.,c,(1.9,1.85,1.75),'MULTIPLY')); c1=g.mix(g.mul(g.ss(.58,.76,n3),.32),c1,(.17,.166,.158)); c1=g.mix(g.mul(w,.60),c1,(.27,.262,.248)); c1=g.mix(g.mul(d,.90),c1,(.006,.006,.007)); r=g.add(rough,g.mul(g.add(n,-.5),.35)); r=g.add(r,g.mul(d,.3))
    return g.out(g.pbr(base=c1,metal=.0,rough=r,normal=g.bump(g.add(g.mul(n2,.8),g.mul(n3,.35)),.55,.012),coat=.10,coatrough=.35,spec=.55))
def oldiron(name='steel',rough=.38):
    "black iron: worn bright on the edges, a little rust"
    g=G(name); p=g.pos(); c=g.attr('Col'); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); n=g.noise(p,4.,6.,.62); n2=g.noise(p,26.,5.,.65); w=g.mul(g.ss(.94,.60,ed),g.ss(.25,.55,n2)); d=g.ss(.93,.48,cv)
    c1=g.mix(g.mul(g.ss(.50,.72,n2),.35),c,g.mix(1.,c,(.45,.42,.40),'MULTIPLY')); c1=g.mix(g.mul(w,.75),c1,(.42,.41,.40)); c1=g.mix(g.mul(d,.92),c1,(.006,.005,.005)); r=g.add(rough+.08,g.add(g.mul(g.add(n,-.5),.35),g.mul(d,.4))); return g.out(g.pbr(base=c1,metal=g.add(.95,g.mul(d,-.8)),rough=r,normal=g.bump(n2,.22,.006)))
def litglass(name='gem',k=1.6):
    "glass with light inside: shines a little, and mirrors"
    g=G(name); c=g.attr('Col'); return g.out(g.pbr(base=g.mix(1.,c,(.35,.35,.35),'MULTIPLY'),metal=0.,rough=.06,coat=1.,coatrough=.03,spec=.6,emit=c,emits=k))
def standard(**k):
    M=dict(paint=lambda:paint('paint'),trim=lambda:paint('trim'),steel=steel,dark=dark,rubber=rubber,chrome=chrome,brass=brass,leather=leather,glow=lambda:glow('glow'),hot=lambda:glow('glowhot',14.,.35),glass=glass,bone=bone,tooth=tooth,horn=horn,white=white)
    M.update(k); return M

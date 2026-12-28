# the moon people: falx (man) and marea (woman). args: OUT W SPP Q [zoom]; WHO, TH, ZX ZY ZH
import sys; sys.path.insert(0,'.')
from human import *; import faces, sculpted
OUT=sys.argv[1]; W=int(sys.argv[2]); SPP=int(sys.argv[3]); who=os.environ.get('WHO','falx'); F_=who=='marea'; E=os.environ
reset(W,W*5//4,SPP,threads=int(E.get('TH','0'))); b=faces.moon_body(who,1); up=b.up
yaw=float(E.get('YAW','.27' if F_ else '-.42')); PI_=float(E.get('PITCH','.16' if F_ else '.13')); grow=lambda P:faces.moon_grow(P,up); pose0=make_pose(yaw=yaw,pitch=PI_,roll=-.055 if F_ else .05,body=-.14 if F_ else .16,pivot=(0,7.1,.2),y0=6.35,y1=7.9); pose=lambda P,w=None:pose0(grow(P),w)
def stone_skin(name,rough=.40,sss=.35,radius=(.75,.62,.9),film=0.,coat=.35,bump=.30,spec=.5):
    g=G(name); p=g.attr('P0','Vector'); c=g.attr('Col'); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); n1=g.noise(p,2.4,5.,.6); n2=g.noise(p,11.,5.,.62); n3=g.noise(p,46.,3.,.55); q=g.warp(p,.22,2.4); v1=g.m('ABSOLUTE',g.add(g.noise(q,2.3,3.,.5),-.5)); q2=g.warp(p,.12,6.); v2=g.m('ABSOLUTE',g.add(g.noise(q2,6.,2.,.5),-.5)); po=g.voro(p,34.,'F1')
    c=g.mix(g.mul(g.ss(.45,.72,n2),.32),c,g.mix(1.,c,(.80,.76,.90),'MULTIPLY')); vk=g.m('MAXIMUM',g.ss(.012,.001,v1),g.mul(g.ss(.014,.0,v2),.45)); c=g.mix(g.mul(vk,.42),c,g.mix(1.,c,(.52,.44,.68),'MULTIPLY')); c=g.mix(g.mul(g.ss(.96,.55,cv),.85),c,g.mix(1.,c,(.22,.17,.30),'MULTIPLY')); c=g.mix(g.mul(g.ss(.90,.60,ed),.35),c,g.mix(1.,c,(1.5,1.5,1.55),'MULTIPLY'))
    h=g.add(g.mul(n2,.7),g.add(g.mul(n3,.45),g.mul(g.ss(.0,.45,po),.35))); bp=g.bump(h,bump,.014); r=g.add(rough,g.mul(g.add(n1,-.5),.30)); k=dict(film=g.add(film,g.mul(n1,160.)),filmior=1.45) if film else {}
    return g.out(g.pbr(base=c,rough=r,normal=bp,sss=sss,radius=radius,sssscale=.07,spec=spec,coat=coat,coatrough=.20,coatnormal=bp,**k))
def shell(name,rough=.26,metal=.35,film=430.,filmior=1.6,coat=.7):
    g=G(name); p=g.attr('P0','Vector'); c=g.attr('Col'); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); n1=g.noise(p,1.6,5.,.6); n2=g.noise(p,9.,5.,.62); st=g.noise(g.vscale(p,(2.,14.,2.)),2.2,4.,.6)
    c=g.mix(g.mul(g.ss(.45,.75,n2),.35),c,g.mix(1.,c,(.74,.70,.86),'MULTIPLY')); c=g.mix(g.mul(g.ss(.95,.50,cv),.9),c,g.mix(1.,c,(.16,.12,.24),'MULTIPLY')); c=g.mix(g.mul(g.ss(.88,.55,ed),.35),c,g.mix(1.,c,(1.45,1.45,1.5),'MULTIPLY'))
    b1=g.bump(g.add(g.mul(n2,.6),g.mul(st,.5)),.16,.02); return g.out(g.pbr(base=c,rough=g.add(rough,g.mul(g.add(n1,-.5),.30)),metal=metal,normal=b1,spec=.6,coat=coat,coatrough=.10,film=g.add(film,g.mul(n1,220.)),filmior=filmior))
def deep(name,rough=.42,coat=.25):
    g=G(name); p=g.attr('P0','Vector'); c=g.attr('Col'); n=g.noise(p,12.,5.,.6); cv=g.attr('cav','Fac'); st=g.noise(g.vscale(p,(20.,2.,20.)),1.6,3.,.6); c=g.mix(g.ss(.95,.45,cv),c,g.mix(1.,c,(.14,.10,.20),'MULTIPLY')); c=g.mix(g.ss(.35,.7,st),c,g.mix(1.,c,(1.5,1.4,1.6),'MULTIPLY')); return g.out(g.pbr(base=c,rough=rough,sss=.2,radius=(.5,.3,.8),sssscale=.05,spec=.5,coat=coat,coatrough=.2,normal=g.bump(g.add(g.mul(st,.9),g.mul(n,.4)),.45,.02)))
def opal(name,k=.35):
    g=G(name); p=g.attr('P0','Vector'); q=g.warp(p,.20,5.); n=g.noise(q,4.6,3.,.55); f=g.voro(q,9.,'F1'); lw=g.n('ShaderNodeLayerWeight',Blend=.35).outputs['Facing']; c=g.ramp(n,[(.30,(.10,.42,.62)),(.44,(.30,.72,.66)),(.55,(.80,.76,.95)),(.66,(.86,.42,.66)),(.80,(.42,.24,.86))]); c=g.mix(g.ss(.10,.42,f),g.mix(1.,c,(1.35,1.3,1.4),'MULTIPLY'),c); return g.out(g.pbr(base=c,rough=.08,spec=.8,coat=1.,coatrough=.03,sss=.3,radius=(.6,.6,.8),sssscale=.06,emit=c,emits=g.mul(g.ss(.95,.0,lw),k),film=420.,filmior=1.5,normal=g.bump(n,.10,.03)))
def black(name):
    "a moon in front of the sun: black and polished"
    g=G(name); return g.out(g.pbr(base=(.004,.003,.008),rough=.75,spec=.15))
def part(k,m,pos):
    P,F,C=sculpted.load(sculpted.CC+who+'_%s.bin'%k); return mesh(who+'_'+k,pos(P),F,m,attrs={'P0':P,'Col':C[:,:3],'cav':C[:,3],'edge':C[:,4]})
M=dict(skin=stone_skin('skin',film=240. if F_ else 0.,bump=.20),skin2=deep('skin2'),suit=shell('suit'),cape=mats.velvet('cape',rgb('2e1a58'),sheen=(.60,.42,1.),k=.8),dark=mats.leather('dark',(.022,.018,.030)),gold=mats.gold('gold',tint=(.95,.62,.30),rough=.20,old=.75),gem=mats.gem('gem',(.24,.05,.80),.55) if not F_ else opal('gem'),glow=mats.glow('glow',(.10,.40,1.) if not F_ else (.62,.30,1.),2.6 if not F_ else 7.0),shirt=shell('shirt',rough=.24,metal=.25,film=480.),eye=black('pearl'),tooth=mats.tooth(col=(.92,.88,.84)),mouth=mats.rubber('mouth',(.05,.01,.03)))
def eyelight(col):
    "the glowing eyes light the lids and the nose a little"
    for sd in 'lr':
        c,R=b.eyes[sd]; q=pose((c+np.array([0,-.03,R*1.75]))[None])[0]; L=bpy.data.lights.new('eye'+sd,'POINT'); L.energy=.9; L.color=col; L.shadow_soft_size=.05; o=bpy.data.objects.new('eye'+sd,L); o.location=q; bpy.context.collection.objects.link(o); o.visible_camera=False
import glob
for f in sorted(glob.glob(sculpted.CC+who+'_*.bin')):
    k=os.path.basename(f)[len(who)+1:-4]
    if k in M: part(k,M[k],pose)
ic=dict(iris=rgb('2a84ff'),inner=rgb('c4ecff'),dark=rgb('08124e'),sclera=(.010,.022,.075)) if not F_ else dict(iris=rgb('9a4cff'),inner=rgb('ffe4ff'),dark=rgb('2a1060'),sclera=(.030,.012,.065))
for sd in 'lr':
    c,R=b.eyes[sd]; g0=pose0((c+np.array([0,-.01,30.]))[None],1.)[0]; g1=np.array([.12,8.3,30.]); eye(pose(c[None])[0],R*1.13,g0*.18+g1*.82,ic['iris'],seed=3 if sd=='l' else 8,iris_r=.62,pupil=.40,slit=.13,inner=ic['inner'],dark=ic['dark'],sclera=ic['sclera'],glow=2.4,vein=.0,limbal=.84)
if F_:
    s=Portrait(b,pose,seed=5); s.lashes(hair_mat('hairb',G,melanin=1.,red=.0,rnd=.05,rough=.5),up=.105,low=.0,n=110,r=.0030)
lights(np.array([0,8.0+up*.8,.5]),flip=F_,kf=.75 if F_ else 1.0,kr=1.25,ks=.78 if F_ else 1.0); eyelight(ic['iris']); (camera([float(E.get('ZX','0')),float(E.get('ZY','8.5')),.6],float(E.get('ZH','2.7'))) if 'zoom' in sys.argv else camera([float(E.get('CX','.12')),float(E.get('CY','8.50')),.6],float(E.get('CH','6.9')))); render(OUT,bloom=.32 if W>300 else 0.)

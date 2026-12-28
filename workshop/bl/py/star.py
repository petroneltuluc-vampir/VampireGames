# the star people: rigel (man) and vega (woman). args: OUT W SPP Q [zoom]; WHO, TH, ZX ZY ZH
import sys; sys.path.insert(0,'.')
from human import *; import faces, sculpted, glob
OUT=sys.argv[1]; W=int(sys.argv[2]); SPP=int(sys.argv[3]); who=os.environ.get('WHO','rigel'); F_=who=='vega'; E=os.environ
reset(W,W*5//4,SPP,threads=int(E.get('TH','0'))); b=faces.star_body(who,1); b.grid()
yaw=float(E.get('YAW','.28' if F_ else '-.30')); pose=make_pose(yaw=yaw,pitch=float(E.get('PITCH','.13')),roll=-.05 if F_ else .04,body=-.13 if F_ else .13); s=Portrait(b,pose,seed=7)
AX=[0,.07,.17,.34,.55,.72,.83,.94,1.07,1.20,1.34,1.50,1.80,2.2,2.6,3.2]; AY=[8.40,8.49,8.61,8.75,8.93,9.00,8.44,8.02,8.52,8.12,7.66,7.60,7.58,7.46,7.38,7.34]
def capy(P): return np.interp(np.arctan2(np.abs(P[:,0]),P[:,2]-.35),AX,AY)
def keep(V): return (V[:,1]<capy(V)+.06)&(s.earm<.35)
e0=b.eyes['l'][0]; R0=b.eyes['l'][1]
def band(V):
    "the milky way over the eyes: 1 in the middle, soft at the edges"
    x=np.abs(V[:,0]); y=V[:,1]; z=V[:,2]; f=ss(.35,.8,z); mid=np.interp(x,[0,.12,.32,.55,.80],[8.05,8.12,8.22,8.38,8.62]); up=np.interp(x,[0,.10,.32,.55,.80],[.34,.30,.32,.30,.20]); dn=np.interp(x,[0,.07,.16,.32,.55,.80],[.40,.30,.17,.20,.13,.05]); u=np.where(y>mid,(y-mid)/up,(mid-y)/dn); return ss(1.06,.74,u)*f
def make(V,col):
    x=np.abs(V[:,0]); y=V[:,1]; z=V[:,2]; f=ss(.6,1.,z); m=band(V)[:,None]; col=col*(1-m*.94)+np.array(rgb('0b1a58'))*m*.94
    d=np.sqrt(((x-e0[0]-.03)/1.25)**2+((y-e0[1]-.05)/.80)**2); lid=(ss(R0*1.9,R0*.75,d)*f)[:,None]; col=col*(1-lid*.92)+np.array(rgb('02040e'))*lid*.92
    c=(ss(.34,.10,np.sqrt(((x-.60)/1.2)**2+((y-7.72)/1.)**2))*ss(.3,.7,z))[:,None]; col=col*(1-c*.30)+np.array(rgb('8fb4ee'))*c*.30; return col
def star_skin(name,lips,lipgloss=.2,pores=.5,rough=.40):
    "white skin; in the band the night shines through, with small stars"
    import human; human.__dict__.setdefault('LIPS',{})[name]=(np.array(lips,float),.0)
    g=G(name); p=g.attr('P0','Vector'); c=g.attr('Col'); uv=g.n('ShaderNodeUVMap',{'uv_map':'uv'}).outputs[0]; mk=g.attr('veins','Fac')
    def im(n):
        i=g.n('ShaderNodeTexImage',Vector=uv); i.image=bpy.data.images.load(mh.D+'textures/mpfb_%s.jpg'%n,check_existing=True); i.image.colorspace_settings.name='Non-Color'; return i.outputs[0]
    lp=g.ss(.25,.75,im('lips')); ld=g.ss(.2,.8,im('eyelids')); n1=g.noise(p,3.0,5.,.6); n2=g.noise(p,15.,4.,.6); n3=g.noise(p,70.,2.,.5)
    c=g.mix(g.mul(g.ss(.42,.70,n1),.30),c,g.mix(1.,c,(.86,.92,1.04),'MULTIPLY')); c=g.mix(g.mul(g.ss(.45,.75,n2),.22),c,g.mix(1.,c,(.84,.86,.98),'MULTIPLY'))
    q=g.warp(p,.26,2.2); a=g.m('ABSOLUTE',g.add(g.noise(q,2.4,3.,.5),-.5)); c=g.mix(g.mul(g.ss(.014,.002,a),.30),c,g.mix(1.,c,(.50,.64,1.),'MULTIPLY'))
    # clouds in the band
    q=g.warp(p,.30,3.); cl=g.noise(q,5.5,5.,.62); c=g.mix(g.mul(mk,g.mul(g.ss(.46,.70,cl),.75)),c,(.10,.09,.52)); c=g.mix(g.mul(mk,g.mul(g.ss(.50,.28,cl),.60)),c,(.30,.62,1.)); c=g.mix(g.mul(ld,.85),c,(.012,.030,.16)); c=g.mix(lp,c,g.mix(g.ss(.3,.7,n2),lips,tuple(x*.72 for x in lips)))
    # stars: fine dust and larger ones
    nl=g.m('SUBTRACT',1.,lp); st=0.
    for sc,rr,th,k,pw in ((62.,.20,.45,1.6,1.),(30.,.150,.55,3.2,.85),(14.,.105,.42,6.,.7)):
        d=g.voro(p,sc,'F1'); r=g.n('ShaderNodeSeparateColor',Color=g.voro(p,sc,'F1',out='Color')).outputs; on=g.ss(th,th+.02,r[0]); w=g.mul(g.ss(.05,.60,g.m('POWER',mk,pw)),g.mul(on,g.add(.35,r[1]))); st=g.add(st,g.mul(g.mul(g.ss(rr,rr*.35,d),w),k))
    st=g.mul(st,nl); lt=g.mix(g.ss(.3,.9,st),(.45,.72,1.),(1.,1.,1.)); c=g.mix(g.ss(.1,1.2,st),c,(.85,.93,1.))
    po=g.voro(p,30.,'F1'); h=g.add(g.mul(g.ss(.0,.45,po),.6),g.mul(n3,.45)); lf=g.noise(g.vscale(p,(26,3.5,5)),1.,3.,.6); h=g.mix(lp,h,g.mul(lf,1.6)); b1=g.bump(h,.32*pores,.011); b2=g.bump(n2,.10,.035,b1); r=g.add(rough,g.mul(g.add(n2,-.5),.18)); r=g.mix(lp,r,lipgloss); r=g.mix(g.mul(ld,.7),r,.22)
    return g.out(g.pbr(base=c,rough=r,normal=b2,sss=.38,radius=(.62,.72,1.),sssscale=.07,spec=.5,coat=.25,coatrough=.20,coatnormal=b2,emit=lt,emits=g.mul(st,.55)))
def shine(g,p,sc,amt):
    "small mirrors, each turned a little differently"
    c=g.voro(p,sc,'F1',out='Color'); v=g.n('ShaderNodeVectorMath',{'operation':'SUBTRACT'},i0=c,i1=(.5,.5,.5)).outputs[0]; s_=g.n('ShaderNodeVectorMath',{'operation':'SCALE'},i0=v); s_.inputs['Scale'].default_value=amt; nn=g.n('ShaderNodeNewGeometry').outputs['Normal']; a=g.n('ShaderNodeVectorMath',{'operation':'ADD'},i0=nn,i1=s_.outputs[0]).outputs[0]; return g.n('ShaderNodeVectorMath',{'operation':'NORMALIZE'},i0=a).outputs[0]
def porcelain(name,rough=.24,metal=.0,film=360.,coat=.8):
    g=G(name); p=g.attr('P0','Vector'); c=g.attr('Col'); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); n1=g.noise(p,1.7,5.,.6); n2=g.noise(p,9.,5.,.62)
    c=g.mix(g.mul(g.ss(.45,.75,n2),.22),c,g.mix(1.,c,(.80,.86,.98),'MULTIPLY')); c=g.mix(g.mul(g.ss(.95,.50,cv),.88),c,g.mix(1.,c,(.20,.26,.46),'MULTIPLY')); c=g.mix(g.mul(g.ss(.88,.55,ed),.35),c,g.mix(1.,c,(1.25,1.25,1.25),'MULTIPLY')); return g.out(g.pbr(base=c,rough=g.add(rough,g.mul(g.add(n1,-.5),.26)),metal=metal,normal=g.bump(n2,.10,.02),spec=.6,sss=.12,radius=(.6,.7,1.),sssscale=.05,coat=coat,coatrough=.07,film=g.add(film,g.mul(n1,150.)),filmior=1.34))
def glitter(name,col,sc=44.):
    g=G(name); p=g.attr('P0','Vector'); c=g.attr('Col'); cv=g.attr('cav','Fac'); r=g.n('ShaderNodeSeparateColor',Color=g.voro(p,sc,'F1',out='Color')).outputs; c=g.mix(g.ss(.95,.5,cv),c,g.mix(1.,c,(.2,.25,.45),'MULTIPLY')); c=g.mix(r[2],g.mix(1.,c,(.62,.72,.95),'MULTIPLY'),g.mix(1.,c,(1.4,1.35,1.2),'MULTIPLY')); on=g.ss(.90,.93,r[1]); return g.out(g.pbr(base=c,rough=.22,metal=.78,normal=shine(g,p,sc,.55),spec=.7,coat=.5,coatrough=.08,emit=(.75,.88,1.),emits=g.mul(on,1.1)))
def night(name):
    "a piece of the night sky behind glass"
    g=G(name); p=g.attr('P0','Vector'); c=g.attr('Col'); q=g.warp(p,.35,1.6); n=g.noise(q,2.6,6.,.62); c=g.mix(g.ss(.50,.75,n),c,(.10,.20,.62)); c=g.mix(g.ss(.60,.82,g.noise(q,3.4,5.,.6)),c,(.34,.12,.48)); st=0.
    for sc,rr,th,k in ((46.,.20,.62,1.),(20.,.115,.55,2.4)):
        d=g.voro(p,sc,'F1'); r=g.n('ShaderNodeSeparateColor',Color=g.voro(p,sc,'F1',out='Color')).outputs; st=g.add(st,g.mul(g.mul(g.ss(rr,rr*.3,d),g.ss(th,th+.02,r[0])),g.mul(k,g.add(.25,r[1]))))
    return g.out(g.pbr(base=c,rough=.22,spec=.7,coat=1.,coatrough=.03,emit=g.mix(g.ss(.05,.5,st),c,(.80,.90,1.)),emits=g.add(.22,st)))
def pearl(name):
    g=G(name); c=g.attr('Col'); return g.out(g.pbr(base=c,rough=.18,spec=.7,sss=.3,radius=(.7,.7,.8),sssscale=.03,coat=1.,coatrough=.05,film=520.,filmior=1.4))
def part(k,m):
    P,F,C=sculpted.load(sculpted.CC+who+'_%s.bin'%k); return mesh(who+'_'+k,pose(P),F,m,attrs={'P0':P,'Col':C[:,:3],'cav':C[:,3],'edge':C[:,4]})
s.skin(star_skin('skin',rgb('242c86') if F_ else rgb('46527f'),lipgloss=.14 if F_ else .36,pores=.45 if F_ else .75),rgb('e2e8f5') if F_ else rgb('d2dbee'),ymin=5.6,socket=.35,socketcol=rgb('30407c'),flush=.10,flushcol=rgb('8a9fe0'),keepf=keep,extra=make,veinsf=band)
for sd in 'lr':
    c,R=b.eyes[sd]; eye(pose(c[None],1.)[0],R*1.0,(.10,8.15,30.),rgb('2a72ff'),seed=3 if sd=='l' else 8,iris_r=.62,pupil=.20,inner=rgb('d8f2ff'),dark=rgb('030a34'),sclera=(.010,.018,.060),glow=3.2,vein=.0,limbal=.80,galaxy=True)
hb=hair_mat('hairb',G,melanin=.98,red=.0,rnd=.1,rough=.3)
if F_: s.lashes(hb,up=.105,low=.0,n=110,r=.0028)
else: s.lashes(hb,up=.05,low=.018,n=60,r=.0015)
M=dict(metal=porcelain('metal'),suit=porcelain('suit',rough=.34,film=0.,coat=.45),shirt=night('shirt'),cape=glitter('cape',None),gold=mats.gold('gold',tint=(1.,.78,.50),rough=.22,old=.42),gem=mats.gem('gem',(.015,.16,.95),.75),glow=mats.glow('glow',(.40,.72,1.),2.2),red=mats.glow('red',(1.,.20,.05),2.2),eye=pearl('eye'),dark=mats.leather('dark',(.030,.042,.085)),tooth=mats.tooth(col=(.94,.93,.92)))
for f in sorted(glob.glob(sculpted.CC+who+'_*.bin')):
    k=os.path.basename(f)[len(who)+1:-4]
    if k in M: part(k,M[k])
    else: print('no material for',k)
lights(np.array([0,8.0,.5]),flip=F_,kf=.60,kr=1.30,ks=.72)
for sd in 'lr': # the glowing eyes light the lids and the nose a little
    c,R=b.eyes[sd]; q=pose((c+np.array([0,-.03,R*1.9]))[None])[0]; L=bpy.data.lights.new('eye'+sd,'POINT'); L.energy=.8; L.color=(.35,.65,1.); L.shadow_soft_size=.05; o=bpy.data.objects.new('eye'+sd,L); o.location=q; bpy.context.collection.objects.link(o); o.visible_camera=False
(camera([float(E.get('ZX','0')),float(E.get('ZY','8.1')),.6],float(E.get('ZH','2.6'))) if 'zoom' in sys.argv else camera([float(E.get('CX','0')),float(E.get('CY','7.75' if F_ else '7.62')),.6],float(E.get('CH','6.2' if F_ else '6.05')))); render(OUT,bloom=.45 if W>300 else 0.)

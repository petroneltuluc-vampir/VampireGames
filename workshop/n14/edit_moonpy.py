p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/py/moon.py'; t=open(p).read()
R=[
("yaw=float(E.get('YAW','.30' if F_ else '-.56'))","yaw=float(E.get('YAW','.27' if F_ else '-.42')); PI_=float(E.get('PITCH','.17' if F_ else '.19'))"),
("pitch=.03 if F_ else .02,roll=-.03 if F_ else .035,body=-.10 if F_ else .10","pitch=PI_,roll=-.055 if F_ else .05,body=-.14 if F_ else .16"),
("glow=mats.glow('glow',(.12,.42,1.),1.5)","glow=mats.glow('glow',(.10,.40,1.) if not F_ else (.62,.30,1.),2.6 if not F_ else 3.0)"),
("eye=opal('gemp',.55)","eye=black('pearl')"),
("def part(k,m,pos):","""def black(name):
    "a moon in front of the sun: black and polished"
    g=G(name); return g.out(g.pbr(base=(.006,.004,.012),rough=.16,spec=.8,coat=1.,coatrough=.04))
def part(k,m,pos):"""),
("sclera=(.13,.26,.74))","sclera=(.010,.022,.075))"),
("sclera=(.50,.44,.84))","sclera=(.030,.012,.065))"),
("iris=rgb('2f86ff'),inner=rgb('9fd8ff')","iris=rgb('2a84ff'),inner=rgb('c4ecff')"),
("iris=rgb('8a6cff'),inner=rgb('f4e6ff')","iris=rgb('9a4cff'),inner=rgb('ffe4ff')"),
("g1=np.array([0,7.6,30.]);","g1=np.array([.12,8.3,30.]);"),
("g0*.35+g1*.65,","g0*.18+g1*.82,"),
("iris_r=.60,pupil=.40,","iris_r=.62,pupil=.40,slit=.13,"),
("glow=1.0,vein=.0,limbal=.80)","glow=2.4,vein=.0,limbal=.84)"),
("lights(np.array([0,8.0+up*.8,.5]),flip=F_);","lights(np.array([0,8.0+up*.8,.5]),flip=F_,kf=.55,kr=1.30,ks=.72); eyelight(ic['iris']);"),
("import glob\nfor f in sorted","""def eyelight(col):
    "the glowing eyes light the lids and the nose a little"
    for sd in 'lr':
        c,R=b.eyes[sd]; q=pose((c+np.array([0,-.03,R*1.75]))[None])[0]; L=bpy.data.lights.new('eye'+sd,'POINT'); L.energy=1.6; L.color=col; L.shadow_soft_size=.05; o=bpy.data.objects.new('eye'+sd,L); o.location=q; bpy.context.collection.objects.link(o); o.visible_camera=False
import glob
for f in sorted"""),
]
for a,b in R: assert t.count(a)==1,(t.count(a),a[:110]); t=t.replace(a,b)
open(p,'w').write(t)

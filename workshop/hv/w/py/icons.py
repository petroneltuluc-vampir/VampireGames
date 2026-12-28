# two things that speak: the red eye of the machine and the old radio
import sys; sys.path.insert(0,'.')
from fig import *
from passes import render2
import bmesh
SP=int(sys.argv[1]) if len(sys.argv)>1 else 32
def paint(n,c,rough=.45,metal=0.,k=.35,coat=0.):
    g=G(n); p=g.pos(); a=g.noise(p,3.,6.,.65); b=g.noise(p,40.,3.,.6); return g.out(g.pbr(base=g.mix(a,tuple(x*(1-k) for x in c),tuple(min(1,x*(1+k)) for x in c)),rough=rough,metal=metal,coat=coat,normal=g.bump(g.add(b,a),.18,.01)))
def glow(n,c,p):
    g=G(n); e=g.n('ShaderNodeEmission',Color=(*c,1),Strength=p); return g.out(e.outputs[0])
def add(o,m,bev=0.,seg=3,smooth=True):
    o.data.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
    return o
# in Blender's own axes here: x right, z up, y away from the viewer
def box(c,s,m,bev=.03): bpy.ops.mesh.primitive_cube_add(size=1,location=c); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return add(o,m,bev,4,False)
def cyl(c,r,h,m,bev=.02,ax='y',v=64): bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=c,vertices=v,rotation=(math.pi/2,0,0) if ax=='y' else (0,0,0)); return add(bpy.context.object,m,bev,3,False)
def tor(c,R,r,m): bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=96,minor_segments=24,location=c,rotation=(math.pi/2,0,0)); return add(bpy.context.object,m)
def sph(c,r,m,s=(1,1,1)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=c,segments=64,ring_count=32); o=bpy.context.object; o.scale=s; return add(o,m)
def light(p,t,size,power,color): 
    from mathutils import Vector
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.color=color; l.size=size; o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
def cam(H,az=0.,el=0.,D=14.):
    from mathutils import Vector
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); c.sensor_fit='VERTICAL'; c.sensor_height=24; c.lens=24*D/H; a,e=math.radians(az),math.radians(el); o.location=(D*math.sin(a)*math.cos(e),-D*math.cos(a)*math.cos(e),D*math.sin(e)); o.rotation_euler=(-Vector(o.location)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o
# ---- the watching camera: "I can see you on a camera"
reset(448,448,SP); hs=paint('housing',(.46,.46,.44),.42,0.,.30,.2); st=paint('steel',(.22,.23,.26),.30,1.,.4); dk=paint('dark',(.020,.020,.028),.35,.3,.3,.4)
box((0,1.2,0),(2.5,3.6,2.1),hs,.22); box((0,.95,1.13),(2.86,4.3,.14),hs,.06)
for x in(-1.38,1.38): box((x,.95,.86),(.10,4.3,.62),hs,.04)
box((0,-.62,-.02),(2.26,.16,1.86),dk,.16); cyl((0,-.74,0),.80,.22,st,.05); cyl((0,-.80,0),.68,.24,dk,.05); tor((0,-.92,0),.56,.055,st); cyl((0,-.90,0),.50,.06,glow('back',(.050,.004,.085),1.),.0); sph((0,-.93,0),.27,glow('g1',(.36,.03,.95),1.1),(1,.35,1)); sph((0,-1.0,0),.09,glow('g2',(.80,.40,1.),3.2),(1,.5,1))
g=G('glass'); gl=g.out(g.n('ShaderNodeMixShader',i0=.86,i1=g.n('ShaderNodeBsdfGlossy',Color=(.8,.85,1,1),Roughness=.03).outputs[0],i2=g.n('ShaderNodeBsdfTransparent').outputs[0]).outputs[0]); sph((0,-.92,0),.55,gl,(1,.55,1))
for a in range(14): t=(a+.5)*math.pi/7; sph((.95*math.sin(t)*1.02,-.71,.80*math.cos(t)),.052,glow('led%d'%a,(.9,.05,.03),.55),(1,.6,1))
sph((.92,-.72,-.76),.075,glow('lamp',(1.,.03,.015),7.)); tor((.92,-.70,-.76),.10,.022,st)
cyl((0,1.9,-1.35),.20,.9,st,.03,'z'); box((0,2.3,-1.85),(.8,1.4,.24),st,.05); 
for x in(-1.06,1.06):
    for z_ in(-.86,.86): cyl((x,-.71,z_),.07,.06,st,.012)
light((-4,-5,5),(0,0,0),2.2,560,(1.,.92,.82)); light((5,-3,-2),(0,0,0),3.,120,(.45,.55,1.)); light((5,2,4),(0,0,0),2.,650,(1.,.22,.14)); light((-5,2,1),(0,0,0),2.,420,(.40,.35,1.)); world(k=1.1); cam(4.35,-24,-13); s=bpy.context.scene; s.camera.location.z+=.12; render2('../tmp/f/eye.png')
if 'eye' in sys.argv: sys.exit()
# ---- the radio
reset(448,448,SP); bk=paint('bake',(.13,.030,.018),.28,0.,.35,.6); cr=paint('cream',(.62,.50,.33),.45,0.,.18); st=paint('steel',(.70,.68,.64),.25,1.,.2); dk=paint('dark',(.02,.018,.018),.6)
box((0,0,-.25),(3.5,1.1,2.3),bk,.30); box((-.62,-.54,-.25),(1.86,.10,1.72),dk,.06)
for i in range(9): box((-.62,-.60,-.95+i*.175),(1.80,.07,.075),cr,.02)
box((1.02,-.54,.22),(1.05,.08,.72),st,.05); box((1.02,-.575,.22),(.93,.05,.60),glow('dial',(1.,.50,.14),.85),.03)
for i in range(7): box((.68+i*.113,-.605,.36),(.014,.01,.12 if i%2 else .18),dk,0.)
box((.93,-.61,.20),(.022,.012,.52),glow('needle',(1.,.04,.02),4.),0.)
for x in(.72,1.32): cyl((x,-.62,-.70),.20,.24,st,.05); box((x,-.75,-.62),(.03,.02,.14),dk,0.)
box((0,0,1.05),(2.3,.22,.12),st,.05)
for x in(-1.1,1.1): box((x,0,.96),(.12,.22,.26),st,.04)
bpy.ops.mesh.primitive_cylinder_add(radius=.035,depth=2.6,location=(1.72,.25,1.78),rotation=(0,math.radians(22),0)); add(bpy.context.object,st); sph((2.2,.25,2.98),.085,st)
light((-4,-5,5),(0,0,0),2.2,620,(1.,.92,.82)); light((5,-3,-1),(0,0,0),3.,140,(.45,.6,1.)); light((4.5,3,4),(0,0,0),2.,700,(1.,.35,.15)); light((-4.5,3,2),(0,0,0),2.,500,(.3,.5,1.)); world(k=1.2); cam(4.9,-16,9); 
s=bpy.context.scene; s.camera.location.x+=.15; s.camera.location.z+=.42; render2('../tmp/f/radio.png')

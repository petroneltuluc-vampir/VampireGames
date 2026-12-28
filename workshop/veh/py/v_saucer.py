from vscene import *
CAM=dict(az=24,el=24,dist=8.6,fov=30,target=(0,.2,.1)); FIT=dict(margin=.045,up=.030) # room for the lightning
def mats(): return vmats.standard(paint=lambda:vmats.hullmetal('paint'),glow=lambda:vmats.glow('glow',4.,.2),hot=lambda:vmats.glow('glowhot',4.,.2))
def plight(p,e,col,r=.05): l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); bpy.context.collection.objects.link(o); o.location=B(p); return o
def build(view='main'):
    parts('saucer',M=mats()); az={'back':150,'rear':155,'left':-90,'jet':60}.get(view,float(view[1:].split(',')[0]) if view[0]=='c' else CAM['az']); env(refl=.85); lights(az=az)
    g=pane('glass',(0,.335,0),(.690,.900,.690),lambda P:P[:,1]>.345,vmats.glass(alpha=.05,tint=(.86,.96,1.)),n=(360,150),ph=(-math.pi,math.pi)); L=[l for l in bpy.context.scene.objects if l.type=='LIGHT']; noglare(g,keep=(L[-1].name,L[-2].name))
    if view!='low':
        for i,(sd,am) in enumerate(((3,.12),(8,.13),(14,.10))): arc('arc%d'%i,(.592,.176,1.725),(-.592,.176,1.725),sd,am,r=(.0062,.0036,.0034)[i],k=11.,col=(.22,.72,1.),lift=(0,(.12,.03,.20)[i],(.06,.10,-.02)[i]))
        plight((0,.24,1.80),10,(.40,.80,1.),.2)
    plight((0,.80,.15),9,(.75,1.,.93),.12); plight((0,.42,.36),2.,(1.,.45,.3)); plight((0,-.62,0),16,(.25,1.,.75),.3); return dict(bloom=.55)
VIEWS=dict(mid=dict(az=24,el=34,fov=12,target=(0,.45,.1)),nose=dict(az=40,el=22,fov=11,target=(.45,.12,1.25)),under=dict(az=30,el=-28,fov=26,target=(0,0,0)))
LOW=dict(tris=5200,sym=False,groups=['0','1'],share=[.80,.20],hard=42,close=.012,mir=dict(paint=.62),tint=('paint',)) # the hull is metal, but it takes the colour of the team

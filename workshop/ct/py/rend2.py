# the second lot: shops, shutters, doors, tower, roof edges and small wall things
import rend; from rend import *; from kit2 import *
FONT=S+'ct/fonts/'
def m_gilt(name='gilt'):
    g=G(name); p=g.pos(); bn=soft(g,.004); e=edge(g,bn); n=g.noise(p,9.,6.,.65); n2=g.noise(p,60.,5.,.65); w=g.ss(.56,.66,g.add(g.add(g.mul(n,.5),g.mul(n2,.45)),g.mul(e,.10))); c=g.mix(g.mul(n2,.6),(.60,.40,.13),(.40,.25,.075)); c=g.mix(w,c,(.115,.075,.045)); ao=g.n('ShaderNodeAmbientOcclusion',Distance=.04); ao.samples=8; c=g.mix(g.mul(g.ss(.9,.35,ao.outputs['AO']),.6),c,(.05,.03,.015)); return finish(g,c,g.add(.34,g.mul(w,.35)),g.bump(g.add(g.mul(n2,.3),g.mul(w,-.4)),.4,.002,bn),metal=.6)
def m_patina(name,a,b,c2,rough=.6):
    g=G(name); p=g.pos(); bn=soft(g,.005); e=edge(g,bn); n=g.noise(p,3.2,6.,.65); n2=g.noise(p,26.,6.,.65); s=g.noise(g.vscale(p,(9.,1.,.6)),1.,5.,.6); c=g.mix(g.ss(.35,.65,g.add(g.mul(n,.6),g.mul(s,.4))),a,b); c=g.mix(g.mul(g.ss(.5,.75,n2),.6),c,c2); c=g.mix(g.mul(e,.35),c,g.mix(1.,c,(1.8,1.7,1.5),'MULTIPLY')); ao=g.n('ShaderNodeAmbientOcclusion',Distance=.06); ao.samples=8; c=g.mix(g.mul(g.ss(.9,.35,ao.outputs['AO']),.7),c,g.mix(1.,c,(.2,.18,.16),'MULTIPLY')); return finish(g,c,rough,g.bump(g.add(g.mul(n2,.5),g.mul(s,.3)),.4,.002,bn))
def m_slate(name='slate'):
    g=G(name); p=g.pos(); rn=g.attr('rnd','Fac'); bn=soft(g,.004); im=g.n('ShaderNodeTexImage',{'image':img('RoofingTiles003',file=PHOTO+'Rocks022/Rocks022_Color.jpg',data=False),'projection':'BOX','projection_blend':.2},Vector=g.vscale(p,(.8,.8,.8))).outputs[0]; n=g.noise(p,14.,6.,.65); c=g.ramp(rn,[(0,hexl('#2f3338')),(.35,hexl('#43484f')),(.6,hexl('#545457')),(.8,hexl('#3a3b45')),(1.,hexl('#5d5a55'))]); c=g.mix(.5,c,g.mix(1.,c,g.hsv(im,v=1.8,sat=.3),'MULTIPLY')); c=g.mix(g.mul(g.ss(.6,.75,n),.5),c,(.10,.12,.055)); ao=g.n('ShaderNodeAmbientOcclusion',Distance=.05); ao.samples=8; c=g.mix(g.mul(g.ss(.9,.35,ao.outputs['AO']),.7),c,(.012,.012,.013)); return finish(g,c,.62,g.bump(n,.5,.003,bn))
EXTRA.update({'gilt':m_gilt,'brass':lambda:m_metal('brass',(.34,.22,.075),rough=.35,rust=.15,metal=.8),'leadc':lambda:m_metal('leadc',hexl('#6b6e72'),rust=.12,rough=.6),'bronze':lambda:m_patina('bronze',(.075,.050,.030),(.055,.075,.058),(.10,.17,.13)),'copper':lambda:m_patina('copper',(.12,.25,.20),(.19,.33,.27),(.085,.10,.075)),'conc2':lambda:m_stone('conc2',hexl('#8d8272'),hexl('#a99c88'),joint=0.,pits=.3,rough=.75),'slate':m_slate,'dark':lambda:m_flat('dark','#0b0b0d',.8),'glassd':lambda:m_flat('glassd','#15171b',.25)})
def text(s,font,w,h,at,mat,depth=.014,bev=.004,tilt=(),track=1.):
    "letters in relief, fitted into w x h around the point 'at' (x, y, z of the back)"
    f=bpy.data.fonts.load(FONT+font+'.ttf',check_existing=True); L=[]; X=0.; bpy.context.view_layer.update()
    def one(t,size=1.): c=bpy.data.curves.new('t','FONT'); c.body=t; c.font=f; c.size=size; c.extrude=0; o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); bpy.context.view_layer.update(); d=[tuple(v) for v in o.bound_box]; return o,c,min(p[0] for p in d),max(p[0] for p in d),min(p[1] for p in d),max(p[1] for p in d)
    o,c,x0,x1,y0,y1=one(s); k=min(w/((x1-x0)*track),h/(y1-y0)); bpy.data.objects.remove(o); adv=[]
    for i in range(len(s)+1): o,c,a,b,_,_=one(s[:i]+'|'); adv.append(b); bpy.data.objects.remove(o) # right edge of a bar after i letters
    tot=(x1-x0)*k*track
    for i,ch in enumerate(s):
        if ch==' ': continue
        c=bpy.data.curves.new('t','FONT'); c.body=ch; c.font=f; c.size=k; c.extrude=depth/2; c.bevel_depth=bev; c.bevel_resolution=2; o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); u=(adv[i]-adv[0]-x0)*k*track-tot/2; 
        a=dict(tilt).get(i,0.); o.rotation_euler=(math.pi/2,-a,0); o.location=(at[0]+u,-(at[2]+depth/2),at[1]-(y0+y1)/2*k-(abs(a)*.05)); c.materials.append(material(mat)); L.append(o)
    bpy.context.view_layer.update(); D=bpy.context.evaluated_depsgraph_get()
    for o in L: # real meshes, so that the attributes of the materials exist
        me=bpy.data.meshes.new_from_object(o.evaluated_get(D)); q=bpy.data.objects.new('txt',me); q.matrix_world=o.matrix_world; bpy.context.collection.objects.link(q); n=len(me.vertices)
        for nn,v in(('rnd',.5),('jnt',0.),('idd',.9)): at_=me.attributes.new(nn,'FLOAT','POINT'); at_.data.foreach_set('value',np.full(n,v,np.float32))
        bpy.data.objects.remove(o)
    return L
WALLBACK=[(-3,0),(3,0)]
JOBS={}
def job(f): JOBS[f.__name__]=f; return f
def run(n):
    t=time.time(); one=[(0,0)]; side=[(-3,0),(0,0),(3,0)]
    if n in SHOP: c,s,font,kind=SHOP[n]; k=K(True); shop(k,n); sign=[p for p in k.P if p['mat'].startswith('sign')]; k.P=[p for p in k.P if not p['mat'].startswith('sign')]; box=(0,3,0,3.66); ex=lambda s=s,font=font: [text(s,font,2.05,.215 if font!='limelight' else .235,(1.5+dx,3.13,.10),'gilt',tilt={'BAKERY':((2,.16),),'BOOKS':((3,-.22),),'FLOWERS':((5,.13),)}.get(s,()),track={'BOOKS':1.25,'CAFÉ':1.35}.get(s,1.06)) for dx in (0,)]; cp=side
    elif n.startswith('shutter'): k=K(True); shutter(k,n); box=(0,3,0,3.66); ex=None; cp=side
    elif n=='tower': k=K(True); tower(k); box=(0,3,0,3.2); ex=None; cp=[(i*3,j*3.2) for i in(-1,0,1) for j in(-1,0,1)]
    elif n.startswith('edge'): i=int(n[4:]); k=K(True); EDGE_[i](k); k.wall('wall:'+WM[i],0.,y0=-1.5); box=(0,3,0,.78); ex=None; cp=side
    elif n.startswith('plinth'): k=K(True); plinth(k,'stoneD' if n.endswith('D') else 'stoneG'); k.wall('wall:s1' if n.endswith('G') else 'wall:s5',2.,y0=0.); box=(0,3,0,.62); ex=None; cp=side
    else:
        f,w,h={'door0':(door0,1.9,3.3),'door1':(door1,1.9,3.3),'door2':(door2,1.2,2.45),'grate':(grate,1.2,1.05),'acbox':(acbox,.86,.60),'ebox':(ebox,.5,.8),'vent':(vent,.62,.62)}[n]; k=K(True); f(k); k.wall('stoneG',5.,x0=-1.,x1=4.,y0=-1.); box=(0,w,0,h); ex=None; cp=one
    w,h=int(round((box[1]-box[0])*PXM)),int(round((box[3]-box[2])*PXM))
    if LOOK:
        s=scene(1000,860); s.cycles.use_denoising=True; s.cycles.max_bounces=5; s.cycles.diffuse_bounces=3; s.cycles.samples=32; put(k,cp); ex and ex(); world((.30,.36,.50),(.10,.09,.08),(.42,.42,.46),1.); l=bpy.data.lights.new('sun','SUN'); l.energy=3.2; l.angle=.05; l.color=(1.,.93,.82); o=bpy.data.objects.new('sun',l); bpy.context.collection.objects.link(o); look_at(o,(-3,5,4),(0,0,0)); m=((box[0]+box[1])/2,(box[2]+box[3])/2,0); q=max(box[1]-box[0],box[3]-box[2])
        c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); c.lens=18/math.tan(math.radians(40)/2); look_at(o,(m[0]-q*.62,m[1]+(q*.10 if not n.startswith('edge') else -q*.5),q*1.45),m); s.camera=o; im=s.render.image_settings; im.file_format='PNG'; s.render.film_transparent=False; s.render.filepath=OUT+n+'-look.png'; bpy.ops.render.render(write_still=True); print('LOOK',n,'%.1fs'%(time.time()-t),flush=True); return
    scene(w,h); put(k,cp); ex and ex(); f=OUT+n+'.exr'; shoot(f,*box); d=read(f); os.remove(f); np.savez(OUT+n+'.npz',box=np.array(box),**{a:b.astype(np.float16) for a,b in d.items()}); print('CELL',n,w,h,'%.1fs'%(time.time()-t),flush=True)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)

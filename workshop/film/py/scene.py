# church + figure in one scene, set to any moment of the film
import sys,os,time,math; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; sys.path[0:0]=[S+'film/py']; sys.path.append(S+'bl/py')
import bpy,numpy as np; from actor import *; import motion as mo; from lib import B,look_at,world,area
K=dict(cand=float(os.environ.get('CAND','5200')),red=float(os.environ.get('RED','260000')),blue=float(os.environ.get('BLUE','30000')))
class Scene:
    def __init__(s,fig=True,church=True,threads=4):
        if fig: bpy.ops.wm.open_mainfile(filepath=S+'film/d/rig.blend')
        else: bpy.ops.wm.read_factory_settings(use_empty=True)
        s.sc=bpy.context.scene; 
        for o in list(bpy.data.objects):
            if o.type in('LIGHT','CAMERA'): bpy.data.objects.remove(o)
        s.fig=[o for o in bpy.data.objects]; s.A=Actor() if fig else None
        if church:
            with bpy.data.libraries.load(S+'film/d/church.blend') as (a,b): b.objects=list(a.objects)
            for o in b.objects: bpy.context.collection.objects.link(o)
            s.ch=[o for o in b.objects if o.type=='MESH']; s.fl=sorted([o for o in s.ch if o.name.startswith('flame')],key=lambda o:int(o.name[5:])); s.lamps=sorted([o for o in b.objects if o.name.startswith('cl')],key=lambda o:int(o.name[2:])); s.k0=[tuple(o.scale) for o in s.fl]; s.lk=[1.]*len(s.lamps); s.moon=[o for o in b.objects if o.type=='LIGHT' and o not in s.lamps]
        else: s.ch=[]; s.fl=[]; s.lamps=[]; s.moon=[]
        c=bpy.data.cameras.new('cam'); s.cam=bpy.data.objects.new('cam',c); bpy.context.collection.objects.link(s.cam); s.sc.camera=s.cam; c.sensor_fit='VERTICAL'; c.sensor_height=24; c.sensor_width=24; c.dof.use_dof=True; c.dof.aperture_fstop=float(os.environ.get('FST','.28')); c.dof.aperture_blades=0; c.clip_start=.5; c.clip_end=900; world(top=(.010,.012,.022),bot=(.004,.003,.005),hor=(.012,.010,.018),k=1.); c=s.sc.cycles; r=s.sc.render; r.engine='CYCLES'; c.device='CPU'; r.use_persistent_data=True; r.threads_mode='FIXED'; r.threads=threads; c.use_adaptive_sampling=True; c.adaptive_threshold=float(os.environ.get('ADA','.05')); c.adaptive_min_samples=8; c.use_denoising=True; c.max_bounces=6; c.diffuse_bounces=2; c.glossy_bounces=3; c.transmission_bounces=4; c.transparent_max_bounces=12; c.sample_clamp_indirect=4.; c.sample_clamp_direct=30.; c.use_light_tree=True; c.caustics_reflective=False; c.caustics_refractive=False
        # one more lamp: the candles near his face
        l=bpy.data.lights.new('key','AREA'); l.shape='DISK'; l.size=3.2; l.color=(1.,.58,.24); s.key=bpy.data.objects.new('key',l); bpy.context.collection.objects.link(s.key); s.key.visible_camera=False
        l=bpy.data.lights.new('rim','AREA'); l.shape='DISK'; l.size=3.; l.color=(1.,.10,.05); s.rim=bpy.data.objects.new('rim',l); bpy.context.collection.objects.link(s.rim); s.rim.visible_camera=False
        l=bpy.data.lights.new('cool','AREA'); l.shape='DISK'; l.size=4.; l.color=(.36,.50,1.); s.cool=bpy.data.objects.new('cool',l); bpy.context.collection.objects.link(s.cool); s.cool.visible_camera=False
        if fig and s.moon: # the red light from behind does not shine through the beard
            for l in [o for o in s.moon if o.data.color[0]>.9]+[s.rim]:
                k=bpy.data.collections.new('no_'+l.name); l.light_linking.receiver_collection=k
                for o in s.fig:
                    if o.name.startswith(('silver2','beard','brow')): k.objects.link(o)
                for c_ in k.collection_objects: c_.light_linking.link_state='EXCLUDE'
        s.capeV=None
        f=S+'film/d/cape.npy'
        if fig and os.path.exists(f): s.capeV=np.load(f,mmap_mode='r')
    def out(s,t): # how far a candle is blown out: a wave from him outwards
        return None
    def light(s,t):
        x0,z0=0.,mo.ZS; 
        for i,o in enumerate(s.lamps):
            x,y=o.location[0],-o.location[1]; d=math.hypot(x-x0,y-z0); tb=mo.DARK+d*.0042+.05*math.sin(i*7.3); k=1-ss(tb,tb+.20,t); fk=1+.13*mo.wob(t,7.,i+20)+.10*mo.wob(t,2.6,i+50); gust=1+.35*ss(tb-.35,tb-.02,t)*mo.wob(t,19.,i); kk=(.75 if i>=16 and i<26 else 2.2 if i==26 else 1.); o.data.energy=K['cand']*kk*k*fk*gust; o.hide_render=bool(k<=0)
        for i,o in enumerate(s.fl):
            x,y=o.location[0],-o.location[1]; d=math.hypot(x-x0,y-z0); tb=mo.DARK+d*.0042+.09*math.sin(i*3.7); k=1-ss(tb,tb+.13,t); g=ss(tb-.40,tb,t); a,b,c=s.k0[i]; h=1+.16*mo.wob(t,5.5,i)+.10*mo.wob(t,11.,i+99); lean=.10*mo.wob(t,3.1,i+7)+g*.9*mo.wob(t,16.,i+3); aw=math.atan2(x-x0,-(y-z0)); o.scale=(a*(1+.08*mo.wob(t,8.,i+5))*max(k,.01),b*max(k,.01),c*h*max(k,.01)*(1-.35*g)); o.rotation_euler=(lean,g*.8*math.sin(i*2.1)+.08*mo.wob(t,2.9,i+31),0); o.hide_render=bool(k<=.02)
        for o in s.moon:
            n=o.name; o.data.energy={'a':1}.get(n,1)*(K['red'] if o.data.color[0]>.9 else K['blue']*(1. if o.location[0]>0 else .45))
        z=mo.Z0-float(mo.dist(t)); c=mo.ease(t,5.6,7.8); off=1-ss(mo.DARK,mo.DARK+.22,t); fk=1+.09*mo.wob(t,6.,70)+.08*mo.wob(t,2.2,71); h=np.array([0,16.6,z]); look_at(s.key,h+np.array([-15.,2.6,6.5]),h); s.key.data.energy=(700+2000*c)*off*fk; look_at(s.rim,h+np.array([7.5-2.5*c,3.5+11.*c,-19.]),h); s.rim.data.energy=(9000-3200*c); look_at(s.cool,h+np.array([17.,6.,9.]),h); s.cool.data.energy=2600+900*c
    def at(s,t,hidebody=()):
        s.light(t); p,g,f=mo.cam(t); look_at(s.cam,p,g); s.cam.data.angle=math.radians(f)
        if s.A:
            T=mo.body(s.A,t); hl=.16; T2=mo.body(s.A,max(0,t-hl)); Hn=T[s.A.BI['Head']]; lag=T2[s.A.BI['Head']].copy(); jh=np.asarray(s.A.J['Head'],float); lag[:3,3]=Hn[:3,:3]@jh+Hn[:3,3]-lag[:3,:3]@jh; go=1-mo.ease(t,mo.TA+.2,mo.TB+.3); ph=2*math.pi*(t-.2)/(2*mo.TS); s.A.sway=np.array([.20*math.sin(ph-.9)*go,0,.05*math.cos(2*ph)*go+.12*go]); cape=None
            if s.capeV is not None: x=min(max(t*mo.FPS,0),len(s.capeV)-1); i=int(x); j=min(i+1,len(s.capeV)-1); cape=np.asarray(s.capeV[i],float)*(1-(x-i))+np.asarray(s.capeV[j],float)*(x-i)
            hd=T[s.A.BI['Head']]; hc_=hd[:3,:3]@np.array([0,16.4,1.1])+hd[:3,3]; fd=p-g; fd=(p-hc_)@(fd/np.linalg.norm(fd)); s.cam.data.dof.focus_distance=float(fd)
            s.T=T; o=s.A.pose(T,mo.face(t),gaze=mo.eyes(t),lag=lag,cape=cape); s.A.apply(o); s.pts=o
    def fast(s): c=s.sc.cycles; c.max_bounces=4; c.diffuse_bounces=1; c.glossy_bounces=2; c.transmission_bounces=3; c.transparent_max_bounces=8; c.use_fast_gi=True; c.fast_gi_method='REPLACE'; c.ao_bounces_render=1; s.sc.world.light_settings.distance=30
    def size(s,w,h=None,spp=16): s.sc.render.resolution_x=w; s.sc.render.resolution_y=h or w; s.sc.render.resolution_percentage=100; s.sc.cycles.samples=spp
    def show(s,fig=True,church=True,film=False):
        for o in s.fig: o.visible_camera=fig
        for o in s.ch: o.visible_camera=church
        s.sc.render.film_transparent=film
    def passes(s): # layers for the comic drawing and for calming the noise: depth, direction, colour, light; matte of the figure
        vl=s.sc.view_layers[0]
        for k in('use_pass_z','use_pass_normal','use_pass_diffuse_color','use_pass_glossy_color','use_pass_emit'): setattr(vl,k,True)
        a=vl.aovs.add(); a.name='matte'; a.type='VALUE'
        for m in {sl.material for o in s.fig for sl in o.material_slots if sl.material}: n=m.node_tree.nodes.new('ShaderNodeOutputAOV'); n.aov_name='matte'; n.inputs['Value'].default_value=1.
    def full(s,f,all_=True):
        "f.png in 16 bit as seen, f.npz with the layers; and where the camera is"
        import OpenEXR; r=s.sc.render; i=r.image_settings; v=s.sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=0.; t=time.time()
        if hasattr(i,'media_type'): i.media_type='MULTI_LAYER_IMAGE'
        i.file_format='OPEN_EXR_MULTILAYER'; i.color_depth='16'; i.exr_codec='ZIPS'; r.filepath=f[:-4]+'.exr'; bpy.ops.render.render(write_still=True)
        if hasattr(i,'media_type'): i.media_type='IMAGE'
        i.file_format='PNG'; i.color_mode='RGB'; i.color_depth='16'; bpy.data.images['Render Result'].save_render(f[:-4]+'_.png',scene=s.sc)
        with OpenEXR.File(f[:-4]+'.exr',separate_channels=True) as h: C={k:np.array(q.pixels) for pt in h.parts for k,q in pt.channels.items()}
        d={}
        for k in C: q=k.split('.'); d.setdefault(q[-2] if len(q)>1 else 'c',{})[q[-1]]=C[k]
        o={}
        for k,q in d.items():
            c='RGB' if all(x in q for x in 'RGB') else 'XYZ' if all(x in q for x in 'XYZ') else ''.join(sorted(q)); o[k.replace(' ','_')]=np.stack([q[x] for x in c],-1) if len(c)>1 and all(x in q for x in c) else list(q.values())[0]
        keep=dict(Depth=o['Depth'].astype(np.float32),matte=o['matte'].astype(np.float16)); 
        if all_: keep.update({k:o[k].astype(np.float16) for k in('Normal','Diffuse_Color','Glossy_Color','Emission') if k in o})
        M=np.array(s.cam.matrix_world); np.savez(f[:-4]+'.npz',cam=M,fov=s.cam.data.angle,**keep); os.remove(f[:-4]+'.exr'); os.rename(f[:-4]+'_.png',f); print('%s %.1fs'%(os.path.basename(f),time.time()-t),sorted(o) if s.first else '',flush=True); s.first=0
    first=1
    def png(s,f,exp=0.):
        r=s.sc.render; s.sc.view_settings.view_transform='AgX'; s.sc.view_settings.look='AgX - Medium High Contrast'; s.sc.view_settings.exposure=exp; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGB'; r.image_settings.color_depth='8'; r.filepath=f; t=time.time(); bpy.ops.render.render(write_still=True); print('%s %.1fs'%(os.path.basename(f),time.time()-t),flush=True)

# the furnished rooms as plain data: colour, direction, place and number of every part (no light, no patterns)   comicroom.py name...  -> ct/rid/<name>.npz
import rooms; from rooms import *; import rend
PLAIN={'boards':'#8a5c3a','bulb':'#fff4d2','shade':'#ffc978'}
def flat(m):
    if m in MATS: return MATS[m]
    g=G('F'+m)
    if m in WP:
        kind,a,b=WP[m][:3]
        if kind in('check','tile'):
            n=512; y,x=np.mgrid[0:n,0:n]/n; q=((np.floor(x*4)+np.floor(y*4))%2) if kind=='check' else ((((x*8)%1<.05)|((y*8)%1<.05))*1.); A=np.array(hexl(a)); C=np.array(hexl(b)); t=g.n('ShaderNodeTexImage',{'image':img('F'+m,(A*(1-q[...,None])+C*q[...,None]).astype(np.float32)),'projection':'BOX','projection_blend':0.,'interpolation':'Closest'},Vector=g.pos()).outputs[0]
        else: t=hexl(a)
    else: t=hexl(PLAIN[m]) if m in PLAIN else g.attr('Col')
    geo=g.n('ShaderNodeNewGeometry')
    def aov(name,v): o=g.n('ShaderNodeOutputAOV'); o.aov_name=name; g.put(o.inputs['Color'],v)
    aov('alb',t); aov('nor',geo.outputs['Normal']); aov('pos',geo.outputs['Position']); c=g.n('ShaderNodeCombineXYZ'); g.put(c.inputs[0],g.attr('idd','Fac')); g.put(c.inputs[1],1. if m in('bulb','shade') else 0.); aov('idd',c.outputs[0]); MATS[m]=g.out(g.pbr(base=(.5,.5,.5),rough=1.)); return MATS[m]
rend.material=flat
def shot(n):
    t=time.time(); f,W,H,y0,KK,px=ROOMS[n]; LIG.clear(); k=K(True); f(k); w=1536 if px>400 else 1024; h=int(round(w*H/W)); s=reset(w,h,1); s.cycles.use_denoising=False; s.cycles.use_adaptive_sampling=False; s.cycles.max_bounces=0; s.cycles.pixel_filter_type='BOX'; s.cycles.filter_width=.01; vl=s.view_layers[0]
    for q in('alb','nor','pos','idd'): a=vl.aovs.add(); a.name=q; a.type='COLOR'
    for i,p in enumerate(k.P): p['id']=i+1
    MATS.clear(); put(k); c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); c.sensor_fit='HORIZONTAL'; c.lens=c.sensor_width/2/(W/2/KK); look_at(o,(W/2,y0+H/2,KK),(W/2,y0+H/2,0.)); s.camera=o; c.clip_start=.1; c.clip_end=40
    im=s.render.image_settings
    if hasattr(im,'media_type'): im.media_type='MULTI_LAYER_IMAGE'
    im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='32'; im.exr_codec='ZIP'; p=S+'ct/rid/'+n+'.exr'; s.render.filepath=p; bpy.ops.render.render(write_still=True); import OpenEXR; ch={}
    for q in OpenEXR.File(p).parts:
        for m,c in q.channels.items(): ch[m]=np.asarray(c.pixels)
    out={}
    for m in('alb','nor','pos','idd'):
        ks=[c for c in ch if ('.'+m) in c or c.startswith(m)]; one=[c for c in ks if ch[c].ndim==3]; out[m]=ch[one[0]][...,:3].astype(np.float32) if one else np.stack([ch[[c for c in ks if c.endswith('.'+q)][0]] for q in 'RGB'],-1).astype(np.float32)
    os.remove(p); np.savez_compressed(S+'ct/rid/'+n+'.npz',id=np.round(out['idd'][...,0]*255).astype(np.int32),lamp=out['idd'][...,1]>.5,lig=np.array(LIG,np.float32).reshape(-1,5),**{q:out[q].astype(np.float32 if q=='pos' else np.float16) for q in('alb','nor','pos')}); print('RID',n,len(k.P),'parts','%.1fs'%(time.time()-t),flush=True)
if __name__=='__main__':
    for n in sys.argv[1:]: shot(n)

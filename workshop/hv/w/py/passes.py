# one render, two files: the picture (PNG) and all layers for the comic version (EXR -> npz)
import bpy,os,time,numpy as np
def render2(path,exr=True):
    s=bpy.context.scene; vl=s.view_layers[0]; t=time.time()
    if exr:
        for k in('use_pass_z','use_pass_normal','use_pass_diffuse_color','use_pass_diffuse_direct','use_pass_diffuse_indirect','use_pass_glossy_direct','use_pass_glossy_color','use_pass_emit','use_pass_subsurface_direct','use_pass_subsurface_color','use_pass_object_index','use_pass_transmission_direct'):
            if hasattr(vl,k): setattr(vl,k,True)
        i=s.render.image_settings
        if hasattr(i,'media_type'): i.media_type='MULTI_LAYER_IMAGE'
        i.file_format='OPEN_EXR_MULTILAYER'; i.color_depth='16'; i.exr_codec='ZIP'; s.render.filepath=path[:-4]+'.exr'
    bpy.ops.render.render(write_still=True); 
    if exr:
        i=s.render.image_settings
        if hasattr(i,'media_type'): i.media_type='IMAGE'
        i.file_format='PNG'; i.color_mode='RGBA'; i.color_depth='16'; bpy.data.images['Render Result'].save_render(path,scene=s)
        import OpenEXR
        with OpenEXR.File(path[:-4]+'.exr',separate_channels=True) as f: C={(pt.name()+'.'+k if k.count('.')==0 else k):np.array(v.pixels) for i_,pt in enumerate(f.parts) for k,v in f.channels(i_).items()}
        d={}
        for k in C: p=k.split('.'); d.setdefault(p[-2] if len(p)>1 else 'c',{})[p[-1]]=C[k]
        o={}
        for k,v in d.items(): q=next((x for x in('RGBA','XYZ','V','Z') if all(c in v for c in x)),None) or ('RGB' if all(c in v for c in 'RGB') else ''.join(sorted(v)) if all(len(c)==1 for c in v) else None); q=list(q) if q else sorted(v); o[k.replace(' ','_')]=np.stack([v[c] for c in q],-1).astype(np.float32 if k=='Depth' else np.float16)
        np.savez(path[:-4]+'.npz',**o); os.remove(path[:-4]+'.exr'); print({k:v.shape for k,v in o.items()})
    print('render %.1fs %s'%(time.time()-t,path),flush=True)
if __name__=='__main__':
    import sys; sys.path.insert(0,'.')
    from fig import *
    reset(160,120,8); g=G('t'); m=g.out(g.pbr(base=(.6,.1,.1),rough=.4)); bpy.ops.mesh.primitive_uv_sphere_add(); bpy.context.object.data.materials.append(m); area((-4.,4.,4.),(0,0,0),2.,400,(1,1,1)); world(k=1.); camera(np.array([0,0,0.]),3.,dist=10.); render2(sys.argv[1])

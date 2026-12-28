import bpy,time
print(bpy.app.version_string)
bpy.ops.wm.read_factory_settings(use_empty=False)
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=64; s.render.resolution_x=480; s.render.resolution_y=600; s.cycles.use_denoising=True
print([x for x in dir(s.cycles) if 'denois' in x]); print(bpy.types.Curves.bl_rna.functions.keys())
s.render.filepath='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/t0.png'
t=time.time(); bpy.ops.render.render(write_still=True); print('t',time.time()-t)

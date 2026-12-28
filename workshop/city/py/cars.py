import bpy,sys,math,mathutils,numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
C='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/city/gz/'
def img(p): return bpy.data.images.load(C+p)
T={'Hatchback':'hatchback/materials/textures/hatchback.png','Wheels3':'hatchback/materials/textures/wheels3.png','Ambulance':'ambulance/materials/textures/ambulance.png','Firetruck_Wheels':'suv/materials/textures/wheels_01.png','Bus':'bus/materials/textures/bus.png'}
for i,m in enumerate(['hatchback','pickup','ambulance','bus']):
    before=set(bpy.data.objects)
    if m=='pickup': 
        try: bpy.ops.wm.collada_import(filepath=C+'pickup/meshes/pickup.dae')
        except Exception as e: print('dae',e); continue
    else: bpy.ops.wm.obj_import(filepath=C+f'{m}/meshes/{m}.obj',up_axis='Z',forward_axis='Y')
    obs=[o for o in bpy.data.objects if o not in before]
    for o in obs:
        if o.type!='MESH': continue
        P=np.array([o.matrix_world@v.co for v in o.data.vertices]); uv=np.array([d.uv for d in o.data.uv_layers.active.data]); print(m,o.name,len(o.data.polygons),sum(len(p.vertices)-2 for p in o.data.polygons),P.min(0).round(2),P.max(0).round(2),'uv',uv.min(0).round(2),uv.max(0).round(2),[x.name for x in o.data.materials])
    allP=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in obs if o.type=='MESH']); lo,hi=allP.min(0),allP.max(0); L=max(hi-lo)
    k=4.4/L; M=mathutils.Matrix.Translation((0 if i%2==0 else 6, 0 if i<2 else 7,0))@mathutils.Matrix.Scale(k,4)@mathutils.Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]))
    for o in obs:
        if o.parent is None: o.matrix_world=M@o.matrix_world
        if o.type!='MESH': continue
        for mt in o.data.materials:
            n=mt.name.split('.')[0]; f=T.get(n)
            if m=='pickup': f='pickup/materials/textures/'+('wheels2.jpg' if 'heel' in n else 'pickup_diffuse.jpg')
            if not f: print('mat?',n); continue
            mt.use_nodes=True; nt=mt.node_tree; nt.nodes.clear(); t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(f); b=nt.nodes.new('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value=.35; out=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(t.outputs[0],b.inputs[0]); nt.links.new(b.outputs[0],out.inputs[0])
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1)
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); co.location=(12,-9,8); co.rotation_euler=(mathutils.Vector((3,3,0))-co.location).to_track_quat('-Z','Y').to_euler(); c.lens=38; S.camera=co
S.render.engine='CYCLES'; S.cycles.samples=24; S.cycles.use_denoising=False; S.render.resolution_x=1100; S.render.resolution_y=750; S.view_settings.view_transform='Standard'; S.render.filepath=C+'../cars.png'; bpy.ops.render.render(write_still=True)

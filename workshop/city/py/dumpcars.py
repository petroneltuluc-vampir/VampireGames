import bpy,numpy as np,json
C='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/city/'
for m,sc in (('hatchback',.0254),('pickup',1),('ambulance',.0254),('bus',.01)):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if m=='pickup': bpy.ops.wm.collada_import(filepath=C+'gz/pickup/meshes/pickup.dae')
    else: bpy.ops.wm.obj_import(filepath=C+f'gz/{m}/meshes/{m}.obj',up_axis='Z',forward_axis='Y')
    V=[];
    for o in bpy.data.objects:
        if o.type!='MESH': continue
        me=o.data; me.transform(o.matrix_world); me.calc_loop_triangles(); uv=me.uv_layers.active.data; mats=[x.name.split('.')[0] for x in me.materials]
        for t in me.loop_triangles:
            w=1 if 'heel' in mats[t.material_index] else 0
            for k,l in enumerate(t.loops): c=me.vertices[t.vertices[k]].co; n=me.corner_normals[l].vector; V.append([c.x*sc,c.y*sc,c.z*sc,n.x,n.y,n.z,uv[l].uv[0],uv[l].uv[1],w])
    V=np.array(V,np.float32); V.tofile(C+f'car_{m}.f32'); print('car',m,len(V)//3,V[:,:3].min(0),V[:,:3].max(0),'wheel uv',V[V[:,8]==1][:,6:8].min(0),V[V[:,8]==1][:,6:8].max(0),'body uv',V[V[:,8]==0][:,6:8].min(0),V[V[:,8]==0][:,6:8].max(0))

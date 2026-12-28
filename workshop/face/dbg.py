import re
s=open('por.py').read().split('# ---------- skin')[0]
s+='''
print('H',H.shape,np.isnan(H).sum(),H[int(.33*n),n//2],raw[int(.33*n),n//2],isskin[int(.33*n),n//2],H.dtype)
a=np.clip(H,0,1); im=bpy.data.images.new('x',n,n); q=np.ones((n,n,4),np.float32); q[...,:3]=a; im.pixels.foreach_set(q[::-1].ravel()); im.filepath_raw=OUT; im.file_format='PNG'; im.save()
gi={g.index:g.name for g in ob.vertex_groups}
for nm in ('Bip01 LEye','Bip01 REye'):
    ix=ob.vertex_groups[nm].index; vs=[v.index for v in me.vertices if any(g.group==ix and g.weight>.9 for g in v.groups)]; print(nm,len(vs),rest[vs].min(0).round(4),rest[vs].max(0).round(4))
'''
open('dbg_run.py','w').write(s)

import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py')
from scene import *
s=Scene(fig=True,threads=4); s.at(3.2); z=mo.Z0-float(mo.dist(3.2)); print('stands at',z)
for n,V in s.pts.items():
    V=np.asarray(V).reshape(-1,3); r=s.A.R[n]
    if r['name'] in('hair','beard','silver2','nfur','brow','skin') or n.startswith('sh_cape') or n.startswith('eyeball'): o=s.A.ob[n]; print(n,V.min(0).round(1),V.max(0).round(1),'nan',np.isnan(V).sum(),o.type,'hide',o.hide_render,[m.type for m in o.modifiers],len(V),'data',len(o.data.attributes['position'].data) if o.type=='CURVES' else len(o.data.vertices))
c=np.load(S+'film/d/cape.npy',mmap_mode='r'); print('cape',c[77].min(0).round(1),c[77].max(0).round(1))
R=s.A.X['cape']; P=s.A.skin(R['V'],R['W'],s.T); print('skinned cape',P.min(0).round(1),P.max(0).round(1)); print('row tops',[ (i,c[77][i*61+30].round(1).tolist(),P[i*61+30].round(1).tolist()) for i in (0,4,12,24,36,48)])

# a light copy of a vehicle with a painted texture:  low.py who [size] ; needs out/<who>u*_hull.bin and out/<who>h*_*.bin (+ .msk)
import sys,os,subprocess,time; sys.path.insert(0,'.')
from vscene import *
import importlib, vmats, bmesh, glob
from PIL import Image
who=sys.argv[1]; RES=int(sys.argv[2]) if len(sys.argv)>2 else 1024; T0=time.time(); mod=importlib.import_module('v_'+who); L=dict(tris=3400,sym=True,groups=[''],res=RES); L.update(getattr(mod,'LOW',{})); RES=L['res']
QEM=B0+'../bl/lo/qem'; start(64,1)
def tri(F): return np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]) if F.shape[1]==4 else F
def qem(V,F,n,W=None,el=2e-5):
    fn='/tmp/qv_%s_%d'%(who,os.getpid()); W=np.ones(len(V)) if W is None else W; f=open(fn+'.i','wb'); f.write(np.array([len(V),len(F)],np.int32).tobytes()); f.write(V.astype(np.float32).tobytes()); f.write(F.astype(np.int32).tobytes()); f.write(np.zeros(len(F),np.int32).tobytes()); f.write(np.asarray(W,np.float32).tobytes()); f.close(); subprocess.check_call([QEM,fn+'.i',fn+'.o',str(n),str(el)]); d=open(fn+'.o','rb').read(); nv,nf=np.frombuffer(d[:8],np.int32); V=np.frombuffer(d[8:8+nv*12],np.float32).reshape(-1,3).astype(float); F=np.frombuffer(d[8+nv*12:8+nv*12+nf*12],np.int32).reshape(-1,3).astype(int); os.remove(fn+'.i'); os.remove(fn+'.o'); return V,F
def hull(f,close,sym,void=True):
    "one closed skin round everything: narrow gaps and holes (up to twice 'close') are filled"
    from scipy.ndimage import distance_transform_edt as edt,label,gaussian_filter; from skimage.measure import marching_cubes
    with open(f,'rb') as o: nx,ny,nz,x0=np.fromfile(o,np.int32,4); g=np.fromfile(o,np.float32,4); d=np.fromfile(o,np.float32).reshape(nz,ny,nx)
    h=float(g[3])
    if close>0:
        m=int(close/h)+3; e=np.pad(d,m,constant_values=9.); out=edt(e>0)*h; ins=edt(out<close)*h; c=gaussian_filter((close-ins).astype(np.float32),.8); d=np.minimum(e,c+.55*h)[m:-m,m:-m,m:-m]
    if void: l,n=label(d>0); d=np.where((d>0)&(l!=l[0,0,0]),-h*.5,d)
    if sym: d=d[:,:,x0:]; ox=0.
    else: ox=float(g[0])
    V,F,_,_=marching_cubes(np.clip(d,-1,1),0.); V=V[:,::-1]*h+np.array([ox,g[1],g[2]]); return V.astype(float),F[:,::-1].astype(int)
def comps(V,F,least):
    "without small loose bits"
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    i=np.concatenate([F[:,0],F[:,1]]); j=np.concatenate([F[:,1],F[:,2]]); n,l=connected_components(coo_matrix((np.ones(len(i)),(i,j)),shape=(len(V),)*2),directed=False); lf=l[F[:,0]]; lo=np.full((n,3),9e9); hi=-lo; np.minimum.at(lo,l,V); np.maximum.at(hi,l,V); e=np.linalg.norm(hi-lo,axis=1); keep=e[lf]>least; F=F[keep]; u=np.unique(F); r=np.zeros(len(V),int); r[u]=np.arange(len(u)); return V[u],r[F]
def lap(V,F,n,l=.5,mu=-.53,fix=None):
    from scipy.sparse import coo_matrix
    a=np.concatenate([F[:,0],F[:,1],F[:,2]]); b=np.concatenate([F[:,1],F[:,2],F[:,0]]); M=coo_matrix((np.ones(len(a)*2),(np.concatenate([a,b]),np.concatenate([b,a]))),shape=(len(V),)*2).tocsr(); M.data[:]=1; d=np.asarray(M.sum(1)).ravel()[:,None]+1e-9
    for _ in range(n):
        for k in(l,mu):
            D=(M@V/d-V)*k; 
            if fix is not None: D[fix,0]=0
            V=V+D
    return V
OBJ=[]; GR=L['groups']; area=[]
raw=[]
for g in GR:
    V,F=hull(OUTD+who+'u'+g+'.grid',L.get('close',.020),L['sym']); V,F=comps(V,F,L.get('least',.05)); V=lap(V,F,L.get('smooth',3),fix=(V[:,0]<1e-6) if L['sym'] else None)
    raw.append((V,F)); a=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1).sum()/2; area.append(a)
tot=L['tris']; share=L.get('share') or [a/sum(area) for a in area]
for g,(V,F),s in zip(GR,raw,share):
    n0=len(F); v,f=qem(V,F,int(tot*s)); 
    if L['sym']: v[np.abs(v[:,0])<.006,0]=0
    print('part',g or '-',n0,'->',len(f),'triangles',len(v),'points %.1fs'%(time.time()-T0),flush=True); me=bpy.data.meshes.new('low'+g); me.vertices.add(len(v)); me.vertices.foreach_set('co',B(v).astype(np.float32).ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.astype(np.int32).ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype=np.int32)); me.update(calc_edges=True); me.validate(); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); OBJ.append((g,me))
# ---- unfold all parts into one picture
s=bpy.context.scene; vl=bpy.context.view_layer; lows=[]
for g,me in OBJ: o=bpy.data.objects.new('low'+g,me); bpy.context.collection.objects.link(o); lows.append(o); me.uv_layers.new(name='uv')
def only(L,act=None):
    for o in s.objects: o.select_set(False)
    for o in L: o.select_set(True)
    vl.objects.active=act or L[0]
import xatlas
at=xatlas.Atlas(); PV=[]
for o in lows:
    me=o.data; P=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',P); F=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',F); PV.append((P.reshape(-1,3),F.reshape(-1,3).astype(np.uint32))); at.add_mesh(*PV[-1])
co=xatlas.ChartOptions(); co.max_cost=L.get('cost',2.4); co.max_iterations=3; co.normal_deviation_weight=L.get('ndev',2.); co.roundness_weight=.01; co.straightness_weight=6.; po=xatlas.PackOptions(); po.padding=max(2,RES//512); po.resolution=RES; po.bruteForce=True; po.rotate_charts=True; po.bilinear=True; at.generate(co,po)
# one page only: the size of the picture decides how many points per length
k=at.texels_per_unit if hasattr(at,'texels_per_unit') else 0
if at.atlas_count>1 or True:
    lo_,hi_=1.,2000.
    for _ in range(9):
        t=(lo_*hi_)**.5; a2=xatlas.Atlas(); [a2.add_mesh(*q) for q in PV]; po.texels_per_unit=t; a2.generate(co,po)
        if a2.atlas_count==1 and a2.width<=RES and a2.height<=RES: lo_=t; at=a2
        else: hi_=t
print('unfolded into',at.chart_count,'pieces,',round(lo_),'points per unit, page',at.width,at.height,flush=True)
for o,k in zip(lows,range(len(lows))):
    vm,ix,uv=at[k]; uv=uv*np.array([at.width/RES,at.height/RES]) if uv.max()<=1.001 else uv/RES; me=o.data; me.uv_layers['uv'].uv.foreach_set('vector',uv[ix.reshape(-1)].astype(np.float32).ravel()); assert (vm[ix.reshape(-1)]==PV[k][1].reshape(-1)).all()
def uvs(me): q=np.empty(len(me.loops)*2,np.float32); me.uv_layers['uv'].uv.foreach_get('vector',q); return q.reshape(-1,3,2)
R2=RES*2; from PIL import ImageDraw
def cover(me):
    im=Image.new('L',(R2,R2),0); d=ImageDraw.Draw(im); U=uvs(me)*R2; U[...,1]=R2-U[...,1]
    for t in U: d.polygon([tuple(q) for q in t],fill=255,outline=255)
    return np.asarray(im)>0
CV=[cover(o.data) for o in lows]; print('unfolded: %.0f%% of the picture used, %.1fs'%(100*np.mean(np.any(CV,0)),time.time()-T0),flush=True)
# ---- the big model, part by part
M=mod.mats() if hasattr(mod,'mats') else vmats.standard(); HI={}; made={}
for g in GR:
    HI[g]=[]
    for f in sorted(glob.glob(OUTD+who+'h'+g+'_*.bin')):
        k=os.path.basename(f)[len(who+'h'+g)+1:-4]
        if k in('glass','hull') or k not in M: continue
        P,F,C=load(f); ms=np.fromfile(f[:-4]+'.msk',np.float32).reshape(-1,3) if os.path.exists(f[:-4]+'.msk') else np.zeros((len(P),3),np.float32)
        if L['sym']: q=P[F][:,:,0].max(1)>-.06; F=F[q]; u=np.unique(F); r=np.zeros(len(P),np.int32); r[u]=np.arange(len(u)); P,C,ms,F=P[u],C[u],ms[u],r[F]
        if not len(F): continue
        if k not in made: made[k]=M[k]() if callable(M[k]) else M[k]
        HI[g].append(mesh('hi'+g+'_'+k,P,F,made[k],attrs={'Col':C[:,:3],'cav':C[:,3],'edge':C[:,4],'Msk':ms}))
if hasattr(mod,'extra_low'): mod.extra_low(HI,GR)
print('big model: %d faces %.1fs'%(sum(len(o.data.polygons) for h in HI.values() for o in h),time.time()-T0),flush=True)
def src(bs,name): k=bs.inputs[name]; return (k.links[0].from_socket if k.links else None),(k.default_value if not k.links else None)
def wire(kind):
    for m in {mt for h in HI.values() for o in h for mt in o.data.materials}:
        t=m.node_tree; out=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0]; bs=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED']; bs=bs[0] if bs else None; g=G_(t)
        def val(name,alt):
            if bs is None: return alt
            a,b=src(bs,name); return a if a is not None else b
        if kind=='light': d=t.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(1,1,1,1); a=val('Normal',None); (hasattr(a,'is_output') and t.links.new(a,d.inputs['Normal'])); t.links.new(d.outputs[0],out.inputs[0]); continue
        gl=m.name.startswith('glow'); e=t.nodes.new('ShaderNodeEmission')
        if kind=='color': c=g.attr('Col') if gl else val('Base Color',(.5,.5,.5,1)); g.put(e.inputs[0],c)
        else:
            q=g.n('ShaderNodeSeparateColor',Color=g.attr('Msk')); me_=val('Metallic',0.); ro=val('Roughness',.5); co=val('Coat Weight',0.); keep=g.map(me_,.4,.8,1.,0.); mi=g.m('MAXIMUM',g.mul(me_,g.add(1.,g.mul(ro,-.9))),g.mul(co,.34)); w=g.n('ShaderNodeCombineColor'); g.put(w.inputs[0],g.mul(q.outputs[0],keep)); g.put(w.inputs[1],g.mul(q.outputs[1],keep)); g.put(w.inputs[2],0. if gl else mi); g.put(e.inputs[0],w.outputs[0])
        t.links.new(e.outputs[0],out.inputs[0])
class G_(G):
    def __init__(s,t): s.t=t
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; g=G(tree=w.node_tree); c=g.n('ShaderNodeTexCoord').outputs['Generated']; z=g.n('ShaderNodeSeparateXYZ',Vector=c).outputs['Z']; g.link(g.n('ShaderNodeBackground',Color=g.ramp(g.map(z,-1,1),[(0,.42),(.45,.62),(.75,1.05),(1,1.35)]),Strength=1.).outputs[0],g.n('ShaderNodeOutputWorld').inputs[0])
bk=s.render.bake; bk.use_selected_to_active=True; bk.cage_extrusion=L.get('cage',.026); bk.max_ray_distance=L.get('reach',.13); bk.margin=0; bk.use_clear=True; s.cycles.use_denoising=False; s.cycles.use_adaptive_sampling=False; s.cycles.diffuse_bounces=1; s.cycles.max_bounces=2
im=bpy.data.images.new('bake',R2,R2,alpha=False,float_buffer=True,is_data=True); lm=bpy.data.materials.new('lowm'); lm.use_nodes=True; tn=lm.node_tree.nodes.new('ShaderNodeTexImage'); tn.image=im; lm.node_tree.nodes.active=tn
for o in lows: o.data.materials.clear(); o.data.materials.append(lm)
RP={}
for kind,spp in(('light',L.get('spp',16)),('color',2),('mask',1)):
    wire(kind); s.cycles.samples=spp; full=np.zeros((R2,R2,3),np.float32)
    for g_,o,cv in zip(GR,lows,CV):
        for h in HI: 
            for q in HI[h]: q.hide_render=(h!=g_) if kind!='light' else False
        for q in lows: q.hide_render=q is not o
        only(HI[g_]+[o],o); 
        if kind=='light': bk.use_pass_direct=True; bk.use_pass_indirect=True; bk.use_pass_color=False
        bpy.ops.object.bake(type='DIFFUSE' if kind=='light' else 'EMIT'); a=np.empty(R2*R2*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(R2,R2,4)[::-1,:,:3]; full[cv]=a[cv]
    RP[kind]=full; print('painted',kind,'%.1fs'%(time.time()-T0),flush=True)
from scipy.ndimage import distance_transform_edt
cv=np.any(CV,0); hit=cv&(RP['light'].max(-1)>1e-4); print('missed %.2f%%'%(100*(1-hit.sum()/cv.sum()))); ix=distance_transform_edt(~hit,return_distances=False,return_indices=True); RP={k:v[ix[0],ix[1]] for k,v in RP.items()}; gap=cv&~hit; gap=gap&(distance_transform_edt(gap)<40); RP['color'][gap]*=.25; RP['mask'][gap]*=.2
dn=lambda a:(a[0::2,0::2]+a[1::2,0::2]+a[0::2,1::2]+a[1::2,1::2])/4
li=RP['light'].mean(-1,keepdims=True); li=li/np.percentile(li[hit],70); gm=L.get('shade',.85); C=RP['color']*np.clip(li,0,1.6)**gm; C=dn(C); srgb=np.where(C<=.0031308,C*12.92,1.055*np.power(np.maximum(C,1e-9),1/2.4)-.055); Image.fromarray((np.clip(srgb,0,1)*255+.5).astype(np.uint8)).save(B0+'out/%s-c.png'%who); Image.fromarray((np.clip(dn(RP['mask']),0,1)*255+.5).astype(np.uint8)).save(B0+'out/%s-m.png'%who)
# ---- points for the game: normals weighted by area, split at hard edges
D={}
for g_,o in zip(GR,lows):
    me=o.data; n=len(me.vertices); P=np.empty(n*3,np.float32); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); P=np.stack([P[:,0],P[:,2],-P[:,1]],-1); F=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',F); F=F.reshape(-1,3); U=uvs(me)
    fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); ar=np.linalg.norm(fn,axis=1); un=fn/(ar[:,None]+1e-12); vf=[[] for _ in range(n)]
    for i,t in enumerate(F):
        for k in t: vf[k].append(i)
    cosl=math.cos(math.radians(L.get('hard',48))); N=np.zeros(F.shape+(3,))
    for i,t in enumerate(F):
        for j,k in enumerate(t):
            q=np.array(vf[k]); w_=ar[q]*((un[q]@un[i])>cosl); m=(un[q]*w_[:,None]).sum(0)
            if L['sym'] and P[k,0]==0: m[0]=0 if abs(un[i][0])<.8 else m[0]
            N[i,j]=m/(np.linalg.norm(m)+1e-12)
    key=np.concatenate([F.reshape(-1,1),np.round(U.reshape(-1,2)*RES*4),np.round(N.reshape(-1,3)*24)],1).astype(int); u,ix_,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); D['P'+g_]=P[F.reshape(-1)[ix_]]; D['U'+g_]=U.reshape(-1,2)[ix_]; D['N'+g_]=N.reshape(-1,3)[ix_]; D['F'+g_]=inv.reshape(-1,3); print('part',g_ or '-',len(F),'triangles',len(ix_),'points')
np.savez(B0+'out/%s.low.npz'%who,groups=np.array(GR),sym=L['sym'],**D); print('done %.1fs'%(time.time()-T0))

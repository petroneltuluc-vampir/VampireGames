# the studio for the vehicles: loads the sculpted parts, light, camera, picture
import sys,os; sys.path.insert(0,'.')
from lib import *
import lib, vmats
B0='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/hv/m/'; OUTD=os.environ.get('CCDIR',B0+'out/')
def load(f):
    with open(f,'rb') as o:
        n,m=np.fromfile(o,np.int32,2); P=np.fromfile(o,np.float32,n*3).reshape(-1,3); F=np.fromfile(o,np.int32,m*4).reshape(-1,4); C=np.fromfile(o,np.float32,n*5).reshape(-1,5)
    return P,F,C
def parts(name,M=None,skip=()):
    import glob
    M=M or vmats.standard(); out={}; made={}
    for f in sorted(glob.glob(OUTD+name+'_*.bin')):
        k=os.path.basename(f)[len(name)+1:-4]
        if k in skip: continue
        P,F,C=load(f)
        if k not in M: print('no material for',k); continue
        if k not in made: made[k]=M[k]() if callable(M[k]) else M[k]
        out[k]=mesh(name+'_'+k,P,F,made[k],attrs={'Col':C[:,:3],'cav':C[:,3],'edge':C[:,4]})
    return out
def env(k=1.,refl=1.,pano='pano-mushroom.png',turn=0.,amb=(.050,.060,.105)):
    "what glossy things mirror: the mushroom world; for the rest a soft dark sky"
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; g=G(tree=w.node_tree); c=g.n('ShaderNodeTexCoord').outputs['Generated']; r=g.n('ShaderNodeMapping',Vector=c,Rotation=(0,0,turn)).outputs[0]
    if pano.endswith('.npy'): a=np.load(B0+'out/'+pano); im=bpy.data.images.new('env',a.shape[1],a.shape[0],float_buffer=True,is_data=True); im.pixels.foreach_set(a.ravel()); im.update()
    else: im=bpy.data.images.load(B0+'out/'+pano)
    t=g.n('ShaderNodeTexEnvironment',{'image':im},Vector=r).outputs[0]
    z=g.n('ShaderNodeSeparateXYZ',Vector=c).outputs['Z']; am=g.ramp(g.map(z,-1,1),[(0,(.016,.018,.050)),(.5,amb),(1,(.030,.028,.075))]); lp=g.n('ShaderNodeLightPath'); gl=lp.outputs['Is Glossy Ray']; b1=g.n('ShaderNodeBackground',Color=am,Strength=k).outputs[0]; b2=g.n('ShaderNodeBackground',Color=t,Strength=refl).outputs[0]; g.link(g.n('ShaderNodeMixShader',i0=gl,i1=b1,i2=b2).outputs[0],g.n('ShaderNodeOutputWorld').inputs[0])
def lights(c=(0,.2,0),k=1.,s=1.,az=38.,key=(1.,.95,.88),rimL=(.25,.55,1.),rimR=(1.,.30,.34),kk=1.,kr=1.,kred=.55,kf=1.,top=1.,under=(.35,.50,1.),ku=1.,strips=1.):
    "the light of the character pictures, turned with the camera: warm key from the upper left, cool fill from the right, blue and red from behind"
    a=math.radians(az); X=np.array([math.cos(a),0,-math.sin(a)]); Z=np.array([math.sin(a),0,math.cos(a)]); c=np.asarray(c,float); P=lambda x,y,z:c+(X*x+Z*z+np.array([0,y,0]))*s; k=k*s*s
    area(P(-3.6,5.8,5.6),c,2.4*s,880*k*kk,key); area(P(5.6,2.6,5.4),c,5.*s,250*k*kf,(.80,.88,1.))
    area(P(-6.0,2.4,-3.8),c,1.6*s,1150*k*kr,rimL,size_y=5.*s); area(P(5.8,2.6,-3.6),c,1.6*s,1150*k*kr*kred,rimR,size_y=5.*s)
    area(P(.4,7.2,-1.6),c,3.0*s,520*k*top,(.88,.92,1.)); area(P(.4,-5.0,3.0),c,5.*s,120*k*kf*ku,under)
    # long soft lamps that only show as reflections
    area(P(-2.6,4.6,6.4),c,7.5*s,170*k*strips,(1.,.97,.93),size_y=.55*s,vis_diffuse=False); area(P(6.4,3.0,2.6),c,.5*s,110*k*strips,(.80,.90,1.),size_y=6.*s,vis_diffuse=False); area(P(-5.2,2.2,2.6),c,.35*s,70*k*strips,(.75,.88,1.),size_y=5.*s,vis_diffuse=False)
def cam(az=36.,el=15.,dist=11.,fov=26.,target=(0,.25,.15),roll=0.,shift=(0,0)):
    "az: degrees from the nose to its left side (in the picture the nose points to the lower left); el: above"
    from mathutils import Vector,Quaternion
    a,e=math.radians(az),math.radians(el); t=np.array(target,float); p=t+dist*np.array([math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e)]); c=bpy.data.cameras.new('cam'); o=bpy.data.objects.new('cam',c); bpy.context.collection.objects.link(o); c.sensor_fit='HORIZONTAL'; c.sensor_width=36; c.lens=18/math.tan(math.radians(fov)/2); c.shift_x,c.shift_y=shift; look_at(o,p,t)
    if roll: o.rotation_euler=(o.rotation_euler.to_quaternion()@Quaternion((0,0,1),math.radians(roll))).to_euler()
    c.clip_end=300; bpy.context.scene.camera=o; return o
def start(w=640,spp=24,ar=1.42,**k): return reset(w,int(round(w/ar/2)*2),spp,threads=int(os.environ.get('TH','0')),**k)

def fit(margin=.03,ar=None,skip=('glass',),up=0.):
    "puts the vehicle in the middle of the picture, as big as possible, without changing the point of view"
    s=bpy.context.scene; o=s.camera; c=o.data; bpy.context.view_layer.update(); M=np.array(o.matrix_world.inverted()); lo=np.array([9.,9.]); hi=-lo
    for b in s.objects:
        if b.name.startswith('glow_'): continue
        if b.type=='MESH' and len(b.data.vertices):
            n=len(b.data.vertices); q=np.empty(n*3,np.float32); b.data.vertices.foreach_get('co',q); q=q.reshape(-1,3)[::3]@M[:3,:3].T+M[:3,3]; a=q[:,:2]/-q[:,2:3]; lo=np.minimum(lo,a.min(0)); hi=np.maximum(hi,a.max(0))
        elif b.type=='CURVES':
            q=np.empty(len(b.data.points)*3,np.float32); b.data.points.foreach_get('position',q); q=q.reshape(-1,3)[::7]@M[:3,:3].T+M[:3,3]; a=q[:,:2]/-q[:,2:3]; lo=np.minimum(lo,a.min(0)); hi=np.maximum(hi,a.max(0))
    A=s.render.resolution_x/s.render.resolution_y; m=(lo+hi)/2; w=max(hi[0]-lo[0],(hi[1]-lo[1])*A)/(1-2*margin); c.lens=36/w; c.shift_x=m[0]/w; c.shift_y=m[1]/w-up; print('picture: width %.3f, height %.3f -> aspect of the vehicle %.2f'%(w,(hi[1]-lo[1]),(hi[0]-lo[0])/(hi[1]-lo[1])))

def pane(name,c,r,keep,mat,n=(220,160),th=(0,math.pi),ph=(-math.pi/2,math.pi/2)):
    "a clear smooth sheet: part of an ellipsoid. keep(P): which points stay"
    a,b=np.meshgrid(np.linspace(*th,n[1]),np.linspace(*ph,n[0]),indexing='ij'); P=np.stack([np.sin(a)*np.sin(b)*r[0],np.cos(a)*r[1],np.sin(a)*np.cos(b)*r[2]],-1).reshape(-1,3)+np.asarray(c); i=np.arange(n[0]*n[1]).reshape(n[1],n[0]); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); k=keep(P); F=F[k[F].all(1)]; u=np.unique(F); m=np.zeros(len(P),int); m[u]=np.arange(len(u)); return mesh(name,P[u],m[F],mat)

def noise2(x,y,seed=0,oct=5):
    "soft noise in the plane, 0..1"
    def one(x,y,k):
        i=np.floor(x).astype(int); j=np.floor(y).astype(int); u=x-i; v=y-j; u=u*u*(3-2*u); v=v*v*(3-2*v); h=lambda a,b: np.modf(np.abs(np.sin(a*127.1+b*311.7+k*74.7)*43758.5453))[0]; return (h(i,j)*(1-u)+h(i+1,j)*u)*(1-v)+(h(i,j+1)*(1-u)+h(i+1,j+1)*u)*v
    s=0; a=.5
    for k in range(oct): s=s+a*one(x,y,seed+k*13); x=x*2.03+7.1; y=y*2.03+3.7; a*=.5
    return s/.97
def flame(name,pts,w,az,el,cols=((.55,.02,.0),(1.,.17,.01),(1.,.50,.06),(1.,.86,.45)),k=9.,seed=1,sheets=3,n=(220,110),rough=1.,spread=.0,power=1.):
    "a flame along a soft line through pts, half widths w; made of thin sheets that face the camera"
    a,e=math.radians(az),math.radians(el); view=np.array([math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e)]); P=np.asarray(pts,float); t=np.linspace(0,1,n[0]); m=len(P)-1; x=t*m; i=np.minimum(x.astype(int),m-1); f=(x-i)[:,None]; G_=lambda j: np.where((j<0)[:,None],P[0]*2-P[1],np.where((j>m)[:,None],P[m]*2-P[m-1],P[np.clip(j,0,m)])); p0,p1,p2,p3=G_(i-1),G_(i),G_(i+1),G_(i+2); C=.5*((2*p1)+(p2-p0)*f+(2*p0-5*p1+4*p2-p3)*f*f+(3*p1-p0-3*p2+p3)*f**3); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); W=np.interp(t,np.linspace(0,1,len(w)),w)
    m_=bpy.data.materials.get('glowflame')
    if m_ is None: g=G('glowflame'); m_=g.out(g.n('ShaderNodeMixShader',i0=g.attr('al','Fac'),i1=g.n('ShaderNodeBsdfTransparent').outputs[0],i2=g.n('ShaderNodeEmission',Color=g.attr('Col'),Strength=g.attr('st','Fac')).outputs[0]).outputs[0])
    for q in range(sheets):
        S=np.cross(T,view); S/=np.linalg.norm(S,axis=1,keepdims=True); off=view*(q-(sheets-1)/2)*W.mean()*.8; v=np.linspace(-1.6,1.6,n[1]); U,Vv=np.meshgrid(t,v,indexing='ij'); sd=seed*17+q*5; L=np.linalg.norm(np.diff(C,axis=0),axis=1).sum()/max(W)
        wob=(noise2(U*L*.55+sd,Vv*0+sd,sd,3)-.5)*1.1*U; vv=Vv+wob; nn=noise2(U*L*.9+3*noise2(U*L*.6+9,Vv*1.3+sd,sd+3,3),vv*2.1+sd,sd+1); h=1.10-1.05*U**1.25-np.abs(vv)**1.7*(.62+.75*U)+(nn-.5)*2.3*rough*(.25+.75*U); h=h*ss(0,.06,U); al=ss(.05,.42,h)*ss(1.6,1.25,np.abs(Vv)); c=np.array(cols); u_=np.clip(h*1.15,0,1)*(len(c)-1); j=np.minimum(u_.astype(int),len(c)-2); fr=(u_-j)[...,None]; col=c[j]*(1-fr)+c[j+1]*fr; st=k*(.10+.90*np.clip(h,0,1.2)**1.6)*power; X=C[:,None]+S[:,None]*(Vv*W[:,None])[...,None]+off; idx=np.arange(n[0]*n[1]).reshape(n); F=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4); o=mesh('glow_%s%d'%(name,q),X.reshape(-1,3),F,m_,attrs={'Col':col.reshape(-1,3),'al':(al*(.62 if sheets>1 else .9)).reshape(-1),'st':st.reshape(-1)}); o.visible_shadow=False; o.visible_diffuse=False

def arc(name,a,b,seed=1,amp=.16,r=.008,col=(.45,.88,1.),k=26.,forks=3,lift=(0,.10,0)):
    "a flash of lightning between two points, with a few side branches"
    rn=np.random.default_rng(seed); m_=bpy.data.materials.get('glowarc%s'%name[:3])
    if m_ is None: g=G('glowarc%s'%name[:3]); m_=g.out(g.n('ShaderNodeEmission',Color=(*col,1),Strength=k).outputs[0])
    def way(a,b,amp,n=6):
        P=[np.asarray(a,float),np.asarray(b,float)]
        for i in range(n):
            Q=[P[0]]
            for u,v in zip(P[:-1],P[1:]): q=(u+v)/2+rn.normal(size=3)*amp*(np.linalg.norm(v-u)); q=q+(np.asarray(lift)*(i==0)); Q+=[q,v]
            P=Q
        return np.array(P)
    def tube(P,R0,R1,n=6):
        T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; U=np.cross(T,[.3,1,.2]); U/=np.linalg.norm(U,axis=1,keepdims=True)+1e-9; W=np.cross(T,U); t=np.linspace(0,2*np.pi,n,endpoint=False); R=np.linspace(R0,R1,len(P))[:,None,None]; X=P[:,None]+R*(U[:,None]*np.cos(t)[None,:,None]+W[:,None]*np.sin(t)[None,:,None]); i=np.arange(len(P)*n).reshape(len(P),n); F=np.stack([i[:-1],np.roll(i,-1,1)[:-1],np.roll(i,-1,1)[1:],i[1:]],-1).reshape(-1,4); return X.reshape(-1,3),F
    M=way(a,b,amp); L=[(M,r,r)]
    for f in range(forks): i=int(rn.integers(10,len(M)-10)); d=(M[min(len(M)-1,i+9)]-M[i-9]); d=d/np.linalg.norm(d)+rn.normal(size=3)*.7; L.append((way(M[i],M[i]+d*.22*(.6+rn.random()),amp,5)-np.asarray(lift)*0,r*.6,r*.12))
    V=[];Fs=[];o=0
    for P,a_,b_ in L: X,F=tube(P,a_,b_); V.append(X); Fs.append(F+o); o+=len(X)
    m=mesh('glow_'+name,np.concatenate(V),np.concatenate(Fs),m_); m.visible_shadow=False; return m
def noglare(ob,keep=()):
    "the big lamps do not show as white spots in this glass"
    c=bpy.data.collections.new('noglare'); c.objects.link(ob); c.collection_objects[0].light_linking.link_state='EXCLUDE'
    for l in bpy.context.scene.objects:
        if l.type=='LIGHT' and l.name not in keep: l.light_linking.receiver_collection=c

# title picture of Vampire Cards: title.py fg|bg OUT.png WIDTH SPP [threads]     (1 unit = 100 px of the 1600 x 900 picture at the place of the fan)
import sys, os, math, numpy as np
S='/tmp/claude-0/s/419743353919/scratchpad/'; sys.path[:0]=[S+'bl/py']; from lib import *
from mathutils import Matrix, Vector
MODE,OUT,W,SPP=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); TH=int(sys.argv[5]) if len(sys.argv)>5 else 0
s=reset(W,W*9//16,SPP,look='AgX - Medium High Contrast',threads=TH); D=34.; CY=5.6; TY=-3.25
def cam(blur=0.):
    c=bpy.data.cameras.new('cam'); o=bpy.data.objects.new('cam',c); bpy.context.collection.objects.link(o); c.sensor_fit='VERTICAL'; c.sensor_height=24; d=math.hypot(D,CY); c.lens=24*d/9.; look_at(o,(0,CY,D),(0,0,0)); c.clip_end=400; s.camera=o
    bpy.context.view_layer.update()
    if blur: c.dof.use_dof=True; c.dof.focus_distance=d-1.; c.dof.aperture_fstop=blur
    return o
def mesh(name,V,F,mat,smooth=True,uv=None,parent=None):
    m=bpy.data.meshes.new(name); m.from_pydata([tuple(v) for v in B(np.asarray(V,float))],[],[tuple(map(int,f)) for f in F]); m.update()
    if uv is not None:
        l=m.uv_layers.new(name='uv'); I=np.empty(len(m.loops),int); m.loops.foreach_get('vertex_index',I); l.data.foreach_set('uv',np.asarray(uv,np.float32)[I].ravel())
    for p in m.polygons: p.use_smooth=smooth
    o=bpy.data.objects.new(name,m); bpy.context.collection.objects.link(o); m.materials.append(mat) if mat else None; return o
def lathe(name,prof,mat,at=(0,0,0),n=128,smooth=True):
    P=np.asarray(prof,float); a=np.linspace(0,2*np.pi,n,endpoint=False); V=np.concatenate([np.stack([r*np.cos(a),np.full(n,y),r*np.sin(a)],1) for r,y in P])+np.asarray(at); k=len(P); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]; return mesh(name,V,F,mat,smooth)
def spline(pts,n=10): # smooth line through (r, y), a third value 1 = sharp corner
    out=[]; seg=[pts[0]]
    def flush(q):
        q=np.array([p[:2] for p in q],float)
        if len(q)<3: out.extend(q.tolist()); return
        from scipy.interpolate import PchipInterpolator; t=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T)+1e-6)]; u=np.linspace(0,t[-1],n*(len(q)-1)); out.extend(np.stack([PchipInterpolator(t,q[:,0])(u),PchipInterpolator(t,q[:,1])(u)],1).tolist())
    for p in pts[1:]:
        seg.append(p)
        if len(p)>2 or p is pts[-1]: flush(seg); seg=[p]
    return out
# ---------------------------------------------------------------- materials
def cardmat(f):
    g=G('card'); im=bpy.data.images.load(f); t=g.n('ShaderNodeTexImage',{'image':im,'interpolation':'Cubic'},Vector=g.n('ShaderNodeUVMap').outputs[0]).outputs[0]; p=g.pos(); q=g.n('ShaderNodeSeparateXYZ',Vector=p); w=g.mul(g.m('SINE',g.mul(q.outputs[0],150.)),g.m('SINE',g.mul(q.outputs[2],150.))); return g.out(g.pbr(base=t,rough=.36,spec=.45,coat=.28,coatrough=.16,normal=g.bump(w,.035,.004)))
def plain(name,c,rough=.5,**k): g=G(name); return g.out(g.pbr(base=rgb(c),rough=rough,**k))
def gold(name='gold',c='#d9a441',rough=.22): g=G(name); n=g.noise(g.pos(),3.,5.,.6); return g.out(g.pbr(base=g.mix(g.ss(.35,.7,n),rgb(c),tuple(.62*x for x in rgb(c))),metal=1.,rough=g.add(rough,g.mul(g.add(n,-.5),.25)),normal=g.bump(n,.08,.01)))
def felt(c1,c2):
    g=G('felt'); p=g.pos(); n=g.noise(p,1.1,5.,.6); f=g.noise(p,60.,3.,.7); h=g.voro(p,95.,'F1'); c=g.mix(g.ss(.3,.75,n),rgb(c1),rgb(c2)); c=g.mix(g.mul(f,.5),c,tuple(.55*x for x in rgb(c1))); return g.out(g.pbr(base=c,rough=.93,spec=.15,sheen=.55,sheenrough=.45,sheentint=(.75,.55,1.),normal=g.bump(g.add(f,h),.35,.012)))
def ivory():
    g=G('ivory'); p=g.pos(); n=g.noise(p,1.6,6.,.6); v=g.wave(g.warp(p,.5,.7),1.4,2.,3.); ao=g.n('ShaderNodeAmbientOcclusion',Distance=.35).outputs[1]; c=g.mix(g.mul(v,.12),rgb('#f0e6d0'),rgb('#dcc9a2')); c=g.mix(g.ss(.95,.45,ao),c,rgb('#6d4c28')); return g.out(g.pbr(base=c,rough=g.add(.24,g.mul(n,.14)),sss=.22,radius=(1.,.6,.35),sssscale=.12,coat=.5,coatrough=.08))
def ebony():
    g=G('ebony'); p=g.pos(); v=g.wave(g.vscale(g.warp(p,.4,.8),(1.,1.,.25)),3.,3.,3.); ao=g.n('ShaderNodeAmbientOcclusion',Distance=.35).outputs[1]; c=g.mix(v,rgb('#2a1716'),rgb('#0e0809')); c=g.mix(g.ss(.95,.45,ao),c,(.002,.001,.001)); return g.out(g.pbr(base=c,rough=.26,coat=.9,coatrough=.06,spec=.5))
# ---------------------------------------------------------------- things
CW,CH,CR=2.41,3.494,.216
def rounded(w,h,r,n=8,m=24): # outline from the top left, clockwise
    P=[]
    for cx,cy,a0 in ((-w/2+r,h/2-r,180),(w/2-r,h/2-r,90),(w/2-r,-h/2+r,0),(-w/2+r,-h/2+r,-90)): P+=[(cx+r*math.cos(math.radians(a0-90*i/n)),cy+r*math.sin(math.radians(a0-90*i/n))) for i in range(n+1)]
    return P
import shapely.geometry as sg, shapely
def card(f,M,bend=0.,twist=0.,th=.028,k=1.):
    "one card: M = 4x4 matrix, bend = how much the sides come forward"
    from shapely.ops import triangulate
    xs=np.linspace(-CW/2,CW/2,25); ys=np.linspace(-CH/2,CH/2,17); poly=sg.Polygon(rounded(CW,CH,CR)); V=[]; idx={}; F=[]
    def vid(x,y): key=(round(x,5),round(y,5)); idx.setdefault(key,len(idx)); (V.append((x,y)) if len(V)<len(idx) else None); return idx[key]
    for i in range(24):
        for j in range(16):
            c=sg.box(xs[i],ys[j],xs[i+1],ys[j+1]).intersection(poly)
            if c.is_empty or c.area<1e-7: continue
            F.append([vid(*q) for q in list(shapely.geometry.polygon.orient(c).exterior.coords)[:-1]])
    V=np.array(V); z=lambda q: bend*(q[:,0]/(CW/2))**2+twist*(q[:,0]*q[:,1])/(CW*CH/4); P=np.c_[V,z(V)]; n=len(V); front=P+[0,0,th/2]; back=P-[0,0,th/2]; uv=np.c_[V[:,0]/CW+.5,V[:,1]/CH+.5]; R=lambda p:(np.c_[p*[k,k,k],np.ones(len(p))]@np.asarray(M).T)[:,:3]
    mesh('front',R(front),F,cardmat(f),True,uv); mesh('back',R(back),[f[::-1] for f in F],BACK,True)
    O=np.array(poly.exterior.coords)[:-1]; q=np.c_[O,z(O)]; m=len(O); E=np.concatenate([R(q+[0,0,th/2]),R(q-[0,0,th/2])]); mesh('edge',E,[(i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m)],PAPER,True)
def T(x,y,z,rz=0,rx=0,ry=0): # degrees; first rx and ry in its own middle, then rz
    a=lambda ax,d:np.array(Matrix.Rotation(math.radians(d),4,ax)); M=a('Z',rz)@a('Y',ry)@a('X',rx); M[:3,3]=(x,y,z); return M
CH_R,CH_T=.76,.135
def chip(kind,x,y,z,ry=0.,tilt=(0,0),col=None):
    "a chip that lies on the table"
    if kind not in CM:
        g=G('chip'); im=bpy.data.images.load(f'{S}n27/tex/chip-{kind}.png'); t=g.n('ShaderNodeTexImage',{'image':im,'interpolation':'Cubic'},Vector=g.n('ShaderNodeUVMap').outputs[0]).outputs[0]; CM[kind]=(g.out(g.pbr(base=t,rough=.38,spec=.5,coat=.35,coatrough=.15,normal=g.bump(g.noise(g.pos(),40.,3.,.6),.05,.004))),plain('chipedge',{'red':'#b51827','blue':'#1e4fb8','black':'#1d1a22'}[kind],.42,coat=.3,coatrough=.2))
    M=T(x,y+CH_T/2,z,0,tilt[0],0)@T(0,0,0,tilt[1])@T(0,0,0,0,0,ry); n=96; a=np.arange(n)/n*2*np.pi; r=CH_R; b=.022; P=[(0,CH_T/2)]; 
    def ring(rr,y): return np.stack([rr*np.cos(a),np.full(n,y),rr*np.sin(a)],1)
    R=lambda p:(np.c_[p,np.ones(len(p))]@M.T)[:,:3]
    for sg_ in (1,-1):
        V=np.concatenate([[[0,sg_*CH_T/2,0]],ring(r*.62,sg_*CH_T/2),ring(r*.66,sg_*(CH_T/2-.012)),ring(r-b,sg_*(CH_T/2)),ring(r,sg_*(CH_T/2-b))]); F=[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+i*n+j,1+(i+1)*n+j,1+(i+1)*n+(j+1)%n,1+i*n+(j+1)%n) for i in range(3) for j in range(n)]; uv=np.c_[V[:,0]/r/2+.5,V[:,2]/r/2*-1+.5]; mesh('chip',R(V),F,CM[kind][0],True,uv)
    V=np.concatenate([ring(r,CH_T/2-b),ring(r,-CH_T/2+b)]); wh=lambda j:abs(((j+.5)/n*360+30)%60-30)<8.6; F=[(j,(j+1)%n,(j+1)%n+n,j+n) for j in range(n)]; mesh('e1',R(V),[f for j,f in enumerate(F) if wh(j)],PAPER,False); mesh('e2',R(V),[f for j,f in enumerate(F) if not wh(j)],CM[kind][1],True)
CM={}
def king(x,z,h,mat,ring):
    k=h/9.6; P=[(0,0),(1.95,0,1),(2.0,.25),(1.95,.62,1),(1.62,.80),(1.78,1.05),(1.72,1.32,1),(1.30,1.50),(1.02,2.1),(.78,3.4),(.72,4.6),(.80,5.2,1),(1.25,5.35),(1.32,5.52),(1.20,5.68,1),(.92,5.76),(1.02,5.95,1),(.86,6.05),(.98,6.6),(1.28,7.5),(1.36,7.75),(1.28,7.92,1),(1.0,8.12),(.45,8.38),(.24,8.46,1),(.30,8.58),(0,8.72)]; lathe('king',[(r*k,y*k) for r,y in spline(P)],mat,(x,TY,z)); lathe('kr',[(r*k,y*k) for r,y in spline([(1.60,.70,1),(1.74,.76),(1.76,.86),(1.66,.96,1)])],ring,(x,TY,z)); lathe('kr2',[(r*k,y*k) for r,y in spline([(.86,5.74,1),(1.06,5.80),(1.06,5.90),(.90,5.97,1)])],ring,(x,TY,z))
    c=sg.Polygon([(-.20,8.5),(-.16,8.95),(-.52,8.90),(-.52,9.36),(-.16,9.31),(-.22,9.78),(.22,9.78),(.16,9.31),(.52,9.36),(.52,8.90),(.16,8.95),(.20,8.5)]); slab(c,k,.17,.07,ring,(x,TY,z))
def slab(poly,k,d,bev,mat,at,ry=0.):
    cu=bpy.data.curves.new('slab','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=max(d*k-bev*k,.001); cu.bevel_depth=bev*k; cu.bevel_resolution=3
    for r in [poly.exterior,*poly.interiors]:
        q=np.array(r.coords)[:-1]*k; sp=cu.splines.new('POLY'); sp.points.add(len(q)-1); sp.points.foreach_set('co',np.c_[q,np.zeros(len(q)),np.ones(len(q))].ravel().astype(np.float32)); sp.use_cyclic_u=True
    cu.materials.append(mat); o=bpy.data.objects.new('slab',cu); bpy.context.collection.objects.link(o); o.matrix_world=Matrix.Translation(B(at))@Matrix.Rotation(math.radians(ry),4,'Z')@Matrix.Rotation(math.radians(90),4,'X'); return o
def knight(x,z,h,mat,ring,ry):
    "the head follows the knight of the chess game: its outline blown up, with eye, mouth, nostril and mane"
    from skimage import measure, draw; from scipy.ndimage import distance_transform_edt, gaussian_filter
    def q(p0,c,p1,n=16): t=np.linspace(0,1,n+1)[1:,None]; return ((1-t)**2*p0+2*t*(1-t)*c+t*t*p1).tolist()
    p=np.array([30.,79.]); P=[p.tolist()]
    for op in [('q',-1,-18,16,-30),('q',-8,4,-13,6),('q',-7,2,-9,-4),('q',-2,-6,5,-13),('q',8,-8,12,-16),('l',2,-9),('l',5,7),('q',20,1,28,22),('q',7,18,2,37)]:
        if op[0]=='l': n=p+op[1:]; P+=[(p+(n-p)*t).tolist() for t in (.5,1)]; p=n
        else: n=p+op[3:]; P+=q(p,p+op[1:3],n); p=n
    P=np.array(P); N=5.; w,hh=int(76*N),int(74*N); ox,oy=14,8; m=np.zeros((hh,w)); r,c=draw.polygon((P[:,1]-oy)*N,(P[:,0]-ox)*N,m.shape); m[r,c]=1; d=distance_transform_edt(m)/N; Y,X=np.mgrid[0:hh,0:w]/N; X+=ox; Y+=oy
    D0=np.interp(Y,[14,30,48,79],[8,11,12,17]); t=np.clip(d/D0,0,1); H=np.interp(Y,[14,24,34,48,62,79],[2.6,6.2,7.6,7.6,9.6,12.5])*np.sqrt(np.clip(1-(1-t)**2.2,0,1)); H=gaussian_filter(H,2.2)
    muz=np.exp(-(((X-31)/9)**2+((Y-44)/7)**2)); H-=1.3*muz*(m>0); chk=np.exp(-(((X-49)/8)**2+((Y-41)/8)**2)); H+=1.5*chk*(m>0)
    def groove(pts,wd,dp):
        nonlocal H; L=sg.LineString(pts); pt=shapely.points(X.ravel(),Y.ravel()); dd=shapely.distance(pt,L).reshape(X.shape); H-=dp*np.exp(-(dd/wd)**2)*(m>0)
    groove([(24.5,48.5),(28,47.5),(33,48.8),(36,47.2)],.75,1.9); groove([(26,42.5),(27.5,41.4),(29,42)],.8,1.5); groove([(40.5,30.2),(44,27.6),(48.5,28.6)],.8,1.2); eye=np.hypot(X-44.6,(Y-31.4)*1.15); H+=1.7*np.exp(-(eye/2.1)**4)-1.0*np.exp(-((eye-3.1)/.8)**2)
    for i,(a,b) in enumerate([((52,20),(57,27)),((58,21),(63,30)),((63.5,25),(68,34)),((67.5,30),(71.5,40)),((70.5,36),(73.8,47)),((72.6,43),(75.2,55)),((74,51),(76,63)),((74.5,59),(76.2,71))]): # the mane: hanging locks
        a,b=np.array(a,float),np.array(b,float); c0=a+(b-a)*.5+np.array([-4.2,3.5]); L=q(a,c0,b+np.array([-7.,2.])); groove([a.tolist()]+L,.75,1.6)
    H=gaussian_filter(np.maximum(H,0),1.0); zz=np.arange(-15,15.01,.2); vol=np.where(m[...,None]>0,H[...,None],-.6)-np.abs(zz); vol=gaussian_filter(vol,.8); V,F,_,_=measure.marching_cubes(vol,0,step_size=1); V=np.c_[V[:,1]/N+ox-52,79-(V[:,0]/N+oy),zz[0]+V[:,2]*.2]; k=h/86.; a=math.radians(ry); V=V*k; V[:,1]+=13.0*k; V=np.c_[V[:,0]*math.cos(a)+V[:,2]*math.sin(a),V[:,1],-V[:,0]*math.sin(a)+V[:,2]*math.cos(a)]+[x,TY,z]; mesh('knight',V,F[:,::-1],mat,True)
    P=[(0,0),(21,0,1),(21.6,2),(21,4.6,1),(18,6),(19.4,8.2),(18.8,10.4,1),(16.6,11.6),(16.2,13.6,1),(0,14.4)]; lathe('kb',[(r_*k,y*k) for r_,y in spline(P)],mat,(x,TY,z)); lathe('kbr',[(r_*k,y*k) for r_,y in spline([(17.8,4.9,1),(19.4,5.5),(19.5,6.3),(18.4,7.1,1)])],ring,(x,TY,z))
if MODE=='fg':
    cam(blur=2.2 if False else 0.); PAPER=plain('paper','#efe9da',.6); BACK=plain('backside','#3a0d16',.5,coat=.2)
    # the table: felt, a gold line, a dark rail at the back
    n=160; g=np.linspace(-1,1,n); V=[(x*26,TY,-5.+ (z+1)*3.6) for z in g for x in g]; mesh('table',V,[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(n-1) for j in range(n-1)],felt('#4a1f86','#2a0f58'),True); GO=gold()
    def bar(y,z,r,mat,x=30): a=np.linspace(0,2*np.pi,33)[:-1]; V=np.concatenate([np.stack([np.full(32,xx),y+r*np.sin(a),z+r*np.cos(a)],1) for xx in (-x,x)]); mesh('bar',V,[(i,(i+1)%32,(i+1)%32+32,i+32) for i in range(32)],mat)
    LAC=plain('lacquer','#12060c',.2,coat=1.,coatrough=.05); bar(TY-.10,-5.3,.42,LAC); bar(TY+.02,-4.84,.055,GO); bar(TY+.24,-5.55,.05,GO)
    def leather():
        g=G('rail'); p=g.pos(); v=g.voro(g.warp(p,.03,6.),26.,'DISTANCE_TO_EDGE'); n=g.noise(p,2.,5.,.6); return g.out(g.pbr(base=g.mix(n,rgb('#7a1a22'),rgb('#3c0c12')),rough=g.add(.44,g.mul(n,.2)),spec=.4,coat=.12,coatrough=.3,normal=g.bump(g.ss(.0,.10,v),.30,.012)))
    LE=leather(); xs=np.linspace(-14,14,561); a=np.linspace(0,2*np.pi,49)[:-1]; tuft=1-.10*np.exp(-((np.abs(((xs+1)%2)-1))/.10)**2); V=np.concatenate([np.stack([np.full(48,x),TY-.06+.62*q*np.sin(a),2.75+.62*q*np.cos(a)],1) for x,q in zip(xs,tuft)]); mesh('rail',V,[(i*48+j,i*48+(j+1)%48,(i+1)*48+(j+1)%48,(i+1)*48+j) for i in range(560) for j in range(48)],LE); bar(TY+.03,2.12,.05,GO); bar(TY-.05,3.42,.05,GO)
    t=np.linspace(0,2*np.pi,241); 
    for A,Z,wd in ((7.6,2.55,.040),(7.9,2.75,.016)): R0,R1=[np.stack([(A+q)*np.sin(t),np.full(241,TY+.006),-1.45+(Z+q)*np.cos(t)],1) for q in (-wd,wd)]; mesh('line',np.concatenate([R0,R1]),[(i,i+241,i+242,i+1) for i in range(240)],GO)
    # the fan
    L=['oracle-W1','schafkopf-E12','escoba-E12','poker-H13','oracle-H12','septica-S12','poker-S14'] if len(sys.argv)<7 else sys.argv[6].split(','); m=len(L); R=9.6; st=8.6; q=.93
    for i,f in enumerate(L): a=(i-(m-1)/2)*st; r=math.radians(a); card(f'{S}n25/cards/{f}.png',T(R*math.sin(r),-R-1.78+R*math.cos(r),4.3+i*.09,-a,-7,6),bend=.06,twist=.02,k=q)
    # chips, chess pieces and a coin card on the table
    rng=np.random.default_rng(4); st_=lambda L,x,z,j=.05: [chip(c,x+rng.uniform(-j,j),TY+i*CH_T,z+rng.uniform(-j,j),rng.uniform(0,60)) for i,c in enumerate(L)]
    king(-6.5,-1.0,3.9,ebony(),GO); knight(6.45,-.4,3.4,ivory(),GO,-22)
    st_(['red','red','black','red','blue','red','red'],-5.25,-2.3); st_(['blue','blue','black','blue','red'],-7.55,.9); st_(['black','red','red'],-5.6,.95); st_(['blue','red','blue','blue','black'],4.95,-2.6); st_(['red','red','blue'],7.75,1.05); chip('blue',5.45,TY,1.2,20); chip('red',7.9,TY,-2.4,9)
    for i,(c,x,z) in enumerate([('red',-1.6,-3.0),('blue',.1,-3.5),('black',1.7,-2.9),('red',.9,-2.2),('blue',-.7,-2.1)]): chip(c,x,TY+(.07 if i>2 else 0),z,i*23,(4*(i>2),-5*(i>2)))
    # light: soft key from the upper left in front, warm candles at both sides, the red moon from behind
    world((.05,.04,.09),(.02,.01,.02),(.05,.035,.06),1.); area((-8,12,19),(0,-2,2),9,2300,(1.,.94,.86)); area((2,-3,20),(0,-3.4,4),6,260,(1.,.86,.74),vis_glossy=False); area((12,5,13),(2,-2,0),7,380,(.62,.70,1.)); area((0,8.5,-13),(0,-2.2,1),6,1700,(1.,.20,.10),vis_glossy=True); area((-13,1.5,1),(-3,-2.6,1),1.6,330,(1.,.55,.22)); area((13,1.8,-1),(3,-2.6,1),1.6,330,(1.,.50,.20))
else:
    s.render.film_transparent=False; cam(); Z=-26.; F=(math.hypot(D,CY)-Z*math.cos(math.atan2(CY,D)))/math.hypot(D,CY); e=math.atan2(CY,D)
    # a wall far behind, square to the camera, in picture units: x, y as on the picture
    M=np.array(s.camera.matrix_world); ax=[M[:3,i] for i in range(3)]; dist=math.hypot(D,CY)
    def P3(x,y,depth): k=(dist+depth)/dist; q=np.array(s.camera.location)+ax[0]*x*k+ax[1]*y*k-ax[2]*(dist+depth); return Vector(q)
    def flat(poly,depth,ex,bev,mat):
        k=(dist+depth)/dist; cu=bpy.data.curves.new('wall','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=ex; cu.bevel_depth=bev; cu.bevel_resolution=3
        for g_ in getattr(poly,'geoms',[poly]):
            for r in [g_.exterior,*g_.interiors]:
                q=np.array(r.coords)[:-1]*k; sp=cu.splines.new('POLY'); sp.points.add(len(q)-1); sp.points.foreach_set('co',np.c_[q,np.zeros(len(q)),np.ones(len(q))].ravel().astype(np.float32)); sp.use_cyclic_u=True
        cu.materials.append(mat); o=bpy.data.objects.new('wall',cu); bpy.context.collection.objects.link(o); mw=Matrix([list(ax[0])+[0],list(ax[1])+[0],list(ax[2])+[0],[0,0,0,1]]).transposed(); mw.translation=P3(0,0,depth); o.matrix_world=mw; return o
    def disc(x,y,r,n=96): return sg.Polygon([(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,2*np.pi,n,endpoint=False)])
    def arch(x,y0,w,ys): # pointed arch: from y0 up to the springing ys, then two arcs
        A=[(x+w/2-w+w*math.cos(a)+0,ys+w*math.sin(a)) for a in np.linspace(0,math.pi/3,24)]; Bq=[(2*x-px,py) for px,py in A[::-1]]; return sg.Polygon([(x-w/2,y0),(x+w/2,y0)]+A+Bq)
    g=G('stone'); p=g.pos(); n1=g.noise(p,.8,8.,.62); n2=g.noise(p,9.,5.,.65); vv=g.voro(p,2.6,'DISTANCE_TO_EDGE'); STONE=g.out(g.pbr(base=g.mix(n1,rgb('#4b4254'),rgb('#221b2b')),rough=.82,normal=g.bump(g.add(n1,g.mul(n2,.4)),.6,.10)))
    big=sg.box(-12,-7,12,7); hole=arch(0,-7,5.0,.55); wall=big.difference(hole)
    for sx in (-1,1): wall=wall.difference(arch(sx*6.6,-7,2.3,1.1))
    flat(wall,14,.5,.10,STONE); fr=arch(0,-7,5.0,.55).difference(arch(0,-7,4.6,.62)); flat(fr,13.2,.25,.10,STONE)
    # tracery: two slim posts that cross each other in the point of the arch
    tr=sg.Polygon()
    for x in (-.835,.835): tr=tr.union(sg.LineString([(x,-7),(x,.55)]).buffer(.055))
    for x0,sg_ in ((-.835,1),(.835,-1),(-.835,-1),(.835,1)): cx_=x0+sg_*5.0; tr=tr.union(sg.LineString([(cx_-sg_*5.0*math.cos(a),.55+5.0*math.sin(a)) for a in np.linspace(0,1.2,40)]).buffer(.05))
    tr=tr.union(sg.LineString([(-2.5,-1.05),(2.5,-1.05)]).buffer(.05)).intersection(arch(0,-7,4.8,.58)); flat(tr,14.2,.14,.05,STONE)
    for sx in (-1,1): flat(sg.LineString([(sx*6.6,-7),(sx*6.6,3.2)]).buffer(.06).union(sg.LineString([(sx*6.6-1.2,1.2),(sx*6.6+1.2,1.2)]).buffer(.05)).intersection(arch(sx*6.6,-7,2.3,1.1)),14.2,.12,.04,STONE)
    # the blood moon: a ball with seas and craters, lit a little from the side
    k=(dist+40)/dist; bpy.ops.mesh.primitive_uv_sphere_add(segments=128,ring_count=64,radius=1.62*k,location=P3(-.02,2.0,40)); mo=bpy.context.object; bpy.ops.object.shade_smooth()
    g=G('moon'); p=g.vscale(g.pos(),1/(1.62*k)); sea=g.noise(p,1.7,8.,.60,.35); fi=g.noise(p,9.,8.,.66); h=0.
    cr=None; q=g.warp(p,.10,2.6)
    for sc,am in ((4.3,.55),(8.5,.42),(17.,.30),(36.,.20)): # craters: a hollow with a soft rim, each of its own size
        nd=g.n('ShaderNodeTexVoronoi',{'feature':'F1'},Vector=g.vscale(q,1.,(sc,sc*.3,0)),Scale=sc); d=nd.outputs['Distance']; own=g.n('ShaderNodeSeparateColor',Color=nd.outputs['Color']).outputs[0]; R_=g.map(own,.35,1.,.02,.42); x=g.m('DIVIDE',d,R_); on=g.ss(.40,.52,own)
        rim=g.mul(g.mul(g.add(g.mul(g.ss(.70,1.,x),g.ss(1.55,1.,x)),g.mul(g.ss(.95,.45,x),-.8)),am),on); cr=rim if cr is None else g.add(cr,rim)
    c=g.mix(g.ss(.42,.60,sea),rgb('#e8622f'),rgb('#7c1a0f')); c=g.mix(g.mul(g.ss(.40,.75,fi),.45),c,rgb('#ff9458')); c=g.mix(g.mul(g.ss(.10,.55,cr),.40),c,rgb('#ffb27c')); c=g.mix(g.mul(g.ss(-.05,-.5,cr),.45),c,rgb('#5a120a')); nrm=g.bump(g.add(cr,g.mul(fi,.35)),.75,.30); lw=g.n('ShaderNodeLayerWeight',Blend=.35).outputs['Facing']
    g.out(g.pbr(base=c,rough=1.,spec=0.,normal=nrm,emit=g.mix(g.ss(.55,1.,lw),c,g.mix(1.,c,(.45,.16,.10),'MULTIPLY')),emits=.42)); mo.data.materials.clear(); mo.data.materials.append(g.mat); mo.rotation_euler=(.4,.3,1.1)
    sunl=bpy.data.lights.new('s','SUN'); sunl.energy=2.1; sunl.color=(1.,.72,.50); sunl.angle=.02; so=bpy.data.objects.new('s',sunl); bpy.context.collection.objects.link(so); so.rotation_euler=(-ax[2]*1.+ax[0]*.55-ax[1]*.5).tolist() and Vector(tuple(-ax[2]+ax[0]*.6-ax[1]*.45)).to_track_quat('-Z','Y').to_euler()
    # three bats between the window and the moon
    H_=[(0,-.10),(.03,-.20),(.07,-.11),(.10,-.05),(.20,-.09),(.33,-.25),(.50,-.34),(.72,-.31),(.90,-.20),(1.02,-.04),(.90,-.07),(.78,.0),(.71,.13),(.62,.04),(.52,.03),(.43,.10),(.38,.21),(.30,.11),(.21,.10),(.13,.16),(.08,.27),(.03,.36),(0,.40)]
    BLK=plain('bat','#050206',1.); 
    for bx,by,bs,br,fl in ((.02,2.22,.56,-13,1.),(-1.17,2.35,.27,18,.72),(1.10,1.78,.23,-10,.85)):
        a=math.radians(br); pts=[(x,-y*fl) for x,y in H_]+[(-x,-y*fl) for x,y in H_[::-1][1:-1]]; flat(sg.Polygon([(bx+bs*(x*math.cos(a)-y*math.sin(a)),by+bs*(x*math.sin(a)+y*math.cos(a))) for x,y in pts]),26,.02,.0,BLK)
    # night sky with clouds behind the windows
    k2=(dist+70)/dist; g=G('sky'); p=g.vscale(g.n('ShaderNodeTexCoord').outputs['Generated'],(5.,3.,1.)); cl=g.noise(g.warp(p,.35,1.6),1.5,8.,.62,.2); g.link(g.n('ShaderNodeEmission',Color=g.ramp(cl,[(.30,rgb('#12061f')),(.52,rgb('#3a0f33')),(.66,rgb('#8a2430')),(.80,rgb('#d2572e'))]),Strength=.85).outputs[0],g.n('ShaderNodeOutputMaterial').inputs[0])
    c4=[P3(x,y,70) for x,y in ((-14,-8),(14,-8),(14,8),(-14,8))]; me=bpy.data.meshes.new('sky'); me.from_pydata([tuple(v) for v in c4],[],[(0,1,2,3)]); me.materials.append(g.mat); so2=bpy.data.objects.new('sky',me); bpy.context.collection.objects.link(so2); so2.visible_diffuse=False
    # light in the hall: candles low at both sides, red moonlight on the edges of the window
    world((.012,.008,.02),(.01,.005,.01),(.012,.008,.018),1.)
    def pt(x,y,d,pw,col,r=.3): l=bpy.data.lights.new('p','POINT'); l.energy=pw; l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); bpy.context.collection.objects.link(o); o.location=P3(x,y,d); o.visible_camera=False
    pt(-4.6,.4,10.5,900,(1.,.50,.20)); pt(4.6,.4,10.5,900,(1.,.50,.20)); pt(-8.4,2.4,10,420,(.62,.35,1.)); pt(8.4,2.4,10,420,(.62,.35,1.)); pt(0,3.2,17,1500,(1.,.26,.12),1.); pt(0,3.6,9,220,(1.,.35,.25))
s.render.filepath=OUT; import time; t0=time.time(); bpy.ops.render.render(write_still=True); print('done',MODE,round(time.time()-t0,1),'s')

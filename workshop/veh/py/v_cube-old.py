from vscene import *
CAM=dict(az=32,el=24,dist=6.4,fov=30,target=(0,.42,0))
def mats(): return vmats.standard(dark=lambda:vmats.anodised('dark'),steel=lambda:vmats.steel('steel',rough=.24))
def boards(L=(0,1,2,3,4,5),low=False):
    out=[]
    for s in L:
        z=np.load(OUTD+'board%d.npz'%s); A=z['axes']; W=1.54; M=vmats.board(s); a=W/2; g=np.linspace(-a,a,41 if low else 3); u,v=np.meshgrid(g,g,indexing='ij'); n=len(g); P=np.stack([u.ravel(),v.ravel(),0*u.ravel()],-1); i=np.arange(n*n).reshape(n,n); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); todo=[('board',P,F,np.ones((len(P),3)))]+[(k[2:],z[k],z['F_'+k[2:]],z['C_'+k[2:]]) for k in z.files if k.startswith('P_')]
        for k,P,F,C in todo:
            X=np.array([0,.42,0])+P[:,:1]*A[0]+P[:,1:2]*A[1]+(.80+P[:,2:3])*A[2]; o=mesh(('hi0_' if low else 'b_')+k+'%d'%s,X,F,M[k],attrs={'Col':C,'P0':np.c_[P[:,0]/W+.5,P[:,1]/W+.5,P[:,2]],'cav':np.ones(len(P)),'edge':np.ones(len(P)),'Msk':np.zeros((len(P),3))}); out.append(o)
    return out
def plight(p,e,col,r=.05): l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); bpy.context.collection.objects.link(o); o.location=B(p); return o
def build(view='main'):
    parts('cube',M=mats()); az={'back':150,'rear':155,'left':-90}.get(view,float(view[1:].split(',')[0]) if view[0]=='c' else CAM['az']); boards({'main':(0,1,4),'nose':(0,1,4)}.get(view,range(6))); env(refl=.9); lights(az=az,kk=1.35,kf=2.0,top=1.3)
    a,e=math.radians(CAM['az']),math.radians(CAM['el']); c=np.array([math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e)]); m=np.array([0,.42,0])
    for k,off,en,col in((2,(-.9,.9,0),210,(1.,.97,.92)),(0,(0,1.1,.5),170,(.85,.93,1.)),(1,(.6,0,.9),120,(.95,.95,1.))): r=c.copy(); r[[0,1]] if k==2 else None; r=np.array([-c[0] if k!=0 else c[0],-c[1] if k!=1 else c[1],-c[2] if k!=2 else c[2]]); area(m+(r+np.array(off)*.55)*7,m,3.2,en,col)
    return dict(bloom=.5)
VIEWS=dict(nose=dict(az=32,el=20,fov=9,target=(.35,.42,.80)))
def extra_low(HI,GR): HI[GR[0]]+=boards(low=True)
def lowmesh():
    "the light cube: flat faces only, a small bevel, deep windows, the big parts as boxes"
    V=[];F=[]; H,WI,D,b=.90,.77,.80,.024; h=H-b; m=np.array([0,.42,0]); C=[(-1,-1),(1,-1),(1,1),(-1,1)]
    def face(*q): i=len(V); V.extend(np.asarray(p,float) for p in q); F.extend((i,i+k,i+k+1) for k in range(1,len(q)-1))
    for s in range(6):
        z=np.load(OUTD+'board%d.npz'%s); A=z['axes']; P=lambda u,v,n: u*A[0]+v*A[1]+n*A[2]
        for k in range(4): a,c=C[k],C[(k+1)%4]; face(P(h*a[0],h*a[1],H),P(h*c[0],h*c[1],H),P(WI*c[0],WI*c[1],H),P(WI*a[0],WI*a[1],H)); face(P(WI*a[0],WI*a[1],H),P(WI*c[0],WI*c[1],H),P(WI*c[0],WI*c[1],D),P(WI*a[0],WI*a[1],D))
        face(*[P(WI*a[0],WI*a[1],D) for a in C])
        for x,y,w,l,t in z['big']:
            face(*[P(x+w*a[0],y+l*a[1],D+t) for a in C])
            for k in range(4): a,c=C[k],C[(k+1)%4]; face(P(x+w*a[0],y+l*a[1],D),P(x+w*c[0],y+l*c[1],D),P(x+w*c[0],y+l*c[1],D+t),P(x+w*a[0],y+l*a[1],D+t))
    def out(*q): q=[np.array(p,float) for p in q]; n=np.cross(q[1]-q[0],q[2]-q[0]); face(*(q if n@sum(q)>0 else q[::-1]))
    for a in range(3):
        u,v=(a+1)%3,(a+2)%3
        for s in(-1,1):
            for t in(-1,1):
                Q=[]
                for k,x,y in((-h,H,h),(h,H,h),(h,h,H),(-h,h,H)): p=np.zeros(3); p[a]=k; p[u]=s*x; p[v]=t*y; Q.append(p)
                out(*Q)
    for s in(-1,1):
        for t in(-1,1):
            for r in(-1,1): out((s*H,t*h,r*h),(s*h,t*H,r*h),(s*h,t*h,r*H))
    V=np.array(V)+m; q,ix,inv=np.unique(np.round(V*4000).astype(int),axis=0,return_index=True,return_inverse=True); return [(V[ix],inv.ravel()[np.array(F)])]
LOW=dict(sym=False,groups=['0'],hard=35,cage=.045,reach=.12,shade=.8,gain=1.35,mir=dict(dark=.10))

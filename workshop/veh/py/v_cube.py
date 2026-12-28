from vscene import *
CAM=dict(az=32,el=26,dist=6.4,fov=30,target=(0,.42,0))
def mats(): return vmats.standard(dark=vmats.oldstone,steel=vmats.oldiron,glow=lambda:vmats.glow('glow',2.7,.0),gem=lambda:vmats.litglass('gem',1.5))
def lowmats(): M=mats(); M['gem']=lambda:vmats.glow('glowgem',2.,.0); return M
def plight(p,e,col,r=.05): l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); bpy.context.collection.objects.link(o); o.location=B(p); return o
def cap(name,c,ax,mat,R=.700,z=.842,h=.050,n=(20,96)):
    "a clear lens in front of the light"
    r,a=np.meshgrid(np.linspace(0,1,n[0]),np.linspace(0,2*math.pi,n[1],endpoint=False),indexing='ij'); u,v=r*np.cos(a)*R,r*np.sin(a)*R; w=z+h*(1-r*r); ax=np.asarray(ax,float); s=np.array([ax[1],ax[2],ax[0]]); t=np.cross(ax,s); P=np.asarray(c)+u[...,None]*s+v[...,None]*t+w[...,None]*ax; i=np.arange(n[0]*n[1]).reshape(n); j=np.roll(i,-1,1); F=np.stack([i[:-1],i[1:],j[1:],j[:-1]],-1).reshape(-1,4); return mesh(name,P.reshape(-1,3),F,mat)
def build(view='main'):
    parts('cube',M=mats()); az={'back':150,'rear':155,'left':-90}.get(view,float(view[1:].split(',')[0]) if view[0]=='c' else CAM['az']); env(refl=.75); lights(az=az,kk=1.15,kf=1.4,top=1.2)
    if view!='low':
        L=[]
        for x in((0,0,1),(1,0,0),(0,1,0)): plight(np.array([0,.42,0])+np.array(x)*1.16,1.2,(.10,.80,1.),.16)
    return dict(bloom=.75)
VIEWS=dict(nose=dict(az=32,el=20,fov=9,target=(.35,.42,.80)),mid=dict(az=32,el=26,fov=13,target=(.1,.55,.4)))
AXES=[((1,0,0),(0,1,0),(0,0,1)),((0,0,-1),(0,1,0),(1,0,0)),((-1,0,0),(0,1,0),(0,0,-1)),((0,0,1),(0,1,0),(-1,0,0)),((1,0,0),(0,0,-1),(0,1,0)),((1,0,0),(0,0,1),(0,-1,0))]
def lowmesh():
    "the light cube: round lenses with clean steps; the broken edges are taken from the big shape. Then the rings that turn, seen from the front only"
    from scipy.ndimage import map_coordinates
    with open(OUTD+'cubeu0.grid','rb') as o: nx,ny,nz,x0=np.fromfile(o,np.int32,4); g=np.fromfile(o,np.float32,4); D=np.fromfile(o,np.float32).reshape(nz,ny,nx)
    m=np.array([0,.42,0]); sd=lambda P: map_coordinates(D,((np.atleast_2d(P)+m-g[:3])/g[3])[:,::-1].T,order=1,mode='nearest')
    def fall(P,N,up=.05,down=.16): # from outside onto the stone
        P=np.atleast_2d(np.array(P,float)); N=np.broadcast_to(np.asarray(N,float),P.shape); N=N/np.linalg.norm(N,axis=1)[:,None]; s=np.linspace(up,-down,106); v=np.stack([sd(P+N*q) for q in s]); k=np.argmax(v<0,axis=0); k=np.where((v<0).any(0),k,len(s)//3); return P+N*s[k][:,None]
    class Net:
        def __init__(s): s.V=[]; s.F=[]
        def tri(s,a,b,c,n):
            a,b,c=[np.asarray(q,float) for q in(a,b,c)]; k=np.cross(b-a,c-a); L=np.linalg.norm(k)
            if L<1e-7: return
            if k@np.asarray(n,float)<0: b,c=c,b
            i=len(s.V); s.V+=[a,b,c]; s.F.append((i,i+1,i+2))
        def strip(s,A,Bb,n,close=True): # between two rows of points with the same number of points; n: the direction outwards, one for all or one for each
            k=len(A); r=range(k if close else k-1); f=lambda i: n[i] if isinstance(n,list) else n
            for i in r: j=(i+1)%k; s.tri(A[i],A[j],Bb[j],f(i)); s.tri(A[i],Bb[j],Bb[i],f(i))
        def out(s): V=np.array(s.V)+m; q,ix,inv=np.unique(np.round(V*4000).astype(int),axis=0,return_index=True,return_inverse=True); F=inv.ravel()[np.array(s.F)]; F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,2]!=F[:,0])]; return V[ix],F
    E=.858; q_=[math.atan2(x,E) for x in(0,.17,.35,.535,.622)]; q_=q_+[math.pi/4]+[math.pi/2-x for x in q_[:0:-1]]; body=Net(); th=np.array([x+k*math.pi/2 for k in range(4) for x in q_]); N=len(th); turn=[Net(),Net(),Net()]; edge={}
    for s,(U,W,A) in enumerate(AXES):
        U,W,A=[np.array(q,float) for q in(U,W,A)]; at=lambda r,a,z: r*np.cos(a)*U+r*np.sin(a)*W+z*A; ring=lambda r,z,st=1: [at(r,a,z) for a in th[::st]]; wall=lambda st,sg: [sg*at(1,(a+b_)/2,0) for a,b_ in zip(th[::st],np.append(th[::st][1:],2*math.pi))]
        # the stone between the lens and the edges
        dirs=np.array([np.cos(a)*U+np.sin(a)*W for a in th]); q=np.array([max(abs(math.cos(a)),abs(math.sin(a))) for a in th]); C=fall(dirs*.774+A*.89,A); M=fall(dirs*((.774+E/q)/2)[:,None]+A*.90,A); S_=fall(dirs*(E/q)[:,None]+A*.90,A)
        body.strip(list(C),list(M),A); body.strip(list(M),list(S_),A)
        for k in range(N): edge[tuple(np.round(dirs[k]*E/q[k]+A*E,3))+(s,)]=S_[k]
        # the iron ring, the bowl, the bright eye
        a,b,c,d=ring(.765,.893),ring(.708,.893),ring(.700,.800),ring(.604,.738); body.strip(list(C),a,[x+A*.3 for x in wall(1,1)]); body.strip(a,b,A); body.strip(b,c,[x+A*.05 for x in wall(1,-1)]); body.strip(c,d,A); e=ring(.485,.686); body.strip(d,e,A); f=ring(.292,.664,2); n2=N//2
        for i in range(n2): j=(i+1)%n2; body.tri(e[2*i],e[2*i+1],f[i],A); body.tri(e[2*i+1],f[j],f[i],A); body.tri(e[2*i+1],e[(2*i+2)%N],f[j],A)
        h,l=ring(.262,.722,2),ring(.150,.752,2); body.strip(f,h,[x+A for x in wall(2,1)]); body.strip(h,l,A); [body.tri(l[i],l[(i+1)%n2],at(0,0,.776),A) for i in range(n2)]
        # the rings that turn
        T=turn[0 if s in(0,2) else 1 if s in(1,3) else 2]; SG=math.pi/4; w=.0290/.41; oq=[]; iq=[]
        for k in range(8):
            for r,a in((.397,-w),(.397,w),(.424,w),(.424,w+(SG-2*w)/3),(.424,w+(SG-2*w)*2/3),(.424,SG-w)): oq.append((r,k*SG+a)); iq.append((.304,k*SG+a))
        top=[at(r,a,.811) for r,a in oq]; low=[at(r,a,.742) for r,a in oq]; it=[at(r,a,.811) for r,a in iq]; il=[at(r,a,.742) for r,a in iq]; n=len(top); T.strip(it,top,A)
        def side(i):
            x=top[(i+1)%n]-top[i]; q=np.cross(x,A); return q
        T.strip(top,low,[side(i) for i in range(n)]); T.strip(it,il,[-at(1,oq[i][1]+.05,0) for i in range(n)])
        S3=2*math.pi/3
        def plate(r0,r1,z,mid,half,sg): aa=np.linspace(mid-half,mid+half,sg+1); T.strip([at(r0,a,z) for a in aa],[at(r1,a,z) for a in aa],A,False)
        for i in range(-2,3): # the same plates as in the shape: middle where (angle + .35 s) is a whole number of thirds
            for off,kind in((0,0),(math.pi/3,1)):
                mid=i*S3-.35*s-off
                if not -math.pi<mid<=math.pi: continue
                if kind==0: h_=.70+.13*math.sin(s*2.1+i*2.4); plate(.5075,.5745,.8150,mid,h_,8); [plate(.424,.508,.800,mid+x,.0105/.47,1) for x in(-.3,.3)]
                else: h_=.40+.14*math.sin(s*1.3+i*1.9); plate(.5895,.6505,.8370,mid,h_,6); plate(.5215,.5745,.8120,mid,h_*.72,5)
    # the edges between two sides, broken like the big ones, and the corners
    lines={}
    for key,p in edge.items():
        k=np.array(key[:3]); lines.setdefault(tuple(k),[]).append((key[3],p))
    pts={k:v for k,v in lines.items() if len(v)==2}; cor={k:v for k,v in lines.items() if len(v)==3}; mid={k:fall(np.array(k)*1.03,np.array([np.sign(q) if abs(abs(q)-E)<.002 else 0 for q in k]),.06,.14)[0] for k in lines}
    for a in range(3):
        u,v=(a+1)%3,(a+2)%3
        for x in(-1,1):
            for y in(-1,1):
                row=sorted([k for k in lines if abs(k[u]-x*E)<.002 and abs(k[v]-y*E)<.002],key=lambda k:k[a]); fu=[i for i,(_,_,n) in enumerate(AXES) if n[u]==x][0]; fv=[i for i,(_,_,n) in enumerate(AXES) if n[v]==y][0]; du=np.zeros(3); du[u]=x; dv=np.zeros(3); dv[v]=y; P=[dict(lines[k]) for k in row]; M_=[]
                for k in row:
                    o=du+dv; M_.append(fall(np.array(k)*np.where(np.arange(3)==a,1,1.03),o,.06,.14)[0])
                body.strip([q[fu] for q in P],M_,du*1.2+dv,False); body.strip(M_,[q[fv] for q in P],du+dv*1.2,False)
                for e_,k in((0,row[0]),(-1,row[-1])): body_c.setdefault(k,[]).append((M_[e_],P[e_][fu],P[e_][fv]))
    for k,L in body_c.items():
        n=np.sign(np.array(k)); c=fall(np.array(k)*1.02,n,.08,.16)[0]
        for e_,p,q in L: body.tri(c,e_,p,n); body.tri(c,e_,q,n)
    body_c.clear(); return [body.out()]+[x.out() for x in turn]
body_c={}
LOW=dict(sym=False,groups=['0','1','2','3'],hard=38,cage=.045,reach=.14,shade=.85,gain=1.25,cost=6.,ndev=.8,mir=dict(dark=.05,steel=.28))

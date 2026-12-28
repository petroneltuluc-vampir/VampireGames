# packh.py outdir storey <no> | real | comic
import sys,os,json,struct,io,zlib,pickle,numpy as np,math; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
OUT=sys.argv[1].rstrip('/')+'/'; D=S+'ho/d/'
LAY=['papA','papB','papC','papD','plast','ceil','socle','oil','tilew','parq','plank','cement','tilef','runner','rug','wood','fabric','button','metal','stone','brickh','doors','night','pics1','pics2','bits','bits2']
MATS=[l for l in LAY if l not in('night','pics1','pics2','bits','bits2')]; SHEETS=['pics1','pics2','bits','bits2']
def srgb(x): x=np.clip(x,0,1); return np.where(x<.0031308,x*12.92,1.055*x**(1/2.4)-.055)
def u8(x): return (np.clip(x,0,1)*255+.5).astype(np.uint8)
def half(a): h,w=a.shape[:2]; return a.reshape(h//2,2,w//2,2,-1).mean((1,3))
def webp(a,q,**k): b=io.BytesIO(); Image.fromarray(a).save(b,'WEBP',quality=q,method=5,**k); return b.getvalue()
def flat(a): b=io.BytesIO(); Image.fromarray(a).save(b,'WEBP',lossless=True,quality=70,method=4,exact=True); c=io.BytesIO(); Image.fromarray(a).save(c,'WEBP',quality=88,alpha_quality=72,method=4,exact=True); return min(b.getvalue(),c.getvalue(),key=len)
class File:
    def __init__(s): s.b=[]; s.pos=0
    def put(s,b): pad=(-s.pos)%4; s.b.append(b'\0'*pad+b); s.pos+=pad; r=[s.pos,len(b)]; s.pos+=len(b); return r
    def write(s,f,H): j=json.dumps(H,separators=(',',':'),ensure_ascii=False).encode(); j+=b' '*((-4-len(j))%4); open(f,'wb').write(struct.pack('<I',len(j))+j+b''.join(s.b)); return os.path.getsize(f)//1024
def deflate(d): z=zlib.compressobj(9,zlib.DEFLATED,-15,9); return z.compress(d)+z.flush()
def steps(v,nv):
    x=v.reshape(-1,v.size//nv if nv else 1).astype(np.int64); e=np.vstack([x[:1],np.diff(x,axis=0)]).T.ravel()
    if v.dtype.itemsize==1: return (e&255).astype(np.uint8).tobytes()
    e=((e+32768)&65535)-32768; z=((e<<1)^(e>>63))&65535; return np.concatenate([z&255,z>>8]).astype(np.uint8).tobytes()
LA,LB=-9.5,3.5 # light from 2^-9.5 to 2^3.5
def enc(E): return np.clip((np.log2(np.maximum(E,1e-6)+2**LA)-LA)/(LB-LA),0,1)
CALM=dict(parq=.22,plank=.25,brickh=.45,wood=.6,stone=.6,cement=.6)
def pictures(style):
    def job(n):
        z=np.load(S+f'ho/tex/{n}.npz'); big=n in SHEETS; f=(lambda x:x) if big else half; g=lambda k:f(z[k].astype(np.float32)[...,None])[...,0]
        if style=='comic':
            q=f(z['flat'].astype(np.float32)); k=CALM.get(n,1.)
            if k<1: m=np.exp(np.log(np.maximum(q,1e-4)).mean((0,1),keepdims=True)); q=m*(np.maximum(q,1e-4)/m)**k # quiet shades: whole planks and bricks must not jump between two steps of light
            a=np.concatenate([srgb(q),g('ink')[...,None]],2); return n,flat(u8(a)),None
        c=webp(u8(srgb(f(z['col'].astype(np.float32)))),84 if big else 82); q=lambda k,o=0,m=1.:u8((half(g(k)[...,None])[...,0])*m+o); nx,ny,gl,gw=q('nx',.502,.498),q('ny',.502,.498),q('gloss'),q('glow'); m=nx.shape[0]; G=np.zeros((2*m,2*m),np.uint8); G[:m,:m]=nx; G[:m,m:]=ny; G[m:,:m]=gl; G[m:,m:]=gw; return n,c,webp(np.stack([G]*3,-1),80)
    F=File(); H=dict(mats=[],sheets=[],size=512,big=1024)
    with ThreadPoolExecutor(3) as ex: R=list(ex.map(job,MATS+SHEETS))
    for n,c,a in R: H['mats' if n in MATS else 'sheets'].append([n,F.put(c)]+([F.put(a)] if a else []))
    # the things that move or can be taken (bag, key, crank, plan, gates, doors)
    Z=np.load(D+'props.npz'); H['props']={}; raw=[]; pos=0; lut=np.array([MATS.index(l) if l in MATS else SHEETS.index(l) if l in SHEETS else 0 for l in LAY]); sh=np.array([l in SHEETS for l in LAY])
    def put(b):
        nonlocal pos; raw.append(b); r=[pos,len(b)]; pos+=len(b); return r
    for n in [k[:-2] for k in Z.files if k.endswith('_P')]:
        P,N,U,C,M,T=[Z[f'{n}_{k}'] for k in 'PNUCMI']; g=[]
        for big in(0,1):
            t=T[sh[M[T[:,0],0]]==bool(big)]
            if not len(t): g.append(None); continue
            v,inv=np.unique(t.ravel(),return_inverse=True); g.append([len(v),len(inv)]+[put(steps(q,len(v))) for q in corner(P,N,U,C,M,v,lut)]+[put(steps(inv.astype(np.uint16),0))])
        H['props'][n]=g
    b=b''.join(raw); H['mesh']=F.put(deflate(b))+[len(b)]; print('things',H['mesh'][1]//1024,'KB')
    print(style,F.write(OUT+f'vampire-house-{style}.bin',H),'KB')
def corner(P,N,U,C,M,v,lut): # the numbers of the corners v, ready for the graphics chip
    aP=np.c_[np.round(P[v]*1600),lut[M[v,0]]+64*(M[v,1]&7)].astype(np.int16); aN=np.round(N[v]*127).astype(np.int8); aT=u8(np.c_[np.sqrt(np.clip(C[v,:3]/5.,0,1)),np.sqrt(np.clip(C[v,3]/8.,0,1))]); aU=np.round(U[v]*1024).clip(-32767,32767).astype(np.int16); return aP,aN,aT,aU
def seen(I): # which rooms can be seen from which: rays on the plan, walls stop them
    R=I['rooms']; W=np.array(I['walls']); names=I['names']; res={n:{n} for n in names}; q=.10; X0,Z0=-20,-11; nx,nz=int(40/q),int(22/q); G=np.zeros((nz,nx),bool); L=np.full((nz,nx),-1,int)
    for a in W: G[int((a[1]-Z0)/q):int(math.ceil((a[3]-Z0)/q)),int((a[0]-X0)/q):int(math.ceil((a[2]-X0)/q))]=1
    for i,n in enumerate(names): r=R[n]; L[int((r['z0']-Z0)/q):int(math.ceil((r['z1']-Z0)/q)),int((r['x0']-X0)/q):int(math.ceil((r['x1']-X0)/q))]=i
    r_=np.random.default_rng(1)
    for i,n in enumerate(names):
        r=R[n]; m=420; x=r_.uniform(r['x0']+.1,r['x1']-.1,m); z=r_.uniform(r['z0']+.1,r['z1']-.1,m)
        for t in np.linspace(0,2*math.pi,241)[:-1]:
            px,pz=x.copy(),z.copy(); go=np.ones(m,bool); c,s=math.cos(t)*q*.9,math.sin(t)*q*.9
            for k in range(460):
                px[go]+=c; pz[go]+=s; ix=((px-X0)/q).astype(int); iz=((pz-Z0)/q).astype(int); bad=(ix<0)|(iz<0)|(ix>=nx)|(iz>=nz); go&=~bad
                if not go.any(): break
                j=np.nonzero(go)[0]; h=G[iz[j],ix[j]]; go[j[h]]=0; j=j[~h]; l=np.unique(L[iz[j],ix[j]]); res[n]|={names[v] for v in l if v>=0}
    return {n:sorted(names.index(v) for v in res[n]) for n in names}
def albedo(): # mean colour of every material (kept, because reading the pictures takes a while)
    f=D+'alb.npz'
    if not os.path.exists(f): np.savez(f,**{n:np.load(S+f'ho/tex/{n}.npz')['col'].astype(np.float32).mean((0,1)) for n in MATS})
    z=np.load(f); return np.array([z[n] if n in z.files else (.16,.13,.10) for n in LAY],np.float32)
def bright(P,C,M,L,T,l,k): # how bright every room looks: light times colour, weighted by the area
    A=np.linalg.norm(np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]),axis=1); al=albedo()[M[T[:,0],0]]*C[T[:,0],:3]; lu=np.array([.25,.6,.15],np.float32); s=0; h=l.shape[0]
    for w in((1/3,1/3,1/3),(.6,.2,.2),(.2,.6,.2),(.2,.2,.6)): q=np.clip(np.einsum('j,ijk->ik',np.array(w),L[T])*h,0,h-1).astype(int); s=s+np.log(((l[q[:,1],q[:,0]]*al)@lu)+2e-4)/4
    f=C[T[:,0],3]<=0; return [float(np.exp((s*A*(f&(M[T[:,0],2]==i))).sum()/(A*(f&(M[T[:,0],2]==i))).sum())) for i in range(k)]
def storey(no):
    Z=np.load(D+f'h{no}.npz'); I=pickle.load(open(D+f'h{no}.pkl','rb')); P,N,U,C,M,L,T=Z['P'],Z['N'],Z['U'],Z['C'],Z['M'],Z['L'],Z['I']; F=File(); H=dict(no=no,rooms=[],m=1600,la=LA,lb=LB); raw=[]; pos=0; tot=0
    lut=np.array([MATS.index(l) if l in MATS else SHEETS.index(l) if l in SHEETS else 0 for l in LAY]); sh=np.array([l in SHEETS for l in LAY]); D_=[]
    def put(b):
        nonlocal pos; raw.append(b); r=[pos,len(b)]; pos+=len(b); return r
    for ri,n in enumerate(I['names']):
        r=I['rooms'][n]; o=dict(n=n,x0=r['x0'],x1=r['x1'],z0=r['z0'],z1=r['z1'],h=r['h'],f=I['floors'][n],g=[])
        for big in(0,1):
            f=(M[T[:,0],2]==ri)&(sh[M[T[:,0],0]]==bool(big)); t=T[f]
            if not len(t): o['g'].append(None); continue
            # vertices in the order in which the triangles use them (packs better, and the graphics chip likes it)
            u,first,inv=np.unique(t.ravel(),return_index=True,return_inverse=True); order=np.argsort(first); rank=np.empty_like(order); rank[order]=np.arange(len(order)); v=u[order]; idx=rank[inv]; assert len(v)<65536,(n,len(v))
            aP=np.c_[np.round(P[v]*1600),lut[M[v,0]]+64*(M[v,1]&7)].astype(np.int16); aN=np.c_[np.round(N[v]*127)].astype(np.int8); tint=np.sqrt(np.clip(C[v,:3]/5.,0,1)); gl=np.sqrt(np.clip(C[v,3]/8.,0,1)); aT=u8(np.c_[tint,gl]); aU=np.round(U[v]*1024).clip(-32767,32767).astype(np.int16); aL=np.round(L[v]*65535).clip(0,65535).astype(np.uint16)
            o['g'].append([len(v),len(idx)]+[put(steps(q,len(v))) for q in(aP,aN,aT,aU,aL)]+[put(steps(idx.astype(np.uint16),0))]); tot+=len(idx)//3
        H['rooms'].append(o)
    vis=seen(I); H['vis']=[vis[n] for n in I['names']]; R3=lambda x:round(float(x),3)
    H['walls']=[[R3(q) for q in w] for w in I['walls']]; H['solid']=[[1]+[R3(q) for q in b[1:6]]+[I['names'].index(b[6])] if b[0]=='b' else [0]+[R3(q) for q in b[1:5]]+[I['names'].index(b[5])] for b in I['solid']]
    H['flames']=[[R3(q) for q in f[:4]]+[I['names'].index(f[4])] for f in I['flames']]; H['lights']=[[*[R3(q) for q in l['p']],*[R3(q) for q in l['c']],R3(l['w']),I['names'].index(l['room']),1 if l.get('tv') else 0] for l in I['lights']]
    H['wins']=[[0 if w['ax']=='x' else 1,R3(w['u0']),R3(w['u1']),R3(w['y0']),R3(w['y1']),R3(w['p']),w['out'],I['names'].index(w['room'])] for w in I['wins']]; H['moon']=[R3(q) for q in I['moon']]
    H['doors']=[[I['names'].index(d['a']),I['names'].index(d['b']) if d['b'] else -1,d['ax'],R3(d['at']),R3(d['p0']),R3(d['p1']),R3(d['w']),R3(d['h']),R3(d['y0']),d['kind'],d.get('gate',0)] for d in I['opens'] if d['b']]
    js=lambda q:R3(q) if isinstance(q,(float,np.floating)) else {k:js(v) for k,v in q.items()} if isinstance(q,dict) else [js(v) for v in q] if isinstance(q,(list,tuple)) else int(q) if isinstance(q,np.integer) else q
    H['items']=js(I['items']); b=b''.join(raw); H['mesh']=F.put(deflate(b))+[len(b)]
    l=np.load(D+f'ld{no}.npy').astype(np.float32); B=bright(P,C,M,L,T,l,len(I['names'])); [o.update(b=round(b,5)) for o,b in zip(H['rooms'],B)]; print({n:round(b*1000,1) for n,b in zip(I['names'],B)}); e=enc(l); H['lm']=F.put(webp(u8(e+(np.random.default_rng(1).random(e.shape)-.5)/255*.9),90)); H['lms']=l.shape[0]
    # light for people: colour (log) and from where it comes; points inside walls and tall furniture take the nearest free one
    q=np.load(D+f'pl{no}.npz'); E={k:q[k] for k in('up','down','px','nx','pz','nz')}; s=float(q['q']); hh,ww=E['up'].shape[:2]; X=q['x0']+(np.arange(ww)+.5)*s; Z_=q['z0']+(np.arange(hh)+.5)*s; bad=np.ones((hh,ww),bool)
    for r in I['rooms'].values(): bad[np.ix_((Z_>r['z0'])&(Z_<r['z1']),(X>r['x0'])&(X<r['x1']))]=0
    for d in I['opens']:
        if d['b']: a,b=sorted((d['p0'],d['p1'])); u,v=d['at']-d['w']/2,d['at']+d['w']/2; bad[np.ix_((Z_>u)&(Z_<v),(X>a-.2)&(X<b+.2))if d['ax']=='x' else np.ix_((Z_>a-.2)&(Z_<b+.2),(X>u)&(X<v))]=0
    for b in I['solid']:
        if b[0]=='b' and b[5]>1.1: bad[np.ix_((Z_>b[2]-.02)&(Z_<b[4]+.02),(X>b[1]-.02)&(X<b[3]+.02))]=1
        elif b[0]=='r' and b[4]>1.1: bad|=((X[None]-b[1])**2+(Z_[:,None]-b[2])**2)<b[3]**2
    from scipy.ndimage import distance_transform_edt,gaussian_filter
    _,(iy,ix)=distance_transform_edt(bad,return_indices=True); w=(~bad).astype(np.float32); sm=lambda a:gaussian_filter(a*w[...,None],(.7,.7,0))/np.maximum(gaussian_filter(w,.7),1e-3)[...,None]
    E={k:sm(v)[iy,ix] for k,v in E.items()}; avg=sum(E.values())/6; lu=lambda a:a@np.array([.3,.5,.2],np.float32); g=np.stack([(lu(E[a])-lu(E[b]))/(lu(E[a])+lu(E[b])+1e-5) for a,b in(('px','nx'),('up','down'),('pz','nz'))],2)
    H['pl']=dict(w=ww,h=hh,x0=R3(q['x0']),z0=R3(q['z0']),q=s,c=F.put(deflate(u8(enc(avg)).tobytes())),d=F.put(deflate(u8(g*.5+.5).tobytes())))
    if os.path.exists(D+f'env{no}.npz'): v=np.load(D+f'env{no}.npz')['a']; H['env']=F.put(webp(u8(enc(v)),86)); H['envn']=[v.shape[1]//v.shape[0],v.shape[0]]
    print(no,'triangles',tot,'shapes',H['mesh'][1]//1024,'KB light',H['lm'][1]//1024,'KB sees',[len(v) for v in H['vis']],'all',F.write(OUT+f'vampire-house-{no}.bin',H),'KB')
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    if sys.argv[2]=='storey': [storey(int(n)) for n in sys.argv[3:]]
    else: pictures(sys.argv[2])

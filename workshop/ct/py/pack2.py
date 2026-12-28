# pack2.py outdir [quality] [real|comic]: vampire-city.bin (shapes) and vampire-city-<style>.bin (pictures)
import sys,os,json,struct,io; from post import *; import layers; from PIL import Image
OUTD=sys.argv[1]+'/'; QC=int(sys.argv[2]) if len(sys.argv)>2 else 82; STYLE=sys.argv[3] if len(sys.argv)>3 else 'real'; C=S+'pics/'; os.makedirs(C,exist_ok=True); SZ=512
OPT={'shutter':dict(tile=False),'white':dict(moss=0,streak=0),'rust':dict(moss=0,streak=0),'concrete':dict(moss=0,streak=0)}
for n in ('road0','road1','road2','walk0','walk1','cobble','grass','dirt','roof','slate','wood','stone','stoneD'): OPT[n]=dict(moss=0 if n not in('stone','stoneD','roof') else .25,streak=0,soot=.45)
for n in ('shop','shopB','shopC','shopD','shoplit','door0','door1','door2','grate','acbox','ebox','vent'): OPT[n]=dict(tile=False,streak=.65,moss=.25)
GAIN={}
def newer(a,b): return not os.path.exists(a) or os.path.getmtime(a)<max(os.path.getmtime(b),os.path.getmtime(S+'py/post.py'))
def one(n,w,h):
    f=C+f'{n}-{w}x{h}.npz'; src=S+'cells/'+n+'.npz'
    if newer(f,src): a,N,g,gl,z=cellpic(n,seed=sum(map(ord,n)),gain=GAIN.get(n,1.),**OPT.get(n,{})); A,X=pics(a,N,g,gl,w,h); np.savez(f,A=A,X=X)
    d=np.load(f); return d['A'],d['X']
def layer(items):
    A=np.zeros((SZ,SZ,3),np.uint8); X=np.zeros((SZ//2,SZ//2,4),np.uint8); X[...]=[128,128,40,0]; have=np.zeros((SZ,SZ),bool)
    for n,(x0,y0,x1,y1) in items:
        a,x=one(n,x1-x0,y1-y0); A[y0:y1,x0:x1]=a; have[y0:y1,x0:x1]=1; x=cv2.resize(x,((x1+1)//2-x0//2,(y1+1)//2-y0//2),interpolation=cv2.INTER_AREA); X[y0//2:(y1+1)//2,x0//2:(x1+1)//2]=x
    if not have.all(): # the gaps take the colour of the nearest picture
        _,lab=cv2.distanceTransformWithLabels((~have).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.nonzero(have); lut=np.zeros(lab.max()+1,np.int64); lut[lab[ys,xs]]=ys*SZ+xs; A=A.reshape(-1,3)[lut[lab]].reshape(SZ,SZ,3)
    return A,X
def rooms(names): # one furnished room, or four on one picture
    A=np.zeros((SZ,SZ,3),np.uint8); X=np.zeros((SZ//2,SZ//2,4),np.uint8); X[...]=[128,128,0,255]; k=1 if len(names)==1 else 2; w=SZ//k
    for i,n in enumerate(names): a=np.load(S+'rooms/'+n+'.npy').astype(np.float32); A[(i//k)*w:(i//k+1)*w,(i%k)*w:(i%k+1)*w]=(srgb(down(a,w,w))*255+.5).astype(np.uint8)
    return A,X
def drawn(n,items): # comic: flat colours and the distance to the next ink line in the fourth channel; glass and light in the second picture
    A=np.zeros((SZ,SZ,4),np.uint8); h=SZ//2; M=np.zeros((h,h),np.uint8); have=np.zeros((SZ,SZ),bool)
    if not isinstance(items,list) or isinstance(items[0],str): items=[(n,(0,0,SZ,SZ))]; f=S+f'cx/{n}.npz'; f=f if os.path.exists(f) else S+f'cx/{n}-{SZ}x{SZ}.npz'; d=np.load(f); A[:]=d['A']; M[:]=255 if n in('canvas','bark','posters') else d['M']; return A,M
    for m,(x0,y0,x1,y1) in items: d=np.load(S+f'cx/{m}-{x1-x0}x{y1-y0}.npz'); A[y0:y1,x0:x1]=d['A']; have[y0:y1,x0:x1]=1; w,k=(x1+1)//2-x0//2,(y1+1)//2-y0//2; M[y0//2:y0//2+k,x0//2:x0//2+w]=cv2.resize(d['M'],(w,k),interpolation=cv2.INTER_LINEAR)
    if not have.all(): _,(iy,ix)=nearest(~have,return_indices=True); A=A[iy,ix]
    if n not in layers.WINDOWS and not n.startswith('doors'): M[:]=255 # these glow where the shape says so
    return A,M
from scipy.ndimage import distance_transform_edt as nearest
def flat(a): b=io.BytesIO(); Image.fromarray(a).save(b,'WEBP',lossless=True,quality=70,method=4,exact=True); c=io.BytesIO(); Image.fromarray(a).save(c,'WEBP',quality=88,alpha_quality=70,method=4,exact=True); return min(b.getvalue(),c.getvalue(),key=len)
def webp(a,q,**k): b=io.BytesIO(); Image.fromarray(a).save(b,'WEBP',quality=q,method=4,**k); return b.getvalue()
class File:
    def __init__(s): s.b=[]; s.pos=0
    def put(s,b): pad=(-s.pos)%4; s.b.append(b'\0'*pad+b); s.pos+=pad; r=[s.pos,len(b)]; s.pos+=len(b); return r
    def write(s,f,H,small=False):
        import zlib; j=json.dumps(H,separators=(',',':')).encode(); j+=b' '*((-4-len(j))%4); d=struct.pack('<I',len(j))+j+b''.join(s.b)
        if small: z=zlib.compressobj(9,zlib.DEFLATED,-15,9); d=struct.pack('<I',len(d))+z.compress(d)+z.flush()
        open(f,'wb').write(d); return os.path.getsize(f)//1024
def steps(v,nv): # columns of differences, low and high bytes apart: packs three times smaller (undone by undo() in the game)
    x=v.reshape(-1,v.size//nv if nv else 1).astype(np.int64); e=np.vstack([x[:1],np.diff(x,axis=0)]).T.ravel()
    if v.dtype.itemsize==1: return (e&255).astype(np.uint8).tobytes()
    e=((e+32768)&65535)-32768; z=((e<<1)^(e>>63))&65535; return np.concatenate([z&255,z>>8]).astype(np.uint8).tobytes()
def pictures():
    from concurrent.futures import ThreadPoolExecutor
    ALL=layers.L+layers.EXTRA; nw=layers.NWIN
    def job(q):
        i,(n,items)=q
        if STYLE!='real': A,M=drawn(n,items); g=np.zeros((SZ,SZ),np.uint8); h=SZ//2; g[:h]=128; g[h:,h:]=M; return n,flat(A),webp(np.stack([g]*3,-1),80)
        if isinstance(items,str): d=np.load(items); A,X=d['A'],d['X'].copy(); plain=n in('canvas','bark','posters')
        elif isinstance(items[0],str): A,X=rooms(items); plain=False
        else: A,X=layer(items); plain=i>=nw
        if n=='wood': q=lin(A/255.).astype(np.float32); l=(q@np.array([.3,.55,.15],np.float32))[...,None]; A=(srgb(np.clip((q*.55+l*np.array([1.12,.98,.80],np.float32)*.45)*5.2,0,1))*255+.5).astype(np.uint8) # old grey-brown boards
        if n=='canvas': X=X.copy(); X[...,:2]=np.round(128+(X[...,:2].astype(np.float32)-128)*.35).astype(np.uint8)
        if plain: X[...,3]=255 # where the picture glows (if the shape says so)
        g=np.zeros((SZ,SZ),np.uint8); h=SZ//2; g[:h,:h]=X[...,0]; g[:h,h:]=X[...,1]; g[h:,:h]=X[...,2]; g[h:,h:]=X[...,3]; return n,webp(A,QC),webp(np.stack([g]*3,-1),QC-4)
    F=File(); H=dict(layers=[],cuts=[])
    with ThreadPoolExecutor(3) as ex: R=list(ex.map(job,enumerate(ALL)))
    for n,c,a in R: H['layers'].append([n,F.put(c),F.put(a)])
    cu=0
    def cut(d,n): # a tuft of grass stands on a round spot, not on a straight line
        A=np.load(S+d+n+'.npy').copy()
        if n=='weeds': N=A.shape[0]; x=(np.arange(N)+.5)/N*2-1; t=np.random.RandomState(3).rand(65); base=N*(.018+.155*np.abs(x)**2.2+.030*np.interp(np.arange(N),np.linspace(0,N,65),t)); k=np.clip((N-1-np.arange(N))[:,None]-base[None],-1,1)*.5+.5; A[...,3]=(A[...,3]*k).astype(A.dtype)
        return A
    for n in layers.CUTS: b=webp(cut('cut/',n),QC,exact=False,alpha_quality=70) if STYLE=='real' else flat(cut('cutc/',n)); cu+=len(b); H['cuts'].append([n,F.put(b)])
    from PIL import Image as Im; l=0
    for k,q,key in(('c',QC-4,'t_cars'),('n',86,'n_cars')):
        if k=='n' and STYLE!='real': continue
        o=io.BytesIO(); Im.open(S+f'car/low/cars-{STYLE}-{k}.png').save(o,'WEBP',quality=q,method=5,exact=True,alpha_quality=70 if k=='c' else 80); H[key]=F.put(o.getvalue()); l+=len(o.getvalue())
    print('layers',len(R),'colour',sum(len(r[1]) for r in R)//1024,'KB relief',sum(len(r[2]) for r in R)//1024,'KB cut-outs',cu//1024,'KB cars',l//1024,'KB all',F.write(OUTD+f'vampire-city-{STYLE}.bin',H),'KB')
def shapes():
    ALL=layers.L+layers.EXTRA; names=[n for n,_ in ALL]; where={}; F=File(); H=dict(layers=names,nwin=layers.NWIN,rooms=12,cuts=layers.CUTS,parts={}); gt=0
    for i,(n,items) in enumerate(ALL):
        if isinstance(items,list) and not isinstance(items[0],str):
            for m,r in items: where[m]=(i,r)
    def lod(P,N,U,A,I,C=None,Sx=None,m=2000):
        nonlocal gt
        q=[np.round(P*m).astype(np.int16),np.round(N*127).astype(np.int8),(np.round(U*8191/4)*4).clip(0,65532).astype(np.uint16),A.astype(np.uint8),I.astype(np.uint16)]+([np.round(C*255).clip(0,255).astype(np.uint8),Sx.astype(np.uint8)] if C is not None else []); assert len(P)<65536; gt+=sum(v.nbytes for v in q); return [len(P),len(I)]+[F.put(steps(v,0 if k==4 else len(P))) for k,v in enumerate(q)]
    for f in sorted(os.listdir(S+'low')):
        n=f[:-4]
        if n not in where: print('no picture for',n); continue
        d=np.load(S+'low/'+f); i,(x0,y0,x1,y1)=where[n]; o=dict(l=i,s=[float(v) for v in d['size']],r=[x0/SZ,y0/SZ,x1/SZ,y1/SZ])
        for k in 'nf': uv=d[k+'UV']; o[k]=lod(d[k+'P'],d[k+'N'],np.clip(np.c_[(x0+uv[:,0]*(x1-x0))/SZ,(y1-uv[:,1]*(y1-y0))/SZ],0,1),np.c_[np.round(d[k+'A']*255),d[k+'F']*255],d[k+'I'])
        H['parts'][n]=o
    for n,(i,r) in where.items():
        if n not in H['parts']: H['parts'][n]=dict(l=i,r=[v/SZ for v in r])
    from propkit import LAYN; LN=LAYN+([] if 'altar' in LAYN else ['altar']); lut=np.array([names.index(n) for n in LN])
    for f in sorted(os.listdir(S+'prop')):
        n=f[:-4]; d=np.load(S+'prop/'+f); m=min(2000,int(32700/float(d['ext']))); o=dict(s=[0,float(d['size'][1])],m=m); o.update({'mid':float(d['mid'])} if d['mid'] else {})
        for k in 'nf':
            if k+'P' in d.files: U=d[k+'U']; o[k]=lod(d[k+'P'],d[k+'N'],np.c_[U[:,0],8-U[:,1]],np.c_[np.round(d[k+'A']*255),(d[k+'S'][:,1]&1)*255],d[k+'I'],d[k+'C'],np.c_[lut[d[k+'S'][:,0]],d[k+'S'][:,1]],m)
        H['parts'][n]=o
    G=json.load(open(S+'car/low/game.json')); Z=np.load(S+'car/low/game.npz')
    for n,c in G.items():
        if n!='sheet': c['lod']=[[*q]+[F.put(steps(Z[f'{n}{k}{a}'],0 if a=='I' else q[0])) for a in 'PNUI'] for k,q in enumerate(c['lod'])]
    H['cars']=G
    print('parts',len(H['parts']),'shapes',gt//1024,'KB all',F.write(OUTD+'vampire-city.bin',H,True),'KB')
if __name__=='__main__': (shapes() if 'pictures' not in sys.argv else 0); (pictures() if 'shapes' not in sys.argv else 0)

# packk.py model size out-prefix : <prefix>.bin and <prefix>-comic.bin for the game (same build as vampire-machines.bin)
import sys,io,json,importlib; from pk import *; import paint; from PIL import Image
mod,SZ,OUT=sys.argv[1],int(sys.argv[2]),sys.argv[3]; m=importlib.import_module(mod); s=getattr(m,mod)(); print('points per metre %.0f'%s.layout(SZ)); f=S+'n11/d/%s-light.npz'%mod; Lt=np.load(f) if os.path.exists(f) else None
if Lt is not None and Lt['sky'].shape[0]!=SZ:
    import cv2; Lt={k:cv2.resize(Lt[k].astype(np.float32),(SZ,SZ),interpolation=cv2.INTER_LINEAR) for k in('sky','lamp')}
real,com=paint.paint(s,Lt); Q=float(sys.argv[4]) if len(sys.argv)>4 else 6000.
G=[]
for grp in sorted({p['grp'] for p in s.P}):
    P=[];N=[];U=[];I=[];J=[]; b=0
    for p in s.P:
        if p['grp']!=grp: continue
        X,n,u,v=s.grid(p,p['n']); nu,nv=p['n']; k=X.shape[0]*X.shape[1]; P.append(X.reshape(-1,3)); N.append(n.reshape(-1,3)); U.append(s.uv(p,u,v).reshape(-1,2))
        def tri(ii,jj): o=[]; [o.extend([(a*(nu+1)+c,a*(nu+1)+d,e*(nu+1)+d),(a*(nu+1)+c,e*(nu+1)+d,e*(nu+1)+c)]) for a,e in zip(jj,jj[1:]) for c,d in zip(ii,ii[1:])]; return np.array(o)+b
        t=tri(range(nu+1),range(nv+1)); ar=np.linalg.norm(np.cross(P[-1][t[:,1]-b]-P[-1][t[:,0]-b],P[-1][t[:,2]-b]-P[-1][t[:,0]-b]),axis=1); I.append(t[ar>1e-9])
        if p['F']: fu,fv=p['F']; t=tri(np.unique(np.round(np.linspace(0,nu,min(fu,nu)+1)).astype(int)),np.unique(np.round(np.linspace(0,nv,min(fv,nv)+1)).astype(int))); ar=np.linalg.norm(np.cross(P[-1][t[:,1]-b]-P[-1][t[:,0]-b],P[-1][t[:,2]-b]-P[-1][t[:,0]-b]),axis=1); J.append(t[ar>1e-9])
        b+=k
    G.append([grp,np.concatenate(P),np.concatenate(N),np.concatenate(U),np.concatenate(I),np.concatenate(J) if J else np.zeros((0,3),int)])
def pack(pic,name,q):
    blob=bytearray()
    def put(a):
        while len(blob)%4: blob.append(0)
        o=len(blob); y=a.tobytes() if hasattr(a,'tobytes') else a; blob.extend(y); return [o,int(a.size if hasattr(a,'size') else len(a))]
    J=[]
    for grp,P,N,U,I,F in G:
        assert np.abs(P*Q).max()<32767 and len(P)<65536; J.append(dict(p=put(np.round(P*Q).astype(np.int16)),n=put(np.round(N*126).astype(np.int8)),u=put(np.round(np.clip(U,0,1)*65535).astype(np.uint16)),i=put(I.astype(np.uint16).ravel()),j=put(F.astype(np.uint16).ravel()),c=[[9,0,1,0]],**({'l':grp} if grp else {})))
    f=io.BytesIO(); Image.fromarray(pic,'RGBA').save(f,'WEBP',quality=q,alpha_quality=70,method=6,exact=True); H={mod:dict(q=Q,g=J,tex=put(f.getvalue()))}; j=json.dumps(H,separators=(',',':')).encode(); j+=b' '*(-(4+len(j))%4); open(name,'wb').write(np.uint32(len(j)).tobytes()+j+bytes(blob)); print(name,(4+len(j)+len(blob))//1000,'KB, picture',f.tell()//1000,'KB', 'triangles',sum(len(g[4]) for g in G),'far',sum(len(g[5]) for g in G),'points',sum(len(g[1]) for g in G))
pack(real,OUT+'.bin',82); pack(com,OUT+'-comic.bin',84)
Image.fromarray(real[...,:3]).save(S+'n11/d/%s-real.png'%mod); Image.fromarray(com[...,:3]).save(S+'n11/d/%s-comic.png'%mod); Image.fromarray(real[...,3]).save(S+'n11/d/%s-lamp.png'%mod)

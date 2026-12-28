# packs.py out-prefix size module... : several models in one file (each with its own picture), <prefix>.bin and <prefix>-comic.bin
import sys,io,json,importlib; from pk import *; import paint; from PIL import Image
OUT,SZ=sys.argv[1],int(sys.argv[2]); MODS=sys.argv[3:]; Q=20000.; A=[]
for mod in MODS:
    m=importlib.import_module(mod); s=getattr(m,mod)(); print(mod,'points per metre %.0f'%s.layout(SZ)); f=S+'n11/d/%s-light.npz'%mod; Lt=np.load(f) if os.path.exists(f) else None
    if Lt is not None and Lt['sky'].shape[0]!=SZ:
        import cv2; Lt={k:cv2.resize(Lt[k].astype(np.float32),(SZ,SZ),interpolation=cv2.INTER_LINEAR) for k in('sky','lamp')}
    real,com=paint.paint(s,Lt); P=[];N=[];U=[];I=[];J=[]; b=0
    for p in s.P:
        X,n,u,v=s.grid(p,p['n']); nu,nv=p['n']; k=X.shape[0]*X.shape[1]; P.append(X.reshape(-1,3)); N.append(n.reshape(-1,3)); U.append(s.uv(p,u,v).reshape(-1,2))
        def tri(ii,jj): o=[]; [o.extend([(a*(nu+1)+c,a*(nu+1)+d,e*(nu+1)+d),(a*(nu+1)+c,e*(nu+1)+d,e*(nu+1)+c)]) for a,e in zip(jj,jj[1:]) for c,d in zip(ii,ii[1:])]; return np.array(o)+b
        ok=lambda t:np.linalg.norm(np.cross(P[-1][t[:,1]-b]-P[-1][t[:,0]-b],P[-1][t[:,2]-b]-P[-1][t[:,0]-b]),axis=1)>1e-9
        t=tri(range(nu+1),range(nv+1)); I.append(t[ok(t)])
        if p['F']: fu,fv=p['F']; t=tri(np.unique(np.round(np.linspace(0,nu,min(fu,nu)+1)).astype(int)),np.unique(np.round(np.linspace(0,nv,min(fv,nv)+1)).astype(int))); J.append(t[ok(t)])
        b+=k
    A.append([mod,[np.concatenate(a) for a in(P,N,U,I,J)],real,com])
    Image.fromarray(real[...,:3]).save(S+'n11/d/%s-real.png'%mod); Image.fromarray(com[...,:3]).save(S+'n11/d/%s-comic.png'%mod)
for j,name in((2,OUT+'.bin'),(3,OUT+'-comic.bin')):
    blob=bytearray(); H={}
    def put(a):
        while len(blob)%4: blob.append(0)
        o=len(blob); y=a.tobytes() if hasattr(a,'tobytes') else a; blob.extend(y); return [o,int(a.size if hasattr(a,'size') else len(a))]
    for a in A:
        P,N,U,I,F=a[1]; assert np.abs(P*Q).max()<32767 and len(P)<65536; g=dict(p=put(np.round(P*Q).astype(np.int16)),n=put(np.round(N*126).astype(np.int8)),u=put(np.round(np.clip(U,0,1)*65535).astype(np.uint16)),i=put(I.astype(np.uint16).ravel()),j=put(F.astype(np.uint16).ravel()),c=[[9,0,1,0]]); f=io.BytesIO(); Image.fromarray(a[j],'RGBA').save(f,'WEBP',quality=82,alpha_quality=70,method=6,exact=True); H[a[0]]=dict(q=Q,g=[g],tex=put(f.getvalue())); print(a[0],'triangles',len(I),'far',len(F),'points',len(P),'picture',f.tell()//1000,'KB')
    t=json.dumps(H,separators=(',',':')).encode(); t+=b' '*(-(4+len(t))%4); open(name,'wb').write(np.uint32(len(t)).tobytes()+t+bytes(blob)); print(name,(4+len(t)+len(blob))//1000,'KB')

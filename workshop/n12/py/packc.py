# the crown for the game: like packs.py, but the fourth channel is the shine of every part (above .9 a glowing stone)
import sys,io,json; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n11/py')
from pk import *; import paint,crown; from PIL import Image
OUT,SZ=sys.argv[1],int(sys.argv[2]); Q=80000.; s=crown.crown(); print('points per metre %.0f'%s.layout(SZ)); Lt=np.load(S+'n11/d/crown-light.npz'); real,com=paint.paint(s,Lt)
from scipy.ndimage import distance_transform_edt
al=np.zeros((SZ,SZ),np.float32); done=np.zeros((SZ,SZ),bool)
for p in s.P: x,y,w,h=p['r']; al[y:y+h,x:x+w]=p['gl']; done[y:y+h,x:x+w]=True
j=distance_transform_edt(~done,return_distances=False,return_indices=True); al=al[j[0],j[1]]; P=[];N=[];U=[];I=[]; b=0
for q in(real,com): q[...,3]=(al*255+.5).astype(np.uint8)
for p in s.P:
    X,n,u,v=s.grid(p,p['n']); nu,nv=p['n']; k=X.shape[0]*X.shape[1]; P.append(X.reshape(-1,3)); N.append(n.reshape(-1,3)); U.append(s.uv(p,u,v).reshape(-1,2)); i=np.arange(nv)[:,None]*(nu+1)+np.arange(nu)[None]+b; t=np.concatenate([np.stack([i,i+1,i+nu+2],-1).reshape(-1,3),np.stack([i,i+nu+2,i+nu+1],-1).reshape(-1,3)]); f=np.linalg.norm(np.cross(P[-1][t[:,1]-b]-P[-1][t[:,0]-b],P[-1][t[:,2]-b]-P[-1][t[:,0]-b]),axis=1)>1e-10; I.append(t[f]); b+=k
P,N,U,I=[np.concatenate(a) for a in(P,N,U,I)]; assert np.abs(P*Q).max()<32767
for im,name in((real,OUT+'.bin'),(com,OUT+'-comic.bin')):
    blob=bytearray()
    def put(a):
        while len(blob)%4: blob.append(0)
        o=len(blob); y=a.tobytes() if hasattr(a,'tobytes') else a; blob.extend(y); return [o,int(a.size if hasattr(a,'size') else len(a))]
    g=dict(p=put(np.round(P*Q).astype(np.int16)),n=put(np.round(N*126).astype(np.int8)),u=put(np.round(np.clip(U,0,1)*65535).astype(np.uint16)),i=put(I.astype(np.uint16).ravel()),c=[[16,0,1,0]]); f=io.BytesIO(); Image.fromarray(im,'RGBA').save(f,'WEBP',quality=86,alpha_quality=80,method=6,exact=True); H={'crown':dict(q=Q,g=[g],tex=put(f.getvalue()))}; t=json.dumps(H,separators=(',',':')).encode(); t+=b' '*(-(4+len(t))%4); open(name,'wb').write(np.uint32(len(t)).tobytes()+t+bytes(blob)); print(name,(4+len(t)+len(blob))//1000,'KB, triangles',len(I)); Image.fromarray(im[...,:3]).save(name[:-4]+'.png')

# the machines and the bat in one file for the game: packm.py OUT.bin
import sys,json,io; import numpy as np, meshoptimizer as mo; from PIL import Image
B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/hv/m/'; S=dict(dog=dict(res=1024),watch=dict(res=1024),drone=dict(res=1024),bat=dict(res=512))
LEG=[(11,1,0),(10,-1,0),(13,1,-.66),(12,-1,-.66)]
CP=dict(dog={'0':[(14,1,0),(14,-1,0)],'1':[(15,1,0),(15,-1,0)],'2':LEG,'3':LEG},drone={'0':[(16,1,0),(16,-1,0)],'1':[(20,-1,-.72),(21,1,-.72),(22,-1,0),(23,1,0)]},bat={'0':[(16,1,0),(16,-1,0)],'1':[(8,1,0),(7,-1,0)]}); CP['watch']=CP['dog']
Q=12000.; blob=b''; J={}
def put(a):
    global blob
    if len(blob)%4: blob+=b'\0'*(4-len(blob)%4)
    o=len(blob); blob+=a.tobytes() if hasattr(a,'tobytes') else a; return [o,int(a.size if hasattr(a,'size') else len(a))]
def far(V,F,c,N,share,err=.05):
    "a rougher set of triangles on the same points, for things far away: V points of the picture corners, F triangles, c/N corner and normal of every point in the file"
    V=np.ascontiguousarray(V,np.float32); I=np.ascontiguousarray(F.ravel(),np.uint32); best=I
    for opt in (0,32):
        d=np.zeros_like(I); n=mo.simplify(d,I,V,target_index_count=int(len(I)*share)//3*3,target_error=err,options=opt); print('   ',opt,len(I)//3,'->',n//3)
        if n<len(best)*.9: best=d[:n].copy()
        if len(best)<len(I)*(share+.12): break
    T=best.reshape(-1,3).astype(int); n=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); by={}
    for k,q in enumerate(c): by.setdefault(q,[]).append(k)
    o=np.zeros(T.shape,np.uint16)
    for t in range(len(T)):
        for k in range(3): l=by[T[t,k]]; o[t,k]=l[int(np.argmax(N[l]@n[t]))]
    return o.ravel()
for w in S:
    z=np.load(B+'out/%s.low.npz'%w); hard=np.cos(np.radians(float(z['hard']))); G=[]; tot=ft=0
    for g in z['groups']:
        P=z['P'+g].astype(float); v=z['V'+g].astype(int); U=z['U'+g]; F=z['F'+g]; T=v[F]; n=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]); ar=np.linalg.norm(n,axis=1,keepdims=True); nn=n/np.maximum(ar,1e-12)
        by=[[] for _ in range(len(P))]
        for i,t in enumerate(T):
            for k in t: by[k].append(i)
        C=np.zeros((len(F),3,3))
        for i,t in enumerate(T):
            for j,k in enumerate(t): q=np.array(by[k]); q=q[nn[q]@nn[i]>hard]; s=(nn[q]*ar[q]**.5).sum(0); 
                
            for j,k in enumerate(t):
                q=np.array(by[k]); q=q[nn[q]@nn[i]>hard]; s=(nn[q]*ar[q]**.5).sum(0); C[i,j]=s/max(np.linalg.norm(s),1e-9)
        sy=np.abs(P[T][...,0])<1e-6; one=CP[w][g][0][1:]==(1,0) and len(CP[w][g])==2 and CP[w][g][0][0]==CP[w][g][1][0]
        if one: C[sy,0]=0; C/=np.maximum(np.linalg.norm(C,axis=2,keepdims=True),1e-9) # the two halves meet smoothly in the middle
        N=np.round(C*126).astype(int).reshape(-1,3); key=np.concatenate([F.reshape(-1,1),N],1); u,first,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); c=u[:,0]; Pq=np.round(P[v[c]]/2*Q).astype(np.int16); assert np.abs(P[v[c]]/2*Q).max()<32767
        fj=far(P[v],F,c,u[:,1:]/126.,.34); ft+=len(fj)//3*len(CP[w][g]); G.append(dict(p=put(Pq),n=put(u[:,1:].astype(np.int8)),u=put(np.round(np.clip(np.stack([U[c][:,0],1-U[c][:,1]],1),0,1)*65535).astype(np.uint16)),i=put(inv.ravel().astype(np.uint16)),j=put(fj),c=[[a,k,m,d] for (a,m,d),k in zip(CP[w][g],[1. if g=='3' and w in('dog','watch') else 0.]*9)])); tot+=len(F)*len(CP[w][g])
    if w=='watch': # five lock lamps on the back, each with its own number
        L=np.loadtxt(io.StringIO(__import__('subprocess').run([B+'cc/watch','x','x','locks'],capture_output=True,text=True).stdout)); 
        for i,(y,zz) in enumerate(L):
            a=np.arange(12)*np.pi/6; R=np.stack([np.sin(a),0*a,np.cos(a)],1); V=np.concatenate([R*.088+[0,y+.0,zz],R*.078+[0,y+.055,zz],[[0,y+.075,zz]]]); n=np.concatenate([R,R*.6+[0,.8,0],[[0,1,0]]]); f=[]
            for k in range(12): m=(k+1)%12; f+=[[k,m,12+k],[m,12+m,12+k],[12+k,12+m,24]]
            G.append(dict(p=put(np.round(V/2*Q).astype(np.int16)),n=put(np.round(n/np.linalg.norm(n,axis=1,keepdims=True)*126).astype(np.int8)),u=put(np.zeros((25,2),np.uint16)),i=put(np.array(f).astype(np.uint16).ravel()),c=[[14,0,1,0]],l=i+1)); tot+=36
    c=Image.open(B+'out/%s-c.png'%w).convert('RGB'); m=np.asarray(Image.open(B+'out/%s-m.png'%w).convert('RGB')).astype(float)/255; r=S[w]['res']; gl=np.minimum(m[...,1],m[...,2])>.6; A=np.where(gl,1.,np.clip(m[...,0],0,1)*.80); a=Image.fromarray((A*255).astype(np.uint8)); im=c.resize((r,r),Image.LANCZOS) if c.width!=r else c; a=a.resize((r,r),Image.BOX) if a.width!=r else a; im.putalpha(a); f=io.BytesIO(); im.save(f,'WEBP',quality=74,alpha_quality=60,method=6,exact=True); J[w]=dict(q=Q,g=G,tex=put(f.getvalue())); print(w,tot,'triangles, far',ft,', picture',len(f.getvalue())//1000,'KB')
j=json.dumps(J,separators=(',',':')).encode(); j+=b' '*(-(4+len(j))%4); open(sys.argv[1],'wb').write(np.uint32(len(j)).tobytes()+j+blob); print('file',(4+len(j)+len(blob))//1000,'KB')

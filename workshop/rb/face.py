import json,struct,numpy as np
b=open('people.bin','rb').read(); n=struct.unpack('<I',b[:4])[0]; J=json.loads(b[4:4+n]); D=b[4+n:]
g=lambda t,r:np.frombuffer(D,t,r[1],r[0])
P=J['people']['me']; pos=g('<i2',P['pos']).reshape(-1,3)/15000; uv=g('<u2',P['uv']).reshape(-1,2)/65535; nor=g('i1',P['nor']).reshape(-1,3)/127; tri=g('<u2',P['i0']).reshape(-1,3)
W,Hh=768,704
hu=np.stack([(uv[:,0]-.5)*2,uv[:,1]/.6875],1)
def raster(tr=tri,W=W,Hh=Hh,hu=hu):
    O=np.full((Hh,W,3),np.nan,np.float32); Nn=np.zeros((Hh,W,3),np.float32)
    for t in tr:
        q=hu[t]
        if q[:,0].min()<0 or q[:,1].max()>.6 or q[:,1].min()<0 or q[:,0].max()>1: continue
        p=q*[W,Hh]; x0,y0=np.floor(p.min(0)).astype(int); x1,y1=np.ceil(p.max(0)).astype(int)+1; X,Y=np.meshgrid(np.arange(x0,min(x1,W)),np.arange(y0,min(y1,Hh))); a,b_,c=p; d=(b_[1]-c[1])*(a[0]-c[0])+(c[0]-b_[0])*(a[1]-c[1])
        if abs(d)<1e-9: continue
        l=((b_[1]-c[1])*(X+.5-c[0])+(c[0]-b_[0])*(Y+.5-c[1]))/d; m=((c[1]-a[1])*(X+.5-c[0])+(a[0]-c[0])*(Y+.5-c[1]))/d; k=1-l-m; e=-.02; I=(l>=e)&(m>=e)&(k>=e)
        O[Y[I],X[I]]=(l[...,None]*pos[t[0]]+m[...,None]*pos[t[1]]+k[...,None]*pos[t[2]])[I]; Nn[Y[I],X[I]]=(l[...,None]*nor[t[0]]+m[...,None]*nor[t[1]]+k[...,None]*nor[t[2]])[I]
    return O,Nn
if __name__=='__main__':
    O,N=raster(); 
    for v in (.283,.34,.37,.39,.403,.42,.44,.46,.48,.50,.52,.54,.56): print(v,'mid',O[int(v*Hh),W//2].round(3),'n',N[int(v*Hh),W//2].round(2),' u.35',O[int(v*Hh),int(.35*W)].round(3),' u.3',O[int(v*Hh),int(.3*W)].round(3),' u.26',O[int(v*Hh),int(.26*W)].round(3))

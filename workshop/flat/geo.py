import struct,json,numpy as np,cv2
def load(f='/home/user/wizard-repo/vampire-people.bin'):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[:4])[0]; J=json.loads(b[4:4+n]); base=4+n
    g=lambda t,o:np.frombuffer(b,t,o[1],base+o[0]); P={}
    for k,p in J['people'].items():
        P[k]=dict(sex=p['sex'],pos=g('<i2',p['pos']).reshape(-1,3)/15000,uv=g('<u2',p['uv']).reshape(-1,2)/65535,bone=g('u1',p['bone']).reshape(-1,3),wei=g('u1',p['wei']).reshape(-1,3)/255,i=g('<u2',p['i0']).reshape(-1,3),bp=p['bp'],beard='beard' in p)
    return J['bones'],P
def raster(P,idx,xy,z,val,W,H,mask=None):
    """val per vertex -> image; nearest z wins"""
    out=np.zeros((H,W,val.shape[1]),np.float32); zb=np.full((H,W),-1e9,np.float32)
    for t in idx:
        a,b,c=xy[t]; x0,y0=np.floor(np.minimum(np.minimum(a,b),c)-.6).astype(int); x1,y1=np.ceil(np.maximum(np.maximum(a,b),c)+.6).astype(int)
        x0=max(x0,0);y0=max(y0,0);x1=min(x1,W-1);y1=min(y1,H-1)
        if x1<x0 or y1<y0: continue
        D=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if abs(D)<1e-9: continue
        X,Y=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1)); u=((X-a[0])*(c[1]-a[1])-(c[0]-a[0])*(Y-a[1]))/D; v=((b[0]-a[0])*(Y-a[1])-(X-a[0])*(b[1]-a[1]))/D
        e=.6/max(1,np.sqrt(abs(D))) ; q=(u>=-e)&(v>=-e)&(u+v<=1+e)
        zz=z[t[0]]+u*(z[t[1]]-z[t[0]])+v*(z[t[2]]-z[t[0]]); q&=zz>zb[y0:y1+1,x0:x1+1]
        if not q.any(): continue
        zb[y0:y1+1,x0:x1+1][q]=zz[q]; vv=val[t[0]]+u[...,None]*(val[t[1]]-val[t[0]])+v[...,None]*(val[t[2]]-val[t[0]]); out[y0:y1+1,x0:x1+1][q]=vv[q]
    return out,zb>-1e8
def front(p,tex,H=520,back=False,y0=0,y1=1.95,x=.5):
    s=H/(y1-y0); W=int(2*x*s); k=-1 if back else 1; xy=np.stack([W/2+k*p['pos'][:,0]*s,H-(p['pos'][:,1]-y0)*s],1)
    o,m=raster(p,p['i'],xy,k*p['pos'][:,2],p['uv'],W,H); h,w=tex.shape[:2]
    c=tex[np.clip((o[...,1]*h).astype(int),0,h-1),np.clip((o[...,0]*w).astype(int),0,w-1),:3].copy(); c[~m]=(150,150,150); return c

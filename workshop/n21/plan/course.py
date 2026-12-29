# planning of race courses: corners [x, z, radius of the bend] -> a smooth closed line, 1 m per point
import numpy as np, math
from PIL import Image, ImageDraw, ImageFont
def fillet(C):
    n=len(C); P=[]; C=[tuple(map(float,c)) for c in C]; T=[]
    for i in range(n):
        x,z,r=C[i]; a=np.array(C[i-1][:2]); b=np.array([x,z]); c=np.array(C[(i+1)%n][:2]); d1=(b-a)/np.linalg.norm(b-a); d2=(c-b)/np.linalg.norm(c-b); ang=math.atan2(d1[0]*d2[1]-d1[1]*d2[0],d1@d2); t=r*math.tan(abs(ang)/2); T.append((b,d1,d2,ang,t,r))
    bad=[]
    for i in range(n):
        L=np.linalg.norm(T[(i+1)%n][0]-T[i][0]); need=T[i][4]+T[(i+1)%n][4]
        if need>L+1e-6: bad.append((i,(i+1)%n,round(need-L,1)))
    arcs=[]
    for b,d1,d2,ang,t,r in T:
        p0=b-d1*t; m=max(2,int(abs(ang)*r/1.0)); s=1 if ang>0 else -1; nrm=np.array([-d1[1],d1[0]])*s; cen=p0+nrm*r; Q=[]
        for k in range(m+1):
            f=ang*k/m; v=-nrm*r; Q.append(cen+np.array([v[0]*math.cos(f)-v[1]*math.sin(f),v[0]*math.sin(f)+v[1]*math.cos(f)]))
        arcs.append(Q)
    P=arcs[0][-1:]+[p for Q in arcs[1:] for p in Q]+arcs[0][:-1] # the start: where the bend of the first corner ends
    return np.array(P),bad
def resample(P,step):
    Q=np.vstack([P,P[:1]]); d=np.hypot(*(np.diff(Q,axis=0).T)); s=np.concatenate([[0],np.cumsum(d)]); L=s[-1]; n=int(round(L/step)); u=np.arange(n)*L/n; return np.stack([np.interp(u,s,Q[:,0]),np.interp(u,s,Q[:,1])],1),L
def course(C,sig=9.):
    P,bad=fillet(C); Q,L=resample(P,.5); n=len(Q); k=np.arange(-int(sig*2*3.2),int(sig*2*3.2)+1); w=np.exp(-(k*.5)**2/(2*sig*sig)); w/=w.sum()
    R=np.stack([np.convolve(np.concatenate([Q[-len(k)//2-2:,e],Q[:,e],Q[:len(k)//2+2,e]]),w,'same')[len(k)//2+2+ (0):][:n] for e in (0,1)],1)
    # the padding above starts len(k)//2+2 before the first point
    o=len(Q[-len(k)//2-2:]); R=np.stack([np.convolve(np.concatenate([Q[-len(k)//2-2:,e],Q[:,e],Q[:len(k)//2+2,e]]),w,'same')[o:o+n] for e in (0,1)],1)
    X,L=resample(R,1.); return X,L,bad
def tangent(X):
    d=np.roll(X,-2,0)-np.roll(X,2,0); return d/np.linalg.norm(d,axis=1,keepdims=True)
def stats(X):
    n=len(X); T=tangent(X); A=np.arctan2(T[:,0],T[:,1]); t20=np.abs(np.angle(np.exp(1j*(np.roll(A,-20)-A))))*57.3
    # how close do two legs of the course come: points more than 170 m apart along the way
    I=np.arange(0,n,6); D=np.linalg.norm(X[I][:,None]-X[I][None],axis=2); g=np.abs(I[:,None]-I[None]); g=np.minimum(g,n-g); D[g<170]=1e9; m=D.min(1); k=np.argsort(m)[:1]
    return dict(len=n,r=(round(float(np.hypot(*X.T).min())),round(float(np.hypot(*X.T).max()))),box=[round(float(v)) for v in (X[:,0].min(),X[:,0].max(),X[:,1].min(),X[:,1].max())],half=round(float(np.median(t20)),1),p90=round(float(np.percentile(t20,90)),1),max=round(float(t20.max()),1),near=round(float(m.min())),nearAt=[int(I[k[0]]),int(I[D[k[0]].argmin()])],mean_near=round(float(np.median(m)))),t20
def straights(X,n=120):
    N=len(X); T=tangent(X); A=np.arctan2(T[:,0],T[:,1]); out=[]
    for a in range(0,N,5): out.append((max(abs(math.degrees(math.remainder(A[(i+24)%N]-A[i%N],2*math.pi))) for i in range(a,a+n,4)),a))
    return out
def draw(L,file,scale=1.0,R=370,cols=3,marks=None):
    W=int(860*scale); ims=[]
    for name,C,o in L:
        X,ln,bad=course(C,o.get('sig',9.)); st,t20=stats(X); f=lambda p:(W/2+p[0]*scale*1.02,W/2+p[1]*scale*1.02); im=Image.new('RGB',(W,W),(24,28,36)); d=ImageDraw.Draw(im); q=R*scale*1.02; d.ellipse([W/2-q,W/2-q,W/2+q,W/2+q],outline=(70,80,100))
        for i in range(len(X)):
            a,b=f(X[i]),f(X[(i+1)%len(X)]); v=min(1,t20[i]/36); d.line([a,b],fill=(int(90+165*v),int(220-150*v),90),width=int(15*scale))
        for i in range(0,len(X),150): p=f(X[i]); d.ellipse([p[0]-4,p[1]-4,p[0]+4,p[1]+4],fill=(255,255,255)); d.text((p[0]+7,p[1]-6),str(i),fill=(255,255,255))
        for k,c in enumerate(C): p=f(c); d.text((p[0]-4,p[1]-4),str(k),fill=(120,190,255))
        for m in o.get('marks',[]): p=f(m); d.ellipse([p[0]-m[2]*scale,p[1]-m[2]*scale,p[0]+m[2]*scale,p[1]+m[2]*scale],outline=(255,200,60))
        for poly in o.get('lines',[]): d.line([f(p) for p in poly],fill=(90,170,255),width=3)
        d.text((10,8),name+' '+str({k:st[k] for k in ('len','r','half','p90','max','near','nearAt','mean_near')}),fill=(255,255,255)); d.text((10,24),'too tight: '+str(bad) if bad else 'corners fit',fill=(255,120,120) if bad else (120,255,150)); ims.append(im); print(name,st,'BAD' if bad else '',bad)
    c=min(cols,len(ims)); r=(len(ims)+c-1)//c; o=Image.new('RGB',(W*c,W*r))
    for i,m in enumerate(ims): o.paste(m,(i%c*W,i//c*W))
    o.save(file)
def fit(C,target,sig=9.):
    # all corners moved out or in together until the course has this length; the bends keep their radius
    lo,hi=.6,1.7
    for _ in range(26):
        m=(lo+hi)/2; D=[(x*m,z*m,r) for x,z,r in C]; L=course(D,sig)[1]
        if L<target: lo=m
        else: hi=m
    return [(round(x*m,1),round(z*m,1),r) for x,z,r in C],m

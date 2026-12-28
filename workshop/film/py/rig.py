# Drăculea as a movable figure: everything once in the pose of the workshop, with bones, faces, teeth  -> film/d/rig.blend + rig.pkl
import sys,os,math,time,pickle; sys.path.append('/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py'); S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; W0=S+'hv/w/py'; os.chdir(W0); sys.path.insert(0,W0); sys.path.insert(1,S+'bl/py')
import numpy as np, lib
REC={}; _m,_s=lib.mesh,lib.strands
def mesh(name,V,F,mat=None,**k): o=_m(name,V,F,mat,**k); REC[o.name]=dict(kind='mesh',V=np.asarray(V,np.float32),name=name,F=np.asarray(F,np.int32),P0=(k.get('attrs') or {}).get('P0')); return o
def resample(P,n):
    m=P.shape[1]; x=np.linspace(0,m-1,n); i=np.minimum(x.astype(int),m-2); u=(x-i)[None,:,None]; return P[:,i]*(1-u)+P[:,i+1]*u
NP=dict(hair=30,silver=30,nfur=6,brow=6,lash=6,beard=9,silver2=9); HQ=float(os.environ.get('HQ','.5'))
HULL=[]
def hull(q): # how far the fur collar stands out, by height and direction round the neck; behind him also the cape
    y=np.clip((q[:,1]-11.8)/.2,0,23).astype(int); a=np.arctan2(q[:,0],-(q[:,2]-ZC)); b=((a+np.pi)/(2*np.pi)*48).astype(int)%48; r=np.hypot(q[:,0],q[:,2]-ZC); H=np.zeros((24,48))
    for i in range(24):
        for j in range(48): k=(y==i)&(b==j); H[i,j]=np.percentile(r[k],93) if k.sum()>12 else 0
    from scipy.ndimage import gaussian_filter,maximum_filter; H=maximum_filter(H,(1,3),mode=('nearest','wrap')); H=gaussian_filter(H,(.7,1.2),mode=('nearest','wrap')); return H
ZC=.15
def hullr(P):
    H=HULL[0]; y=np.clip((P[...,1]-11.8)/.2-.5,0,22.999); a=np.arctan2(P[...,0],-(P[...,2]-ZC)); b=((a+np.pi)/(2*np.pi)*48-.5)%48; i=y.astype(int); j=b.astype(int); u=y-i; v=b-j; j=j%48; j1=(j+1)%48; r=(H[i,j]*(1-u)+H[i+1,j]*u)*(1-v)+(H[i,j1]*(1-u)+H[i+1,j1]*u)*v; back=ss(1.75,1.2,np.abs(a)); return np.maximum(np.where(P[...,1]>16.4,0,r),back*2.02*ss(14.6,13.6,P[...,1]))
def ragged(P,rng): # locks end at different heights, in points
    c=np.floor(P[:,0]/.16).astype(int); h=np.modf(np.abs(np.sin(c@np.array([127.1,311.7,74.7]))*43758.5453))[0]; e=1-.34*h**1.4-.22*rng.rand(len(P))**2.2; n=P.shape[1]; x=np.linspace(0,1,n)[None]*e[:,None]*(n-1); i=np.minimum(x.astype(int),n-2); u=(x-i)[...,None]; k=np.arange(len(P))[:,None]; return P[k,i]*(1-u)+P[k,i+1]*u
def drape(P,rng): # long hair lies over the collar and hangs down behind it
    P=P.astype(float); Q=P.copy(); lay=(rng.rand(len(P))**1.6)*.15+.015; low=P[:,0,1]; 
    for k in range(1,P.shape[1]):
        d=P[:,k]-P[:,k-1]; L=np.linalg.norm(d,axis=1,keepdims=True); q=Q[:,k-1]+d
        for _ in range(3):
            r=np.hypot(q[:,0],q[:,2]-ZC); R=hullr(q)+lay; f=np.where(r<R,R/np.maximum(r,1e-3),1.); q=np.stack([q[:,0]*f,q[:,1],ZC+(q[:,2]-ZC)*f],1); e=q-Q[:,k-1]; q=Q[:,k-1]+e/np.maximum(np.linalg.norm(e,axis=1,keepdims=True),1e-6)*L
        a=np.arctan2(q[:,0],-(q[:,2]-ZC)); r=np.hypot(q[:,0],q[:,2]-ZC); a=a*(1-(.075*ss(16.3,15.2,q[:,1])*ss(.35,.9,np.abs(a))+.045*ss(15.4,14.4,q[:,1]))); Q[:,k]=np.stack([r*np.sin(a),q[:,1],ZC-r*np.cos(a)],1) # it gathers at the back
    g=Q.copy(); g[:,1:-1]=(Q[:,1:-1]*2+Q[:,:-2]+Q[:,2:])/4; return g
def strands(name,P,r0,r1,mat,**k):
    P=np.asarray(P,np.float32); n=NP.get(name,8)
    if name=='nfur': HULL[:]=[hull(P.reshape(-1,3).astype(float))]
    if name in('hair','silver'): q=((P[...,2]>.80)&(P[...,1]<17.42)&(np.abs(P[...,0])<.60)).any(1); q|=P[...,1].max(1)>np.percentile(P[...,1].max(1),99.5)
    if name in('hair','silver') and 'p_metal' in REC: # nor through the crown
        from scipy.spatial import cKDTree
        M=REC['p_metal']['V'].astype(float); w=P.reshape(-1,3); near=np.where((w[:,1]>17.05)&(w[:,1]<18.4))[0]; d,i=cKDTree(M).query(w[near]); rm=np.hypot(M[i,0],M[i,2]+.22); rh=np.hypot(w[near,0],w[near,2]+.22); bad=near[(d<.22)&(rh>rm-.012)&(w[near,1]>M[i,1]-.015)]; b_=np.zeros(len(w),bool); b_[bad]=1; b_=b_.reshape(P.shape[:2]).any(1); print(name,'through the crown',b_.sum(),'of',len(P)); q|=b_
        sk=next((r['V'] for r in REC.values() if r['name']=='skin'),None)
        if sk is not None: top=np.where(w[:,1]>17.55)[0]; d,_=cKDTree(sk.astype(float)).query(w[top]); c_=np.zeros(len(w),bool); c_[top[d>.335]]=1; c_=c_.reshape(P.shape[:2]).any(1); print(name,'standing up',c_.sum(),'distance',np.percentile(d,[50,90,98,99.8]).round(3)); q|=c_
    if name in('hair','silver'): P=P[~q] # nothing sticks out in front under the crown or above the head
    if name in('hair','silver') and HULL: P=drape(ragged(P,np.random.RandomState(5)),np.random.RandomState(8 if name=='hair' else 9)).astype(np.float32)
    if P.shape[1]>n: P=resample(P,n)
    o=_s(name,P,r0,r1,mat,**k); REC[o.name]=dict(kind='hair',V=np.asarray(P,np.float32),name=name); return o
lib.mesh=mesh; lib.strands=strands
from fig import *; import kit; from kit import *; import figs_drac as D
_put=Fig.put
def put(s,name,V,F,mat,W=None,**k): o=_put(s,name,V,F,mat,W=W,**k); REC[o.name]['W']=np.asarray(s.b.weights(V) if W is None else W,np.float32); return o
Fig.put=put; _sc=Fig.sculpt
def sculpt(s,prog,cell,out,uni=False,extra=()):
    if __import__('glob').glob(OUT+out+'_*.bin') or os.path.exists(OUT+out+'.grid'): return
    return _sc(s,prog,cell,out,uni,extra)
Fig.sculpt=sculpt
# a beard that falls smoothly: less lift, more weight
def beard2(s,f,Q,mat,n=84000,L=.13,chinL=.80,chinw=.36,mo=.14,grey=None,gmat=None,r=.0020,cheek=1.02,sideL=.10):
    b=s.b; rng=s.rng; bz=s.beard_zone; dens=lambda p:bz(p)*np.where(p[:,1]>7.50,ss(.52*cheek,.66*cheek,p[:,2])*ss(.80,.72,np.abs(p[:,0])),1.); F=b.F[(b.V[b.F][:,:,2].min(1)>0)&(b.V[b.F][:,:,1].min(1)>6.6)&(b.V[b.F][:,:,1].max(1)<8.6)&(np.abs(b.V[b.F][:,:,0]).max(1)<1.2)]; P,N=scatter(b.V,b.N,F,int(n*Q),rng,dens); x=np.abs(P[:,0]); ch=ss(chinw,.05,x)*ss(7.45,7.15,P[:,1])*ss(.9,1.25,P[:,2]); m=ss(7.52,7.58,P[:,1])*ss(1.2,1.4,P[:,2]); jaw=ss(7.55,7.2,P[:,1]); l=L*.6+L*.6*jaw+chinL*ch+mo*m+sideL*jaw*(1-ch)
    D_=np.stack([np.sign(P[:,0])*(.02+1.1*m)-P[:,0]*1.1*ch,-np.ones(len(P))*(1-.45*m),.18*ch+.05-.35*(1-m)*(1-ch)],1); H=fur(P,N,l,D_,rng,seg=11,lift=.12+.12*ch+.07*m,grav=.55*(1-m)+.12,clump=.085,cl_amt=.50,frizz=.012,spread=.035,lenvar=.30); q=H[:,1:]; d=b.d(q); H[:,1:]=q+b.g(q)*np.clip(.008-d,0,.2)[...,None]; pose=f.headpose; k=Q**-.5; gr=rng.rand(len(P))<grey(P); strands('silver2',pose(H[gr],1.),r*1.05*k,r*.4*k,gmat,taper=.5); strands('beard',pose(H[~gr],1.),r*k,r*.4*k,mat,taper=.5)
# a beard out of locks: every hair follows the nearest guide and leans to it towards the tip; light, grey and dark ones side by side
def beard3(s,f,n=30000,ng=1500,r=.0040,seg=12,seed=3):
    from scipy.spatial import cKDTree
    b=s.b; rng=np.random.RandomState(seed); bz=s.beard_zone; l=b.V[s.L>.5]; ly0,ly1=l[:,1].min(),l[:,1].max(); lx=l[:,0].max(); wob=lambda p:.5+.5*np.sin(p[:,1]*31+p[:,0]*17+1.3*np.sin(p[:,2]*23))
    def zone(p):
        x=np.abs(p[:,0]); y,z=p[:,1],p[:,2]; q=np.zeros(len(p))
        for dx,dy in((0,0),(.05,0),(-.05,0),(0,.05),(0,-.05),(0,.09)): e=p.copy(); e[:,0]+=np.sign(p[:,0])*dx; e[:,1]+=dy; q+=bz(e)/6 # soft edge
        side=np.where(y>7.50,ss(.44,.70,z)*ss(.86,.74,x),1.); d=np.clip(q*side,0,1); d=d*(.35+.65*ss(.15,.75,d+.5*(wob(p)-.5))); soul=.95*ss(.20,.08,x)*ss(ly0+.004,ly0-.020,y)*ss(ly0-.30,ly0-.22,y)*(z>.9); lip=ss(1.02,.86,np.sqrt((x/(lx+.02))**2+((y-(ly0+ly1)/2)/((ly1-ly0)/2+.022))**2)); return np.clip(np.maximum(d,soul)*(1-lip),0,1)
    F=b.F[(b.V[b.F][:,:,2].min(1)>0)&(b.V[b.F][:,:,1].min(1)>6.6)&(b.V[b.F][:,:,1].max(1)<8.7)&(np.abs(b.V[b.F][:,:,0]).max(1)<1.2)]
    def shape(P,N,rg,jit): # curve of a lock: down, on the chin long and forward, moustache to the side
        x=np.abs(P[:,0]); y,z=P[:,1],P[:,2]; ch=ss(.42,.05,x)*ss(7.46,7.12,y)*ss(.85,1.2,z); m=ss(ly1-.02,ly1+.03,y)*ss(1.15,1.35,z)*ss(lx+.16,lx+.02,x); jaw=ss(7.62,7.15,y); L=.11+.13*jaw+.72*ch+.12*m+.20*jaw*(1-ch); L=L*(.35+.65*ss(.05,.7,zone(P)))*(1-.35*rg.rand(len(P)))
        D=np.stack([np.sign(P[:,0])*(.04+1.15*m)-P[:,0]*.9*ch,-np.ones(len(P))*(1-.42*m),.22*ch+.02-.30*(1-m)*(1-ch)],1)+rg.randn(len(P),3)*jit; D=D-N*(D*N).sum(1,keepdims=True); d=nz(nz(D)+N*(.30+.25*ch+.10*m)[:,None]); H=np.zeros((len(P),seg,3)); H[:,0]=P; h=(L/(seg-1))[:,None]; g=(.9*(1-m)+.25)[:,None]
        for i in range(1,seg): d=nz(d+np.array([0,-1.,0])*g/(seg-1)*2); H[:,i]=H[:,i-1]+d*h
        q=H[:,1:]; k=b.d(q); lo=np.linspace(.012,.03,seg-1)[None]; H[:,1:]=q+b.g(q)*np.clip(lo-k,0,.25)[...,None]; return H
    Pg,Ng=scatter(b.V,b.N,F,ng,rng,zone); G_=shape(Pg,Ng,rng,.16); P,N=scatter(b.V,b.N,F,n,rng,zone); d,i=cKDTree(Pg).query(P,k=2); pick=np.where(rng.rand(len(P))<.80,i[:,0],i[:,1]); A=G_[pick]; O=shape(P,N,rng,.10); t=np.linspace(0,1,seg)[None,:,None]; w=(ss(0,.75,t)*.86); off=(P-Pg[pick])[:,None]; H=O*(1-w)+(A+off*(1-.93*t**.8))*w; lenk=(1-.40*rng.rand(len(P))**1.6); H=H[:,:1]+(H-H[:,:1])*lenk[:,None,None]; fz=np.cumsum(rng.randn(len(P),seg,3),1)*.0045*t; H=H+fz; q=H[:,1:]; k=b.d(q); H[:,1:]=q+b.g(q)*np.clip(.010-k,0,.25)[...,None]
    tone=rng.rand(ng)[pick]*.62+rng.rand(len(P))*.38+.10*ss(.10,.40,np.abs(P[:,0]))*(P[:,1]>7.45); pose=f.headpose; rr=r*(.75+.5*rng.rand(len(P))); hl=hc((.78,.78,.82),.24,.10,name='hairl'); hm_=hc((.52,.51,.54),.28,.10,name='hairm'); hd=hc((.15,.145,.16),.30,.10,name='haird')
    for nm,mt,k in(('silver2',hl,tone<.42),('beard',hm_,(tone>=.42)&(tone<.68)),('beard',hd,tone>=.68)): strands(nm,pose(H[k],1.),rr[k],r*.35,mt,taper=.45)
def head(f,Q,Qh):
    G_=G
    hf=hair2('nfur',G_,rough=.45); furon(f,'fur',hf,.30,46000,D=lambda q:np.stack([np.sign(q[:,0])*.6,-.6*np.ones(len(q)),.1*np.sign(q[:,2])],1),lift=.6,clump=.14,r=.0058,Q=Q*.7,col=lambda q,r:np.where(r.rand(len(q),1)<.16,.20,.032)*np.array([1.,.92,.95])*(.6+.8*r.rand(len(q),1)))
    hb=hc((.40,.39,.41),.32,.25,name='hairb'); hw=hc((.60,.59,.62),.30,.30,name='hairw'); sm=hc((.74,.74,.78),.24,.08,name='hair'); s=face(f,Q,25,browcol='8e8a88',scalp=(hline(HM),'9a9894',0.6),**{**VAMP,'base':'d8c4b6','lips':'905a56','socket':.72,'socketcol':'553842','veins':.42,'glow':.85},lines=.40,pores=1.25,rough=.40,mottle=.85,stub=.62,stubcol='6c625e',brow=BROWM,browm=hc((.17,.165,.18),.30,.10,name='browd'),browL=.150,brown=430,browr=.0041,browmess=.24,lashm=hb,gaze=(0,16.7,900.)); ex_=s.b.extra; s.b.extra=None; swept(s,f,Qh,sm,hline([y+.03 for y in HM]),L=float(os.environ.get('HL','2.75')),top=.0,lay=.075,neck=float(os.environ.get('HN','2.25')),clump=.93,wave=.085,streak=lambda P,r:(np.sin(P[:,0]*23+P[:,1]*9)*np.sin(P[:,2]*19-P[:,0]*7+1.)*.5+.5+.22*r.randn(len(P)))>.66,smat=hc((.20,.20,.23),.30,.10,name='hairs'))
    beard3(s,f); s.b.extra=ex_
    s.brows(hc((.62,.61,.64),.26,.10,name='browl'),BROWM,n=400,w=(.040,.044,.014),L=.165,r=.0041,mess=.26)
    return s
# ---- faces: what every muscle does to every point of the head
FACES=dict(open='mouth-open:1',wide='mouth-retraction:1',round='mouth-protusion:1',purse='mouth-pursing:1',snarl='mouth-elevation:1.15 nose-*-elevation:1.1 nose-*-dilatation:.8 mouth-upward-retraction:.15',sad='mouth-depression:1',down='mouth-depression-retraction:1',press='mouth-compression:1',brow='eyebrows-*-down:1',inner='eyebrows-*-inner-up:1',outer='eyebrows-*-extern-up:1',slit='eye-*-slit:1',wideeye='eye-*-opened-up:1',blink='eye-*-closure:1',neck='neck-platysma:1')
def faces(f):
    base=CAST['drac']; h0=base(); out={}; V0=f.b.h.V; idx=None
    for n,sp in FACES.items():
        h1=base(); a=h1.V.copy(); h1.e(sp); d=h1.V-a; k=np.linalg.norm(d,axis=1)>1e-6; A=f.b.A['Head'][0]; out[n]=(np.where(k)[0],(d[k]@A.T).astype(np.float32))
    return out
UP=float(os.environ.get('UP','.095')) # the upper row lower, so that the fangs show
# ---- teeth, gums, tongue
def teeth(f):
    h=f.b.h; H=f.b.A['Head'][0]; kk=H[0,0]; up=h.V[h.verts('helper-upper-teeth')]; lo=h.V[h.verts('helper-lower-teeth')]; tg=h.G=='helper-tongue'; hwU=np.zeros(len(BN)); hwU[BI['Head']]=1; TM=mats.tooth(name='toothm',col=(.80,.72,.58)) if 'name' in mats.tooth.__code__.co_varnames else mats.tooth(col=(.80,.72,.58)); g=G('gum'); p=g.pos(); GM=g.out(g.pbr(base=g.mix(g.noise(p,20.,3.,.5),(.20,.030,.034),(.34,.07,.07)),rough=.25,sss=.3,radius=(1.,.3,.2),sssscale=.03,coat=.6,coatrough=.1)); g=G('tongue'); p=g.pos(); TU=g.out(g.pbr(base=g.mix(g.noise(p,30.,3.,.5),(.22,.035,.040),(.36,.09,.09)),rough=.35,sss=.3,radius=(1.,.3,.2),sssscale=.03,coat=.5,coatrough=.15,normal=g.bump(g.noise(p,90.,2.,.5),.4,.01)))
    out=[]
    for part,V in(('up',up),('lo',lo)):
        y0,y1=V[:,1].min(),V[:,1].max(); zf=V[:,2].max(); zb=V[:,2].min(); a=np.abs(V[:,0]).max()-.030*kk; b=(zf-zb)-.02*kk; zc=zb; sg=-1 if part=='up' else 1 # biting edge: below for the upper ones
        wd=np.array([.088,.066,.076,.070,.070,.100,.100])*kk if part=='up' else np.array([.055,.060,.070,.070,.070,.105,.100])*kk; arc=lambda th:np.stack([a*np.sin(th),0*th,zc+b*np.cos(th)],-1); th=np.linspace(0,math.pi/2,400); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(arc(th),axis=0),axis=1))]); yb=(y0+.62*(y1-y0)-UP*kk) if part=='up' else (y0+.38*(y1-y0)) # line of the gums
        for sd in(1,-1):
            s_=0.
            for i,w in enumerate(wd):
                c=np.interp(s_+w/2,L,th); s_+=w*1.01; P=arc(np.array([c]))[0]; t=(arc(np.array([c+.01]))-arc(np.array([c-.01])))[0]; t/=np.linalg.norm(t); n=np.array([t[2],0,-t[0]]); n=n if n@(P-np.array([0,0,zc]))>0 else -n; fang=i==2
                hh=(np.array([.128,.112,.262,.100,.092,.080,.075]) if part=='up' else np.array([.095,.098,.135,.090,.085,.075,.070]))[i]*kk; de=np.array([.055,.052,.070,.080,.085,.110,.110])[i]*kk; m,k=14,20; v=np.linspace(0,1,m); q=np.linspace(0,2*np.pi,k,endpoint=False); Q=[]
                for vi in v: # from the gum to the edge
                    if fang: wi=(1-.10*vi)*(1-vi**2.6)**.75+.015; dp=(1-vi**1.8)**.8+.015
                    elif i<2: wi=(.80+.28*vi)*(1-.22*ss(.86,1.,vi)); dp=(1-.72*vi)*(1-.5*ss(.9,1.,vi))
                    else: wi=(.90+.14*vi)*(1-.42*ss(.78,1.,vi)); dp=(1-.10*vi)*(1-.42*ss(.78,1.,vi))
                    e=.62; cx=np.sign(np.cos(q))*np.abs(np.cos(q))**e*w*.5*wi; cz=np.sign(np.sin(q))*np.abs(np.sin(q))**e*de*.5*dp; y=yb+sg*(-.18+vi*1.0)*hh*1.0; Q.append(P[None]*np.array([1,0,1])+t[None]*cx[:,None]+n[None]*(cz+(.012*kk*math.sin(vi*2.4) if not fang else .020*kk*math.sin(vi*2.6)))[:,None]+np.array([0,1.,0])[None]*y)
                Q=np.concatenate(Q+[Q[-1].mean(0,keepdims=True)]); Q[:,0]*=sd; ix=np.arange(m*k).reshape(m,k); F=np.stack([ix[:-1],np.roll(ix,-1,1)[:-1],np.roll(ix,-1,1)[1:],ix[1:]],-1).reshape(-1,4); F=np.concatenate([F,np.stack([ix[-1],np.roll(ix[-1],-1),np.full(k,m*k),np.full(k,m*k)],-1)]); F=F if sd*sg>0 else F[:,::-1]; out.append((part,'tooth',Q,F))
        th=np.linspace(-math.pi/2*.98,math.pi/2*.98,60); C=np.stack([a*np.sin(th),np.full(60,yb-sg*.030*kk),zc+b*np.cos(th)],-1); T=nz(np.gradient(C,axis=0)); n=nz(np.cross(T,[0,1.,0])); q=np.linspace(0,2*np.pi,16,endpoint=False); wav=.010*kk*np.cos(np.linspace(-1,1,60)*52); V_=np.concatenate([C[i]+n[i]*np.cos(q)[:,None]*.062*kk+np.array([0,1.,0])*(np.sin(q)*.070*kk+wav[i]*(np.sin(q)*sg>0))[:,None] for i in range(60)]); ix=np.arange(60*16).reshape(60,16); F=np.stack([ix[:-1],np.roll(ix,-1,1)[:-1],np.roll(ix,-1,1)[1:],ix[1:]],-1).reshape(-1,4); out.append((part,'gum',V_,F))
    for i,(pt,kd,V,F) in enumerate(out): o=mesh('%s_%s'%(kd,pt),V,F,TM if kd=='tooth' else GM,sub=1 if kd=='tooth' else 0); REC[o.name].update(W=np.tile(hwU,(len(V),1)).astype(np.float32),part=pt)
    V,F,ids,_=h.part('helper-tongue'); o=mesh('tongue',V,F,TU,sub=2); REC[o.name].update(W=np.tile(hwU,(len(V),1)).astype(np.float32),part='tongue',ids=ids)
if __name__=='__main__':
    T0=time.time(); reset(400,500,16); f=D.build(); D.mats_(f); f.sculpt('story',.032,'drac_f'); D.sheets(f); f.gaze=(0,16.7,900.); f.pose({}); f.cloth(1); f.parts('drac_f'); Q=float(os.environ.get('Q','.55')); s=head(f,Q,HQ); teeth(f); import folds; so=[o for o in bpy.data.objects if o.name.startswith('skin')][0]; me=so.data; nv=len(me.vertices); P0=np.zeros(nv*3,np.float32); me.attributes['P0'].data.foreach_get('vector',P0); Fq=np.zeros(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',Fq); uq=np.zeros(len(me.loops)*2,np.float32); me.uv_layers['uv'].data.foreach_get('uv',uq); folds.make(P0.reshape(-1,3).astype(float),Fq.reshape(-1,4),uq.reshape(-1,2),S+'film/tex/folds.png'); folds.attach(so.data.materials[0],S+'film/tex/folds.png',bpy); print('built %.1f'%(time.time()-T0),flush=True)
    hv=f.hv; b=f.b; from scipy.spatial import cKDTree
    for n,r in REC.items():
        if r['name']=='skin': P=r['P0']; d,i=cKDTree(hv.V).query(P); print('skin',len(P),'match',d.max()); r['W']=b.WT[i].astype(np.float32); r['ids']=i
        if r['name']=='nfur': r['W']=f.gearw(r['V'][:,0].astype(float),'fur').astype(np.float32)
        if r['name'] in('hair','silver','beard','silver2','brow','lash','eyeball','cornea'): r['W']=None
    lt=b.h.verts('helper-lower-teeth'); X=dict(REC={n:{k:v for k,v in r.items() if k!='P0'} for n,r in REC.items()},J={k:np.asarray(v) for k,v in b.J.items()},RB={k:np.asarray(v) for k,v in b.RB.items()},BN=BN,parent=PP.J['parent'],faces=faces(f),hV=b.h.V.astype(np.float32),lowteeth=lt,eyes=b.eyes,cape={k:v for k,v in f.sheets['cape'].items() if k in('V','F','u','t','nu','nv','W','thick')},skl={k:v for k,v in f.sheets['skl'].items() if k in('V','F','W')},skr={k:v for k,v in f.sheets['skr'].items() if k in('V','F','W')},low=f.low('drac_u'),hv=(hv.sc,hv.of),A=b.A['Head'],body=(f.V0,f.F0,b.WT[b.used]))
    X['low']=(*X['low'],b.weights(X['low'][0])); pickle.dump(X,open(S+'film/d/rig.pkl','wb')); bpy.ops.wm.save_as_mainfile(filepath=S+'film/d/rig.blend',compress=False)
    for n,r in REC.items(): print('%-14s %-5s %s'%(n,r['kind'],r['V'].shape),(r['W'] is not None) if 'W' in r else '-')
    print('done %.1f'%(time.time()-T0))

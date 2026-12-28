import sys; sys.path.insert(0,sys.argv[1]); from geo import *; from isl import islands
d=sys.argv[1]+'/'; B,P=load(); f=open('/home/user/wizard-repo/vampire-people.bin','rb').read(); n0=struct.unpack('<I',f[:4])[0]; J=json.loads(f[4:4+n0])
hx=lambda s:np.array([int(s[i:i+2],16) for i in (5,3,1)],np.uint8)
# jacket, trousers, shirt, tie, shoes, skin, darker skin, lips, hair, hair card
K=dict(me='#1b1b22 #15151b #d9d5ce #a81e22 #0c0c0f #d8c7c1 #a98f95 #a4605f #0d0b0d #0d0b0d',
 vampM='#2b2230 #221b27 #9c6f92 #4a4552 #100d12 #d8c9c7 #a58d98 #a06a72 #131013 #131013',
 vampF='#6e1622 #431018 #c93a40 #c93a40 #2a0a10 #dccdca #aa909a #b0202a #c2a878 #c2a878',
 hum0='#c0322e #2c4448 #c0322e #c0322e #56636c #dda07a #b67c5c #b5604f #4a2f1f #4a2f1f',
 hum1='#5a3a2a #6b8296 #cc3a6a #cc3a6a #45281c #e0aa86 #b98263 #b85a55 #3b2217 #3b2217',
 hum2='#38557a #8aa3bd #e4e4e6 #e4e4e6 #d8d8da #7a4a2e #5a3420 #6a3a30 #15100e #15100e',
 hum3='#d0688a #3f6f92 #d0688a #d0688a #4a3024 #e6b08c #c08a6a #c0605c #d8ac64 #d8ac64',
 zom0='#c9c6b8 #26282a #8fa2b2 #3a3f48 #17181a #86b05c #41582f #4a1014 #2c211a #2c211a',
 zom1='#cfccc4 #55616a #cfccc4 #4e4a50 #1c1b1d #7fae7e #3d5c42 #4a1014 #6f7f78 #6f7f78',
 zom2='#8a7c62 #2d3036 #6e6350 #6e6350 #1a1919 #93b262 #4a5a30 #4a1014 #33251a #33251a',
 zom3='#47607c #6c7780 #47607c #47607c #2a2a2c #8cb068 #465a34 #4a1014 #77836c #77836c')
WW,HH=1536,1024; sm=lambda e,q:e<q
def splat(x,y,cx,cy,r,s):
    a=np.arctan2(y-cy,x-cx); q=np.hypot(x-cx,y-cy)<r*(1+.18*np.sin(3*a+s)+.12*np.sin(5*a+2*s))
    for k,(dx,l) in enumerate([(-.45,1.7),(.1,2.3),(.55,1.5)]): q|=(np.abs(x-cx-dx*r)<r*.13)&(y<cy)&(y>cy-r*l)
    return q
for k,p in P.items():
    jac,tro,shi,tie,sho,ski,dsk,lip,hai,car=[hx(c) for c in K[k].split()]; z=k[:3]=='zom'; fem=p['sex']=='f'; V=k[:4]=='vamp' or k=='me'
    nor=np.frombuffer(f,'i1',J['people'][k]['nor'][1],4+n0+J['people'][k]['nor'][0]).reshape(-1,3)/127
    t=cv2.imread(d+f'peop-people_{k}_tex.png',cv2.IMREAD_UNCHANGED); A=t[...,3] if t.shape[2]==4 else np.full(t.shape[:2],255,np.uint8); T=t[...,:3]; out=T.copy()
    L=islands(p); xy=p['uv']*[WW,HH]-.5; val=np.concatenate([p['pos'],nor],1); done=np.zeros((HH,WW),bool); part=np.zeros((HH,WW),np.uint8)
    eye=p['uv'][:,1]>.58; eye&=(p['uv'][:,0]>.5)&(p['uv'][:,0]<.67)&(p['uv'][:,1]<.7)&(np.ptp(p['pos'][:,1])>0)
    for r in np.unique(L):
        m=L==r; idx=p['i'][m[p['i'][:,0]]]
        if not len(idx): continue
        q=p['pos'][m]; u=p['uv'][m]; ax=np.abs(q[:,0]); g,M=raster(p,idx,xy,np.zeros(len(L)),val,WW,HH); 
        if not M.any(): continue
        x,y,zz,nx,ny,nz=[g[...,i] for i in range(6)]; X=np.abs(x); c=np.zeros((HH,WW,3),np.uint8); med=np.median(T[M],0)
        near=lambda *cs:min(cs,key=lambda e:np.abs(e.astype(int)-med).sum())
        if u[:,0].min()<.495:                      # ---- clothes, hands
            if q[:,1].max()<.21: c[:]=sho; 
            elif ax.min()>.5 and m.sum()>=150: c[:]=ski
            elif ax.min()>.5 and q[:,1].min()>.98: c[:]=shi if k in('me','vampM','zom0') else jac
            elif k=='hum0' and ax.min()>.42 or k=='hum3' and ax.min()>=.295 or k=='zom3' and ax.min()>=.24: c[:]=ski
            elif q[:,1].min()<.4 and q[:,1].max()<1.06 or q[:,1].max()<.4: c[:]=tro; c[y<(.34 if k=='hum1' else .2 if k=='zom2' else -.01)]=sho
            else:
                c[:]=jac; main=m.sum()>160 and u[:,0].min()>.09 and ax.min()<.02
                if k=='hum0': c[X>.5]=ski
                if main:
                    F=(nz>.05)&(zz>0)
                    if k in('me','vampM','vampF','hum1'): # the opening of the jacket is a V
                        s=.93 if fem else 1; yy=y/s; w=(yy-(1.24 if k!='hum1' else 1.3))*(.3 if k!='hum1' else .33); o=F&(w>0)&(X<w); c[o]=shi
                        if k in('me','vampM'): c[o&(X<.021)&(yy<1.5)]=tie
                        c[F&(np.abs(X-w)<.0035)&(w>0)]=(jac*.45).astype(np.uint8); c[F&(X<.0025)&(w<=0)]=(jac*.45).astype(np.uint8)
                    if k=='hum2': o=F&(X<.045+.05*np.clip((y-1.3)/.25,0,1)); c[o]=shi; c[F&(np.abs(X-(.045+.05*np.clip((y-1.3)/.25,0,1)))<.0035)]=(jac*.5).astype(np.uint8)
                    if k=='hum3': c[F&(y>1.34)&(X<(y-1.34)*.32)]=ski; c[F&(X<.0025)&(y<=1.34)]=(jac*.6).astype(np.uint8)
                    if k=='zom0': w=.03+.05*np.clip((y-1.15)/.35,0,1); o=F&(X<w); c[o]=shi; c[o&(y<1.0)]=tro; c[o&(X<.021)&(y>1.02)]=tie; c[F&(np.abs(X-w)<.004)]=(jac*.5).astype(np.uint8)
                    if k=='zom1': c[F&(X<.027)&(y>1.03)]=tie
                    if k=='zom2': w=(y-1.22)*.25; c[F&(w>0)&(X<w)]=ski; c[(np.abs(y-1.08)<.022)]=(jac*.6).astype(np.uint8)
                    if k in('hum0',): c[F&(np.abs(np.hypot(X,(y-1.5)*1.0)-.075)<.004)]=(jac*.6).astype(np.uint8)
                elif ax.max()<.15 and ax.min()<.05: c[:]=near(jac,shi,tie) if k!='vampF' else jac
                if k=='zom2' and main is False and ax.max()<.15: c[:]=jac if med.sum()>60 else hx('#201d1c')
            if z and not (c[M]==ski).all():
                S=dict(zom0=[(.09,1.22,.075)],zom1=[(-.07,1.3,.085)],zom2=[(.05,1.24,.06)],zom3=[(-.03,1.12,.09)])[k]
                for i,(a,b,r2) in enumerate(S): c[splat(x,y,a,b,r2,i+1.)&(nz>0)&(zz>-.02)]=hx('#6a0d12')
        elif eye[m].all(): continue                   # the eyeballs keep their picture
        elif m.sum()>400 and u[:,1].max()<.6:         # ---- the face
            s=.93 if fem else 1; ey=1.6126 if fem else 1.686; ez=zz-(-.068 if fem else 0); X2=X/s; Y=(y-ey)/s; fr=(ez>.055)&(nz>0)
            fc=cv2.GaussianBlur(T,(0,0),5).astype(int); skc=np.median(T[M&fr&(np.abs(Y+.03)<.012)&(X2>.03)&(X2<.045)],0).astype(int); hrc=np.median(T[M&(Y>.09)&(nz<.3)],0).astype(int)
            hair=(np.abs(fc-hrc).sum(-1)<np.abs(fc-skc).sum(-1)*(.8)); hair&=~(fr&(Y<.045)&(X2<.055)); hair&=(Y>-.03)|(nz<0)&(Y>-.06)
            if k=='zom0': hair&=~((nz>-.1)&(Y>.0)&(X2<.066)&(Y<.075)); hair&=~((Y<.02)&(nz>0))
            if k in('zom1','zom3'): hair=(Y>.06)&~(fr&(Y<.075)) if k=='zom3' else np.zeros_like(hair)
            hair=(cv2.GaussianBlur((hair&M).astype(np.float32),(0,0),6)/np.maximum(cv2.GaussianBlur(M.astype(np.float32),(0,0),6),1e-3))>.5
            hu=hair.astype(np.uint8); nc,lb,st,_=cv2.connectedComponentsWithStats(hu); hair&=np.isin(lb,np.where(st[:,4]>9000)[0]) if hair.any() else True
            c[:]=ski; a=(X2-.032)/.0265; 
            sock=(a**2+((Y+.001)/(.0185 if z or V else .0125))**2)<1; c[fr&sock]=dsk if not z else (dsk*.62).astype(np.uint8)
            if not fem or z: c[fr&(X2<.0135)&(np.abs(Y+.047+X2*.12)<.0032)]=dsk
            else: c[fr&(X2>.003)&(X2<.0105)&(np.abs(Y+.047)<.0026)]=dsk
            my=-.0725; hw=.026 if not z else .029; hh=(.0068 if not fem else .0082) if not z else .0125; lips=((X2/hw)**2+((Y-my)/hh)**2)<1; c[fr&lips]=lip; c[fr&(X2<hw*.96)&(np.abs(Y-my-.0008)<.0016)]=(lip*.35).astype(np.uint8)
            if z: c[fr&(((x/s-.012)**2)**.5<.0045)&(Y<my)&(Y>my-.034)]=hx('#6a0d12'); c[fr&(((x/s+.006)**2)**.5<.0035)&(Y<my)&(Y>my-.022)]=hx('#6a0d12')
            br=.0225+.0045*np.sin(np.clip((X2-.012)/.045,0,1)*2.6); 
            if k!='me': c[fr&(X2>.011)&(X2<.055)&(np.abs(Y-br)<.0034*(1.25-(X2-.011)/.06))]=(hai*.75).astype(np.uint8) if not z else (dsk*.5).astype(np.uint8)
            lid=.0098*np.sqrt(np.clip(1-((X2-.0325)/.021)**2,0,1)); c[fr&(np.abs(X2-.0325)<.0205)&(np.abs(Y-lid)<.0021)]=hx('#100c0e')
            if k=='me':
                bz=ez; bt=np.interp(bz,[.012,.034,.068,.088,.118],[1.69,1.656,1.6235,1.619,1.6405]); bb=np.interp(bz,[.03,.06,.1],[1.594,1.571,1.548]); be=(y<bt)&(y>bb)&~((X/.0265)**2+((y-1.6155)/.0078)**2<1)&(nz>-.6)&(bz>.0); c[be]=hai
            c[hair]=hai
            if k=='vampF' or k=='zom2': pass
            c[(Y<-.17)&(k in('me','vampM','zom0'))]=shi
        else: c[:]=car                                # ---- hair pieces
        ed=cv2.dilate(M.astype(np.uint8),np.ones((3,3)),iterations=1)>0; fill=ed&~done
        c2=c.copy(); hole=ed&~M
        if hole.any(): bl=cv2.dilate(np.where(M[...,None],c,0).astype(np.uint8),np.ones((3,3))); c2[hole]=bl[hole]
        w=M|fill; out[w]=c2[w]; done|=M
    # fill between the pieces with the nearest colour, so nothing dark leaks in at a distance
    ex=(np.arange(WW)[None]>WW*.6)&(np.arange(WW)[None]<WW*.665)&((np.arange(HH)[:,None]>HH*.6)&(np.arange(HH)[:,None]<HH*.685)); kn=done|ex
    _,lab=cv2.distanceTransformWithLabels((~kn).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.where(kn); o2=np.zeros((lab.max()+1,2),int); o2[lab[ys,xs]]=np.stack([ys,xs],1); nr=o2[lab]; out=np.where(kn[...,None],out,out[nr[...,0],nr[...,1]])
    A2=np.where(cv2.GaussianBlur(A,(0,0),1.6)>100,255,0).astype(np.uint8); A2[:,:WW//2]=np.where(A[:,:WW//2]>100,255,0); cv2.imwrite(d+f'flat-{k}.png',np.dstack([out,A2]))

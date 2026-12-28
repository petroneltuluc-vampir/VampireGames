# from one render with its layers: the realistic picture and the comic one
import sys,cv2,numpy as np; from scipy.ndimage import gaussian_filter as gf
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); lum=lambda a:a@np.array([.30,.55,.15],np.float32); OUT=320
mx=lambda a,f:cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(f,f))); mn=lambda a,f:cv2.erode(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(f,f)))
def small(rgba,n=None): # premultiplied, so that no dark seam appears
    n=n or OUT; p=rgba.copy(); p[...,:3]*=p[...,3:]; q=cv2.resize(p,(n,n),interpolation=cv2.INTER_AREA); a=np.maximum(q[...,3:],1e-4); q[...,:3]=np.clip(q[...,:3]/a,0,1); return np.clip(q,0,1)
def load(png): im=cv2.imread(png,cv2.IMREAD_UNCHANGED).astype(np.float32); im/=65535. if im.max()>300 else 255.; return im[...,[2,1,0,3]]
def real(im): # a little clearer: more local contrast, a thin light seam so that dark things stand out on the dark card
    c=im[...,:3]; b=cv2.GaussianBlur(c,(0,0),1.1); c=c+(c-b)*.45; v=lum(c)[...,None]; c=v+(c-v)*1.14; c=np.clip(.5+(c-.5)*1.13-.012,0,1); return small(np.dstack([c,im[...,3]]))
def comic(im,z,paper=False,LW=2.1):
    g=lambda k:np.nan_to_num(z[k].astype(np.float32)); al=im[...,3]; I=im[...,:3]*al[...,None]; D=np.clip(g('Diffuse_Color'),0,1); G=np.clip(g('Glossy_Color'),0,1); E=g('Emission'); srgb=lambda C:np.where(C<=.0031308,C*12.92,1.055*np.power(np.maximum(C,1e-9),1/2.4)-.055)
    me=ss(.018,.004,lum(D))*ss(.12,.26,lum(G)); A=srgb(np.maximum(D,G*me[...,None])); Y=lum(I); N0=np.stack([cv2.medianBlur(g('Normal')[...,i],5) for i in range(3)],-1)
    ld=lum(g('Diffuse_Direct')[...,:3]+g('Diffuse_Indirect')[...,:3]).astype(np.float32); ok=(al>.5).astype(np.float32); ld=np.where(ok>0,ld,0).astype(np.float32); big=int(round(3*LW))|1; ld=mx(cv2.medianBlur(ld,5),3); ld=cv2.ximgproc.jointBilateralFilter(N0.astype(np.float32),ld,-1,.16,4.*LW); ld=cv2.ximgproc.jointBilateralFilter(N0.astype(np.float32),ld,-1,.16,4.*LW) # the pure light, smooth on every surface
    q=(al>.9)&(me<.5); m=np.median(ld[q]) if q.sum()>200 else 1.; L=ld/max(m,.02); T=.62+.24*ss(.44,.50,L)+.15*ss(.86,.93,L) # shadow, half light, light
    if paper: T=np.clip(.70+.30*cv2.GaussianBlur(L,(0,0),3*LW),.66,1.03) # paper stays soft, without steps
    gd=lum(g('Glossy_Direct')[...,:3]*np.minimum(G,1)).astype(np.float32); gd=cv2.GaussianBlur(cv2.medianBlur(gd,5),(0,0),1.1*LW); shine=ss(.42,.52,gd)*(1-me)*.62
    F=cv2.bilateralFilter(A.astype(np.float32),0,.07,2.2*LW) if not paper else A.astype(np.float32); F=np.clip(cv2.ximgproc.l0Smooth(F,None,.006,2.),0,1) if not paper else F
    v=lum(F)[...,None]; F=np.clip(v+(F-v)*1.30,0,1); F=np.clip(F*1.05+.03,0,1); R=np.clip(F*T[...,None],0,1); sh=ss(.80,.66,T)[...,None]*.8;  R=R*(1-sh*.25)+R*np.array([.72,.70,1.12],np.float32)*sh*.25; R=R*(1-shine[...,None])+shine[...,None] # cool shadows, white shine
    if me.max()>.5: # metal in clean tones out of what it mirrors
        q=cv2.bilateralFilter(Y.astype(np.float32),0,.12,4.*LW); h=srgb(G); h=h/np.maximum(h.max(-1,keepdims=True),.05); k=.36+.24*ss(.16,.20,q)+.22*ss(.38,.44,q)+.26*ss(.68,.74,q); M=np.clip(h**1.12*k[...,None]*1.02,0,1); M=np.where(k[...,None]>1.0,np.clip(M*.55+.48,0,1),M); R=R*(1-me[...,None])+M*me[...,None]
    e=ss(.05,.25,E.max(-1))[...,None]; R=R*(1-e)+np.clip(I*1.05,0,1)*e
    tr=ss(.022,.008,lum(D))*ss(.08,.03,me)*(1-e[...,0]); R=R*(1-tr[...,None])+np.clip(cv2.bilateralFilter(cv2.bilateralFilter(I.astype(np.float32),0,.14,4*LW),0,.14,4*LW)*1.15,0,1)*tr[...,None] # glass and black things keep the picture
    # ink
    w=max(1,int(round(LW*.62))); f=2*w+1; Z=g('Depth')[...,0]; r=np.ptp(Z[al>.95]) if (al>.95).any() else 1.; b=Z[al>.95].max()+r if (al>.95).any() else 1.; Zf=cv2.medianBlur(np.where(al>.5,np.minimum(Z,b),b).astype(np.float32),5); dz=mx(Zf,f)-mn(Zf,f); lz=ss(.030,.065,dz/r)*(al>.3)
    N=g('Normal'); N=np.stack([cv2.medianBlur(N[...,i],5) for i in range(3)],-1); N=cv2.GaussianBlur(N,(0,0),.7*LW); N/=np.maximum(np.linalg.norm(N,axis=-1,keepdims=True),1e-4); dn=np.sqrt(sum((mx(N[...,i],f)-mn(N[...,i],f))**2 for i in range(3))); ln=ss(.62,1.0,dn)*.92*(1-e[...,0])
    O=g('Object_Index')[...,0] if 'Object_Index' in z else None; lo=0
    O0=O
    if O is not None: O=cv2.medianBlur(O.astype(np.float32),5); lo=(mx(O,3)-mn(O,3)>.5)*(al>.3)*.9; lo=gf(lo.astype(np.float32),.5)
    if O is not None: q=cv2.morphologyEx(mx((O0>=900).astype(np.float32),5),cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); ln=ln*(1-q); lo=lo*(1-q); lz=lz*(1-q) # small lettering gets no ink
    lo=lo*(1-e[...,0]); lz=lz*(1-e[...,0]*.8); k=np.maximum(np.maximum(lz,ln),lo); k=np.clip(gf(k,.45)*1.15,0,1); R=R*(1-k[...,None])+np.array([.055,.035,.07],np.float32)*k[...,None]
    # outline: a strong dark line outside, and around it a thin light one, like a sticker. Clear glass is a pale blue pane
    o1=int(round(LW*1.5))*2+1; o2=int(round(LW*2.6))*2+1; A0=(al>.45).astype(np.float32); bm=(E.max(-1)>.02)&(al<.93); th=cv2.morphologyEx(((al>.05)&(al<.9)&~bm).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); th=cv2.morphologyEx(th,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8)); gls=gf(mx(th.astype(np.float32),3),.8)*(al>.03); A0=np.maximum(A0,gls>.3).astype(np.float32); A0=A0*(1-mn(bm.astype(np.float32),5)); d1=gf(mx(A0,o1),.7); d2=gf(mx(A0,o2),.8); P=R*al[...,None]+(np.array([.055,.035,.07])*(1-gls[...,None])+np.array([.34,.47,.55])*gls[...,None])*(1-al[...,None]); Q=P*d1[...,None]+np.array([.93,.86,.80])*(1-d1[...,None]); a2=al*(1-d2)*mx(bm.astype(np.float32),5); Qa=d2+a2; C=(Q*d2[...,None]+im[...,:3]*a2[...,None])/np.maximum(Qa,1e-4)[...,None]; return small(np.dstack([np.clip(C,0,1),Qa])) # a beam of light stays soft, without a line
def save(q,p,qual=80): from PIL import Image; Image.fromarray((np.clip(q,0,1)*255+.5).astype(np.uint8),'RGBA').save(p,'WEBP',quality=qual,method=6,alpha_quality=85)

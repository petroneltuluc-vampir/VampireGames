# a drawing out of a render and its layers: toon.py in.png in.npz out.png [line width] [flatness] ; flat colours in few tones, ink lines
import sys,cv2,numpy as np; from scipy.ndimage import gaussian_filter as gf, median_filter as mf, label, binary_dilation
im=cv2.imread(sys.argv[1],cv2.IMREAD_UNCHANGED).astype(np.float32); im/=65535. if im.max()>300 else 255.; im=im[...,[2,1,0,3]]; z=np.load(sys.argv[2]); LW=float(sys.argv[4]) if len(sys.argv)>4 else 1.; FL=float(sys.argv[5]) if len(sys.argv)>5 else .02
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); lum=lambda a:a@np.array([.30,.55,.15],np.float32); g=lambda k:np.nan_to_num(z[k].astype(np.float32)); al=im[...,3]; H,W=al.shape
mx=lambda a,f:cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(f,f))); mn=lambda a,f:cv2.erode(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(f,f)))
I=im[...,:3]*al[...,None]+np.array([.10,.05,.08],np.float32)*(1-al[...,None]); I=np.clip(I,0,1).astype(np.float32)
Y0=lum(I); D=g('Diffuse_Color'); hd=ss(.32,.5,lum(D)); hd=gf(hd,2) # bright skin keeps finer detail
J=cv2.bilateralFilter(I,0,.10,3.2*LW); J=cv2.bilateralFilter(J,0,.08,3.2*LW); F1=np.clip(cv2.ximgproc.l0Smooth(J,None,FL,2.),0,1); F2=np.clip(cv2.ximgproc.l0Smooth(cv2.bilateralFilter(I,0,.06,2.*LW),None,FL*.12,2.),0,1); F=F1*(1-hd[...,None])+F2*hd[...,None]
y=lum(F); lev=np.array([.045,.13,.24,.40,.60,.80]); tone=np.array([.035,.105,.21,.34,.54,.76,.93]); e=.012; q=np.full_like(y,tone[0])
for a,b in zip(lev,np.diff(tone)): q+=ss(a-e*(1+a*2),a+e*(1+a*2),y)*b
mixq=.72; Y=q*mixq+y*(1-mixq); R=F*(Y/np.maximum(y,.012))[...,None]; v=lum(R)[...,None]; R=np.clip(v+(R-v)*1.28,0,1)
# metal: gold and steel each in three clean tones
GC=g('Glossy_Color'); srgb=lambda C:np.where(C<=.0031308,C*12.92,1.055*np.power(np.maximum(C,1e-9),1/2.4)-.055); med=lambda a,k:cv2.medianBlur(np.clip(a,0,1).astype(np.float32),k) if k<=5 else cv2.medianBlur((np.clip(a,0,1)*255).astype(np.uint8),k).astype(np.float32)/255
gm=np.stack([med(GC[...,i],5) for i in range(3)],-1); dm=med(lum(D),5); nz_=np.ptp(np.stack([med(D[...,i],5) for i in range(3)],-1),axis=-1)/np.maximum(dm,.004); met=ss(.09,.035,dm)*np.maximum(ss(.052,.085,lum(gm)),ss(.62,.35,nz_)*('-brown' not in sys.argv)); met=med(met,int(2*round(1.5*LW)+1)); met=gf(met,.6); gold=ss(1.35,1.75,gm[...,0]/np.maximum(gm[...,2],1e-3)); gold=gf(med(gold,int(2*round(1.2*LW)+1)),.6)
def tones(v,cols,q,soft):
    v=gf(med(np.clip(v,0,1),int(2*round(5*LW)+1)),1.3*LW); r=np.array(cols[0],np.float32)*np.ones(v.shape+(1,),np.float32)
    for c,t in zip(cols[1:],q): k=ss(t-soft*t,t+soft*t,v)[...,None]; r=r*(1-k)+np.array(c,np.float32)*k
    return r
MS=tones(Y0,[(.050,.045,.085),(.115,.125,.205),(.30,.36,.50),(.80,.84,.92)],[.17,.36,.66],.07); MG=tones(Y0,[(.34,.17,.07),(.70,.43,.13),(.98,.80,.42)],[.20,.52],.08)
redl=ss(1.8,3.0,gf(I[...,0],2)/np.maximum(gf(I[...,1],2)+gf(I[...,2],2),.02)*1.)*ss(.25,.45,gf(I[...,0],2)); MS=MS*(1-redl[...,None])+np.array([.78,.20,.10],np.float32)*redl[...,None]
M=MS*(1-gold[...,None])+MG*gold[...,None]; R=R*(1-met[...,None])+M*met[...,None]
ge=ss(.015,.06,med(lum(g('Emission')),3))[...,None]; R=R*(1-ge)+np.clip(F*1.12,0,1)*ge # what glows keeps its colour
# hair stays black and grey under the red moon
hr=ss(.10,.05,dm)*ss(.12,.07,lum(gm))*0+0; nz_=np.ptp(np.stack([med(D[...,i],5) for i in range(3)],-1),axis=-1)/np.maximum(dm,.004); neu=ss(.55,.25,nz_)*(1-met)*ss(.30,.16,dm); neu=gf(neu,2*LW)*('-brown' not in sys.argv); v=lum(R)[...,None]; R=R*(1-.80*neu[...,None])+v*np.array([.96,.98,1.05],np.float32)*.80*neu[...,None]
# the eyes: nearly as they are, a little brighter, with a clear dark edge
nr=np.zeros_like(al); red=((I[...,0]>.42)&(I[...,1]<.30)&(I[...,2]<.28)&(I[...,0]>2.1*I[...,1])&(al>.9)).astype(np.uint8); red=cv2.morphologyEx(red,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); lab,n=label(red); skin=(cv2.blur((lum(D)>.30).astype(np.float32),(int(38*LW),)*2)); eyes=[]
for i in range(n):
    q=np.argwhere(lab==i+1); 
    if not 12*LW*LW<len(q)<420*LW*LW: continue
    cy,cx=q.mean(0); a=np.ptp(q,axis=0)+1
    if skin[int(cy),int(cx)]>.55 and max(a)<2.6*min(a)+4: eyes.append((len(q),int(cx),int(cy)))
print('eyes',eyes)
if '-eyes' in sys.argv and eyes:
    yy,xx=np.mgrid[0:H,0:W]; er=float(sys.argv[sys.argv.index('-eyes')+1])
    for _,cx,cy in eyes: nr=np.maximum(nr,ss(1.,.62,np.hypot((xx-cx)/(1.55*er),(yy-cy)/er)))
    nr=nr.astype(np.float32); S0=cv2.bilateralFilter(I,0,.05,1.0*LW); S1=np.clip((S0-.02)*1.5,0,1); S1=np.clip(lum(S1)[...,None]+(S1-lum(S1)[...,None])*1.25,0,1); R=R*(1-nr[...,None])+S1*nr[...,None]
# ink: edges in depth, in the direction of the surface, and dark strokes of the picture itself
w=max(1,int(round(1.1*LW))); f=2*w+1; Z=g('Depth')[...,0]; Zf=np.where(al>.5,np.minimum(Z,40.),40.).astype(np.float32); Zf=cv2.medianBlur(Zf,5); dz=mx(Zf,f)-mn(Zf,f); lz=ss(.20,.42,dz)*(al>.3)
N=g('Normal'); Ns=np.stack([cv2.medianBlur(N[...,i],5) for i in range(3)],-1); Ns=cv2.GaussianBlur(Ns,(0,0),1.3*LW); Ns/=np.maximum(np.linalg.norm(Ns,axis=-1,keepdims=True),1e-4); dn=np.sqrt(sum((mx(Ns[...,i],f)-mn(Ns[...,i],f))**2 for i in range(3))); hair=ss(.12,.05,lum(D))*ss(.10,.03,np.ptp(D,axis=-1)); ln=ss(.80,1.25,dn)*.9
B=Y0; s1=1.15*LW; d=gf(B,s1)-.985*gf(B,s1*1.7); lx=ss(-.004,-.022,d)*(al>.8)*ss(.10,.30,gf(B,6*LW))*(1-met) # thin strokes only where it is bright enough
d2=gf(B,.8*LW)-gf(B,2.4*LW); le=ss(-.012,-.05,d2)*nr; ink=np.maximum(lz,np.maximum(ln*(1-nr),np.maximum(lx*.95*(1-nr),le*.8))); m=ink>.42; lab,n=label(m,np.ones((3,3))); c=np.bincount(lab.ravel()); ok=c>int(55*LW*LW); ok[0]=False; ink=ink*binary_dilation(ok[lab],iterations=1); ink=gf(ink,.5)
o=(al>.5).astype(np.float32); out=mx(o,2*int(round(2.2*LW))+1); out=gf(out,.8); body=ss(.25,.75,al); inkc=np.array([.055,.026,.050],np.float32); R=R*(1-ink[...,None])+inkc*ink[...,None]; A=np.maximum(out,body); R=R*body[...,None]+inkc*(1-body[...,None])
o=np.clip(np.concatenate([R[...,::-1],A[...,None]],-1),0,1)*255+.5; cv2.imwrite(sys.argv[3],o.astype(np.uint8)); print('ok')

# the film in numbers: where he walks, how he turns, what the face does, where the camera is.  1 unit = 10 cm, he walks to -z
import math,numpy as np
from actor import ss,rx,ry,rz,nz
FPS=24; T1,T2,T3=8.35,9.95,11.95 # the three sentences begin
NOW=T3+1.90; DARK=NOW+.30; END=16.9; N=int(round(END*FPS))
V=10.; STEP=6.6; TS=STEP/V; Z0=48.; TA=4.55; TB=5.85 # speed, step, start; he brakes from TA to TB
def smooth(x): x=np.clip(x,0,1); return x*x*x*(x*(6*x-15)+10)
def dist(t): # way walked
    t=np.asarray(t,float); u=np.clip((t-TA)/(TB-TA),0,1); return V*np.minimum(t,TA)+V*(TB-TA)*(u-u**3+.5*u**4)
SE=float(dist(99.)); ZS=Z0-SE
def key(K,t): # K: [(time, value)], soft between
    x=np.array([k[0] for k in K],float); y=np.array([k[1] for k in K],float); i=np.clip(np.searchsorted(x,t)-1,0,len(x)-2); u=np.clip((t-x[i])/(x[i+1]-x[i]),0,1); u=u*u*(3-2*u); return y[i]*(1-u)+y[i+1]*u
def wob(t,f,s=0): # soft noise -1..1
    x=t*f+s*17.3; i=np.floor(x); u=x-i; u=u*u*(3-2*u); r=lambda k:np.modf(np.abs(np.sin((k+s*131.7)*127.1)*43758.5453))[0]*2-1; return r(i)*(1-u)+r(i+1)*u
# ---- feet: a list of places where each foot stands
A=.58*STEP
def footfalls():
    L=[]; k=-10
    while True:
        t=k*TS+.2; s=float(dist(t))+A if t>0 else V*t+A
        if t>TA-TS*.35: break
        L.append([t,s,k%2]); k+=1
    a,b=L[-1],L[-2]; L.append([a[0]+TS*1.05,SE+.9,k%2]); L.append([a[0]+TS*2.2,SE-.5,(k+1)%2]); return L
FF=footfalls()
def foot(side,t):
    "side 0 left, 1 right -> way along the path, height, pitch (toe up +)"
    L=[f for f in FF if f[2]==side]; i=max([j for j,f in enumerate(L) if f[0]<=t] or [0]); a=L[i]; b=L[i+1] if i+1<len(L) else None
    if b is None: return a[1],0.,0.
    off=max(a[0]+TS*1.16,b[0]-TS*.86); la=off-a[0]
    if t<off: # stands: heel first, rolls to the toes
        u=(t-a[0])/la; p=.30*(1-ss(0,.16,u)); h=ss(.62,1.,u); far=min(1.,(b[1]-a[1])/(2*STEP)); return a[1]+.55*h*far,.62*h**1.4*far,(p-.62*h)*(far if h>0 else 1)
    u=(t-off)/(b[0]-off); w=smooth(u)*.55+u*.45; far=min(1.,(b[1]-a[1])/(2*STEP)); return (a[1]+.55*far)*(1-w)+b[1]*w,(.62*(1-u)**2+.70*math.sin(math.pi*min(1,u*1.05))**1.3*.8)*far+.12*math.sin(math.pi*u)*(1-far),(-.62*(1-ss(0,.55,u))+.34*ss(.45,.95,u))*far
def ease(t,a,b): return float(smooth((t-a)/(b-a)))
def body(A_,t):
    "bone matrices at time t"
    J=A_.J; s=float(dist(t)); go=1-ease(t,TA+.2,TB+.05); ph=2*math.pi*((t-.2)/(2*TS)) # 0: left heel touches
    D=math.radians; tr=ease(t,6.05,8.35); hd=ease(t,5.95,8.10); breath=math.sin((t-6.)*2*math.pi/3.1)*(1-go)
    rage=key([(0,0),(7.6,0),(8.3,.35),(T1+.4,.55),(T1+1.3,.4),(T2+.1,1.),(T2+1.4,.75),(T3+.1,.9),(T3+.8,.8),(NOW+.1,1.15),(NOW+1.2,.9),(END,.4)],t); shake=rage*np.array([wob(t,11.,1),wob(t,12.5,2),wob(t,10.,3)])
    yP=D(4.*math.cos(ph)*go+9*tr); rP=D(1.7*math.sin(ph)*go); pel=np.array([.32*math.sin(ph)*go+.18*tr,-.36*go-.10+.20*math.cos(2*ph+.5)*go*-1+.06*breath,s])
    turn={'Pelvis':ry(yP)@rz(rP)@rx(D(2.5*go)),'Spine':ry(D(-2.5*math.cos(ph)*go+9*tr))@rz(-rP*.6),'Spine1':ry(D(-2.*math.cos(ph)*go+11*tr))@rx(D(1.5*go-1.2*breath+2.*rage)),'Spine2':ry(D(-2.*math.cos(ph)*go+13*tr))@rz(D(-1.6*tr)-rP*.5)@rx(D(.8*breath*-1+3.2*rage*.8))}
    ny=ry(D(1.5*math.cos(ph)*go+27*hd+.25*shake[0])); np_=rx(D(1.*(1-tr)-3*ease(t,5.6,6.1)*(1-ease(t,6.4,7.4))-1.5*tr+3.*rage+.3*shake[1])); hy=ry(D(1.5*math.cos(ph)*go+43*hd+.4*shake[2])); hp=rx(D(1.5*(1-tr)+1.2*math.cos(2*ph)*go-1.*tr-8.*rage*key([(0,0),(T2,0),(T2+.3,1),(T2+1.5,.3),(T3+.1,.6),(NOW+.2,1.),(END,.8)],t)*.55+.4*shake[1])); hr=rz(D(5.*tr+.4*shake[0]))
    turn['Neck']=ny@np_; turn['Head']=hy@hr@hp
    for sd,sg in(('L_',1),('R_',-1)): # arms hang under the cape; fists rise a little in anger
        sw=math.cos(ph)*(-sg)*go; turn[sd+'Clavicle']=rz(D(sg*(2.+3.*rage)))@ry(D(-sg*2.*breath)); turn[sd+'UpperArm']=rx(D(-9.*sw+4-10*rage))@rz(D(-sg*(25-4*rage))); turn[sd+'Forearm']=rx(D(-16-6*sw*(sw<0)-34*rage))
    T0=A_.fk(turn,np.eye(3),pel); BI=A_.BI; RB=J
    for q,(sd,sg) in enumerate((('L_',1),('R_',-1))): # legs reach for their feet
        fs,fh,fp=foot(q,t); hipR=np.asarray(J[sd+'Thigh'],float); kn=np.asarray(J[sd+'Calf'],float); an=np.asarray(J[sd+'Foot'],float); H=T0[BI[sd+'Thigh']][:3,:3]@hipR+T0[BI[sd+'Thigh']][:3,3]; stand=1-go; ax=an[0]*(.62+.10*stand)
        ank=np.array([ax,an[1]+fh,fs+an[2]]); toe=.8*max(0,-fp); G=ank; d=G-H; l1=np.linalg.norm(kn-hipR); l2=np.linalg.norm(an-kn); L=min(np.linalg.norm(d),(l1+l2)*.9985); u=d/np.linalg.norm(d); a=math.acos(np.clip((l1*l1+L*L-l2*l2)/(2*l1*L),-1,1)); hint=np.array([sg*.10,0,1.]); w=hint-u*(hint@u); w/=np.linalg.norm(w); K=H+(u*math.cos(a)+w*math.sin(a))*l1; An=H+u*L
        def frame(p,q_,h): y=nz(q_-p); x=nz(np.cross(y,h)); return np.stack([x,y,np.cross(x,y)],1)
        Rt=frame(H,K,hint)@frame(hipR,kn,np.array([0,0,1.])).T; Rc=frame(K,An,hint)@frame(kn,an,np.array([0,0,1.])).T
        for n,R,p0,p1 in((sd+'Thigh',Rt,hipR,H),(sd+'Calf',Rc,kn,K),(sd+'Foot',rx(-fp),an,An),(sd+'Toe0',rx(-fp*.4),an,An)): M=np.eye(4); M[:3,:3]=R; M[:3,3]=p1-R@p0; T0[BI[n]]=M
    G=np.eye(4); G[:3,:3]=ry(math.pi); G[2,3]=Z0; return np.einsum('ij,njk->nik',G,T0)
# ---- the face
def vis(L,t0): # list of (time, open, wide, round, snarl)
    return [(t0+a,*b) for a,*b in L]
SP=vis([(-.10,0,0,.0,.2),(.03,.10,0,.75,.2),(.15,.48,.15,0,.40),(.32,.40,.2,0,.40),(.46,.22,.35,0,.45),(.58,.05,.55,0,.60),(.70,.08,.6,0,.62),(.82,.30,.85,0,.70),(1.05,.26,.90,0,.75),(1.25,.10,.6,0,.60),(1.45,.04,.45,0,.55)],T1)+vis([(-.12,.04,.2,.2,.5),(.03,.18,0,.85,.4),(.13,.85,.20,0,.75),(.32,.80,.25,0,.80),(.45,.45,.45,0,.80),(.57,.12,.75,0,.85),(.68,.16,.75,0,.85),(.80,.55,1.,0,1.),(1.10,.58,1.05,0,1.05),(1.42,.34,.8,0,.9),(1.62,.10,.55,0,.65)],T2)+vis([(-.10,.12,.3,0,.6),(.06,.82,.35,0,.85),(.17,.55,.45,0,.8),(.26,.14,0,.95,.35),(.40,.80,.1,.15,.7),(.52,.28,.3,0,.6),(.61,.32,.35,0,.6),(.72,.42,.5,0,.7),(.84,.02,.1,0,.3),(.93,.0,.1,0,.3),(1.03,.55,.4,0,.8),(1.16,1.0,.5,0,1.),(1.40,.85,.5,0,.95),(1.56,.25,.5,0,.7),(1.74,.20,.35,0,.6),(1.88,.26,.35,0,.6),(2.06,1.12,.35,0,1.05),(2.42,1.15,.30,0,1.05),(2.70,.80,0,.55,.7),(2.98,.45,0,.9,.4),(3.20,.22,0,.6,.45),(3.45,.08,.35,.1,.6),(4.9,.06,.35,0,.6)],T3)
SP=[(0,0,0,0,0),(6.6,0,0,0,0)]+SP
def face(t):
    f={k:float(key([(a[0],a[i+1]) for a in SP],t)) for i,k in enumerate(('open','wide','round','snarl'))}; an=ease(t,6.3,8.0); sh=max(f['open']-.35,0)
    f['brow']=.10+.95*an; f['slit']=.10+.30*an*(1-ease(t,T2-.1,T2+.15))+.12*sh; f['wideeye']=.42*ease(t,T2-.05,T2+.15)*(1-.6*ease(t,T2+1.4,T2+1.8))+.30*ease(t,NOW-.05,NOW+.15); f['neck']=min(1.,1.1*f['open']*ease(t,T1,T2)); o_=min(1,f['open']); f['wide']*=.62; f['sad']=an*(1.05-.35*f['round'])+.55*f['wide']+.35*f['snarl']*an; f['down']=an*(.10+.62*o_)*(1-.8*f['round']); f['press']=.35*an*max(0,1-f['open']*6); f['blink']=.95*math.exp(-((t-6.02)/.055)**2)+.95*math.exp(-((t-T2+.22)/.05)**2); f['inner']=0.; return f
# ---- the camera
def cam(t):
    z=Z0-float(dist(t)); go=1-ease(t,TA,TB+.4); k=ease(t,4.9,8.7); k2=ease(t,T1,T3+2.2); a=math.radians(180-41*k-1.5*k2); d=33.-17.2*ease(t,3.6,8.6)-1.4*k2; h=17.6-1.1*k+.3*k2; ph=2*math.pi*(t/.64); hx=.16*math.sin(ph/2)*go+.10*wob(t,.9,5)+.05*wob(t,2.3,6); hy=.10*math.cos(ph)*go+.08*wob(t,.8,7); sk=key([(0,0),(T2-.02,0),(T2+.08,1.),(T2+.6,.25),(T3,.1),(T3+.1,.6),(T3+.6,.2),(NOW,.2),(NOW+.1,1.2),(NOW+.9,.2),(END,0)],t); hx+=.10*sk*wob(t,9.,8); hy+=.10*sk*wob(t,10.,9)
    head=np.array([-.15*k,0,z]); p=head+np.array([-math.sin(a)*d+hx,h+hy,-math.cos(a)*d]); tg=np.array([-.55*k,13.2*(1-k)+16.72*k+.05*k2,z-1.*(1-k)]); tg=tg+np.array([.06*wob(t,1.1,11)+.05*sk*wob(t,11.,12),.05*wob(t,1.2,13)+.06*sk*wob(t,12.,14),0]); fov=39.-12.*ease(t,3.8,8.7)-1.5*k2; return p,tg,fov
def eyes(t): # what he looks at
    p,_,_=cam(t); z=Z0-float(dist(t)); far=np.array([0,20.,z-200.]); k=ease(t,6.1,6.9); aim=p+np.array([.0,-.2,0]); lead=np.array([-40.,16.,z+18.]); w=ease(t,6.9,7.9); return far*(1-k)+(lead*(1-w)+aim*w)*k
if __name__=='__main__':
    print('stands at',ZS,'frames',N,'steps',[(round(a,2),round(b,1),c) for a,b,c in FF]); 
    for t in(0,2,4,5,6,7,8,10,12,14,16): p,g,f=cam(t); print(t,p.round(1),g.round(1),round(f,1),{k:round(v,2) for k,v in face(t).items() if v>.02})

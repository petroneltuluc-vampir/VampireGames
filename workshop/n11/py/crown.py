# Lord Drăculea's crown: dark steel, golden rims and balls, red stones, eight points. metres; origin in the middle of the head at the height of the band, z = front
import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n11/py')
from pk import *
R1,R2=.106,.131; T8=np.pi/4
fl=lambda y:1+1.05*np.asarray(y,float); y0=lambda a:.0065*np.cos(a)
big=lambda a:(np.abs((np.asarray(a)+T8)%(2*T8)-T8)<.45)
def top(a): k=np.abs((np.asarray(a,float)+T8/2)%T8-T8/2); return .015+np.where(big(a),.070,.040)*np.clip(1-k/.37,0,1)**1.12
def el(a,y,o=0.): r=fl(y); return ((R1+o)*r*np.sin(a),y0(a)+y,(R2+o)*r*np.cos(a))
def steel(inner=0):
    def fx(col,flat,ink,um,vm,u,v,seed):
        a=u*2*np.pi; H=top(a)+.022; y=v*H; n=noise(um,vm,.10,31,2,40,1.1); g=noise(um,vm,.03,37,6,90,.5); e=(1-v)*H
        sh=.5+.5*np.cos(a*3+.7)*np.cos(a-.5); c=lin('#4a505c')*(.42+.75*sh+.12*n+.06*g)[...,None]; f=lin('#454b5a')*(.62+.55*ss(.35,.65,sh)+.45*ss(.80,.92,sh))[...,None]; ink=np.zeros_like(ink)
        if inner: return c*.35,f*.45,ink
        k=(a+T8/2)%T8-T8/2; ln=np.minimum(np.abs(np.abs(k)*.115-(e*.42+.0035)),np.abs(y-.037)*1.5+np.where(np.abs(k)<.30,1.,0.)); eng=ss(.0016,.0006,ln)*(y>.035); c=c*(1-.75*eng)[...,None]; f=f*(1-.6*eng)[...,None] # engraved lines that follow the points
        gd=ss(.0032,.0018,e)*(y>.030); G=lin('#e8b850')*(.55+.8*sh)[...,None]; c=c*(1-gd[...,None])+G*gd[...,None]; f=f*(1-gd[...,None])+lin('#f0b840')*(.75+.5*(sh>.6))[...,None]*gd[...,None]; return c,f,ink
    return fx
def goldf(col,flat,ink,um,vm,u,v,seed): n=noise(um,vm,.05,41+seed%4,2,40,1.); q=.5+.5*np.sin(v*2*np.pi+.6); s=.5+.5*np.cos(u*6*np.pi+.7); L=.35+.95*q*(.6+.4*s)+.10*n; c=lin('#e2ac48')*L[...,None]+lin('#fff0c0')*(.55*ss(.80,.98,q*(.7+.3*s)))[...,None]; f=lin('#eeb23c')*(.55+.5*ss(.35,.5,q)+.35*ss(.82,.9,q))[...,None]; return c,f,np.zeros_like(ink)
def gemf(col,flat,ink,um,vm,u,v,seed): # v: 0 at the rim, 1 in the middle; u around
    k=np.abs((u*8)%1-.5)*2; c=lin('#c40a18')*(.35+.9*v*(.7+.3*k))[...,None]+lin('#ff9a90')*(ss(.30,.10,np.hypot((u-.12)*3.,v-.62)))[...,None]; f=lin('#d01020')*(.6+.55*ss(.4,.6,v))[...,None]+lin('#ffb0a0')*(ss(.28,.18,np.hypot((u-.12)*3.,v-.62)))[...,None]; return c,f,np.zeros_like(ink)
def crown(seed=7):
    s=PK(seed); s.ink=False; W=2*np.pi*.12
    def add(gl,*a,**k): p=s.patch(*a,**k); p['gl']=gl; return p
    add(.62,lambda u,v:el(2*np.pi*u,-.022+v*(top(2*np.pi*u)+.022)),W,.10,'metal',(1,1,1),fx=steel(),n=(64,2),N=(192,16),F=None,var=0,imp=1.5)
    add(.35,lambda u,v:el(-2*np.pi*u,-.022+v*(top(2*np.pi*u)+.022),-.0042),W,.10,'metal',(1,1,1),fx=steel(1),n=(64,2),N=(128,8),F=None,var=0,imp=.6)
    def rim(y,r,o=0.): add(.72,lambda u,v:(lambda a,b:(lambda E:(E[0]+r*np.cos(b)*np.sin(a),E[1]+r*np.sin(b),E[2]+r*np.cos(b)*np.cos(a)))(el(a,y,o)))(2*np.pi*u,-2*np.pi*v+np.pi*0),W,2*np.pi*r,'metal',(1,1,1),fx=goldf,n=(40,5),N=(120,12),F=None,var=0,imp=1.6)
    rim(-.022,.0050); rim(.0125,.0036,.0012)
    for i in range(8):
        a=i*T8; b=i%2==0; yt=float(top(a)); c=np.array(el(a,yt+.004,-.001)); R=.0070 if b else .0055
        add(.75,lambda u,v,c=c,R=R:(c[0]+R*np.sin(np.pi*v)*np.sin(2*np.pi*u),c[1]-R*np.cos(np.pi*v),c[2]+R*np.sin(np.pi*v)*np.cos(2*np.pi*u)),2*np.pi*R,np.pi*R,'metal',(1,1,1),fx=goldf,n=(8,5),N=(24,16),F=None,var=0,imp=2.2)
        yg,w,h,d=(.034,.0095,.0145,.0070) if b else (-.0045,.0068,.0068,.0050); C=np.array(el(a,yg,.001)); n_=np.array([np.sin(a)/R1,0,np.cos(a)/R2]); n_/=np.linalg.norm(n_); t_=np.array([n_[2],0,-n_[0]]); up=np.array([0,1.,0])+n_*.12
        def dome(u,v,C=C,n_=n_,t_=t_,up=up,w=w,h=h,d=d): r=np.cos(np.pi/2*np.asarray(v)); q=2*np.pi*np.asarray(u); return [C[j]+t_[j]*w*r*np.cos(q)+up[j]*h*r*np.sin(q)+n_[j]*d*np.sin(np.pi/2*np.asarray(v)) for j in range(3)]
        add(.97,dome,2*np.pi*max(w,h),max(w,h)*1.3,'metal',(1,1,1),fx=gemf,n=(8,3),N=(24,8),F=None,var=0,imp=2.0)
        def ringp(u,v,C=C,n_=n_,t_=t_,up=up,w=w,h=h): q=2*np.pi*np.asarray(u); b_=-2*np.pi*np.asarray(v); r=.0021; return [C[j]+t_[j]*(w+r*np.cos(b_))*np.cos(q)+up[j]*(h+r*np.cos(b_))*np.sin(q)+n_[j]*(.0012+r*np.sin(b_)) for j in range(3)]
        add(.72,ringp,2*np.pi*max(w,h),.013,'metal',(1,1,1),fx=goldf,n=(12,4),N=(32,10),F=None,var=0,imp=1.5)
    return s
LAMPS=[]; WALLS=[]
if __name__=='__main__': s=crown(); print(len(s.P),s.layout(256))

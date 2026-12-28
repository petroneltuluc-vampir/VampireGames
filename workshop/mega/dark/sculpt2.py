# Six alien statues for the dark world. Same tools as sculpt.py
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import numpy as np, sculpt as K
from sculpt import *
def path(p,pts,rs,wave=0,f=9.,k=.05,n=None): # a smooth long limb through points. Returns distance and how far along
    P=A(pts,float); r=A(rs,float); n=n or len(P)*6; t=np.linspace(0,len(P)-1,n); i=np.clip(t.astype(int),0,len(P)-2); f0=(t-i)[:,None]
    g=lambda j:P[np.clip(j,0,len(P)-1)]
    C=.5*((2*g(i))+(-g(i-1)+g(i+1))*f0+(2*g(i-1)-5*g(i)+4*g(i+1)-g(i+2))*f0**2+(-g(i-1)+3*g(i)-3*g(i+1)+g(i+2))*f0**3); R=np.interp(t,np.arange(len(r)),r)
    best=np.full(p.shape[:-1],1e9); s=np.zeros(p.shape[:-1]); L=0
    for a in range(n-1):
        ba=C[a+1]-C[a]; l=np.linalg.norm(ba); h=np.clip(((p-C[a])@ba)/(l*l+1e-9),0,1); d=ln(p-C[a]-h[...,None]*ba)-(R[a]+(R[a+1]-R[a])*h); m=d<best; best=np.where(m,d,best); s=np.where(m,L+h*l,s); L+=l
    if wave: best=best-wave*np.abs(np.sin(s*f*.5))+wave*.5
    return best,s
def claw(F,q,c,d,L,n=3,r=.13,w=.5,drop=.5):
    c=A(c,float); d=A(d,float); d/=np.linalg.norm(d); sd=np.cross(d,[0,1,0]); sd/=np.linalg.norm(sd)+1e-9
    for i in range(n): x=(i-(n-1)/2)*w; a=c+sd*x*.6; F.add(chain(q,[a,a+d*L*.55+sd*x*.6+A((0,.12,0)),a+d*L+sd*x*.75+A((0,-drop,0))],[r*1.25,r,r*.35]),k=.07)
def watcher(p):
    F=Fig(p); q=mir(p)
    F.add(ell(q,(0,4.85,0),(.72,.5,.55))); F.add(cone(q,(0,5.0,0),(0,6.0,-.05),.42,.5),k=.25); F.add(ell(q,(0,6.95,-.05),(1.12,1.25,.72)),k=.3); F.add(cone(q,(.2,7.9,-.1),(1.35,7.75,-.05),.36,.32),k=.2)
    for i in range(5): F.cut(torus(q,(0,6.05+.33*i,.02),[.66,.88,.98,1.0,.92][i],.055,rx=.16,flat=1),.05)
    F.add(box(q,(0,6.8,.66),(.1,1.0,.1),.04),k=.08)
    # legs like those of a bird, three long toes
    F.add(chain(q,[(.5,4.8,0),(1.05,3.1,.85),(.95,1.45,-.75),(1.05,.35,.05)],[.46,.36,.26,.24]),k=.15); F.add(ell(q,(.8,3.95,.42),(.42,.95,.45)),k=.15); F.add(cone(q,(1.05,3.15,.95),(1.1,3.75,1.45),.2,.03),k=.08); F.add(cone(q,(.95,1.5,-.8),(.95,2.1,-1.35),.18,.03),k=.08)
    for x in (-.42,0,.42): F.add(chain(q,[(1.05,.32,.05),(1.05+x*1.1,.3,.85),(1.05+x*1.7,.06,1.55)],[.22,.17,.06]),k=.06)
    # neck and the huge long head
    F.add(chain(q,[(0,7.9,-.1),(0,8.7,.1),(0,9.35,.2)],[.42,.27,.3]),k=.2); v=rot(q-A((0,10.0,.05)),-.28)
    f=ell(v,(0,.25,-.95),(.92,.86,1.75)); f=U(f,ell(v,(0,.1,.15),(.8,.75,.75)),.3); f=U(f,cone(v,(0,-.1,.45),(0,-.85,.72),.52,.2),.25); f=cut(f,ell(v,(.4,.02,.78),(.36,.26,.3),rz=.5),.06); f=cut(f,box(v,(0,-.78,.95),(.16,.02,.2),.01),.03)
    for i in range(4): f=U(f,torus(v,(0,.25,-.55-.42*i),.86-.05*i*i*.35,.09,rx=1.57),.07)
    F.add(f,k=.12); F.add(ell(v,(.39,.02,.66),(.33,.22,.2),rz=.5),GLOW); F.add(ball(v,(0,.55,.72),.13),GLOW); F.add(chain(v,[(0,.8,.55),(0,1.14,-.7),(0,.85,-2.2)],[.06,.09,.05]),GOLD)
    # four arms: two hold up lights, two are folded
    F.add(chain(q,[(1.4,7.72,-.05),(2.65,7.2,.1),(3.05,9.15,.7)],[.34,.25,.17]),k=.15); F.add(cone(q,(2.65,7.2,.1),(2.95,6.65,-.4),.18,.03),k=.08); F.add(ell(q,(3.05,9.4,.75),(.26,.3,.2)),k=.1); F.add(ball(q,(3.1,10.55,.85),.5),GLOW)
    for i in range(4): a=i*1.57+.5; F.add(chain(q,[(3.05+.12*np.cos(a),9.5,.75+.12*np.sin(a)),(3.1+.72*np.cos(a),10.2,.85+.72*np.sin(a)),(3.1+.5*np.cos(a),11.15,.85+.5*np.sin(a))],[.11,.085,.04]),k=.05)
    F.add(chain(q,[(1.05,6.55,-.25),(2.0,5.5,.35),(.45,5.95,1.45)],[.24,.2,.15]),k=.06)
    for i in range(3): F.add(chain(q,[(.45,5.95+.1*(i-1),1.45),(.2,6.3+.12*(i-1),1.6),(.06,6.75+.1*i,1.6)],[.12,.08,.05]),k=.04)
    for c,ax,R in (((2.0,7.45,.03),(.92,-.38,.1),.33),((1.55,6.0,.06),(.62,-.7,.38),.27)): F.add(torus_ax(q,c,A(ax)/np.linalg.norm(ax),R,.08),GOLD)
    F.add(torus(q,(0,5.15,0),.62,.13,flat=.7),GOLD); F.add(box(p,(0,3.5,.62),(.38,1.6,.09),.04,rx=-.06),k=.05); F.add(box(p,(0,3.4,-.6),(.5,1.7,.1),.04),k=.05)
    for i in range(3): d=np.abs(p-A((0,4.3-.75*i,.66+.05*i))); F.add(np.maximum(d[...,0]+d[...,1]*.6-.17,d[...,2]-.13),GLOW)
    plinth(F,p,3.5,2.6); return F
def priest(p):
    F=Fig(p); q=mir(p)
    # a throne that grows out of the ground
    F.add(box(q,(0,1.6,-.6),(2.0,1.7,1.7),.15)); F.add(box(q,(0,5.0,-2.2),(2.1,5.0,.5),.2,rx=.05),k=.15); F.add(box(q,(2.35,2.1,-.1),(.45,2.1,1.9),.15),k=.1); F.add(cone(q,(2.35,4.15,-1.7),(2.35,4.15,1.6),.42,.5),k=.08)
    for i in range(4): F.add(chain(q,[(1.75-.5*i,9.3+.1*i,-2.2),(2.6-.72*i,10.9+.35*i,-2.35),(2.5-.75*i,12.0+.55*i,-1.95)],[.42,.27,.04]),k=.12)
    F.add(torus(q,(2.35,4.18,1.5),.52,.1,rx=1.57),GOLD)
    # body
    F.add(ell(q,(0,4.6,-.6),(1.5,1.2,1.25)),k=.2); F.add(ell(q,(0,6.4,-.75),(1.6,1.7,1.05)),k=.35); F.add(cone(q,(0,7.7,-.8),(1.75,7.65,-.8),.7,.62),k=.25)
    F.add(cone(q,(.8,3.9,-.4),(1.4,4.05,1.9),.8,.58),k=.2); F.add(cone(q,(1.4,4.0,2.0),(1.45,.7,2.1),.56,.4),k=.12); F.add(cone(q,(1.4,4.2,2.2),(1.42,5.0,2.75),.26,.04),k=.1); claw(F,q,(1.45,.45,2.2),(0,0,1),1.1,3,.2,.45,.35)
    F.add(chain(q,[(1.95,7.6,-.75),(3.0,5.9,-.7),(2.4,4.75,1.0)],[.62,.48,.34]),k=.18); F.add(cone(q,(3.0,5.9,-.8),(3.55,6.4,-1.4),.25,.03),k=.1); F.add(ell(q,(2.38,4.72,1.35),(.46,.3,.5)),k=.12)
    for i in range(4): x=2.02+.25*i; F.add(chain(q,[(x,4.78,1.6),(x+.02*(i-1.5),4.78,2.25),(x,4.05,2.5),(x,3.55,2.35)],[.17,.15,.12,.04]),k=.05)
    for i in range(3): F.add(ell(q,(1.9+.22*i,8.0-.3*i,-.8),(.85,.32,.85),rz=-.5),k=.05)
    F.add(torus(q,(1.9,7.95,-.8),.72,.07,rz=-.5),GOLD)
    # head: swollen, with fins, and a beard of tentacles
    v=rot(q-A((0,9.3,-.35)),.14); f=ell(v,(0,.55,-.35),(1.25,1.45,1.35)); f=U(f,ell(v,(0,-.25,.35),(.92,.85,.85)),.3); f=U(f,cone(v,(.1,.35,1.0),(.85,.75,.62),.2,.2),.12)
    for i in range(5): f=U(f,torus(v,(0,.75+.27*i,-.35),[1.3,1.24,1.1,.86,.5][i],.08,rx=-.2),.08)
    for y,z,r in ((.12,.98,.2),(-.2,.98,.13)): f=cut(f,ball(v,(.48-.1*(y<0),y,z+.12),r*1.35),.05)
    F.add(f,k=.2); F.add(ell(v,(.48,.12,.98),(.23,.15,.15),rz=.35),GLOW); F.add(ball(v,(.36,-.22,1.08),.1),GLOW); F.add(ball(v,(.74,-.06,.82),.1),GLOW)
    for i in range(3): F.add(cone(v,(1.0,.3-.35*i,-.2),(2.05-.25*i,.75-.62*i,-.75),.22,.03),k=.15)
    for i in range(5):
        x=.08+.21*i; o=.3*np.sin(i*2.1); d,s=path(q,[(x,8.75-.03*i,.45-.09*i),(x*1.25,8.0,.95-.05*i),(x*1.35+.1,6.9+.1*i,.75),(x*1.1+.2+o,5.9+.25*i,.95),(x+.5*o,5.25+.4*i,1.25),(x+.35-o*.5,5.15+.4*i,1.6)],[.27,.25,.21,.16,.1,.04],.03,16); F.add(d,k=.05)
    F.add(chain(q,[(0,5.0,.72),(0,4.3,1.2),(0,2.2,1.55),(0,.8,1.6)],[.35,.5,.42,.36])+.06*np.sin(p[...,0]*14),k=.1)
    for y,z in ((3.4,1.88),(2.5,2.0),(1.6,2.05)): d=np.abs(p-A((0,y,z))); F.add(np.maximum(d[...,0]*.7+d[...,1]-.24,d[...,2]-.12),GLOW)
    F.add(torus(q,(0,5.1,-.55),1.42,.16,flat=.6),GOLD); plinth(F,p,3.6,3.4); return F
def mantis(p):
    F=Fig(p); q=mir(p)
    d,s=path(q,[(0,3.6,-7.2),(0,3.7,-5.8),(0,3.3,-4.0),(0,3.4,-2.0),(0,3.9,-.4)],[.12,.95,1.5,1.25,.65],.13,5.5,n=26); F.add(d); F.add(cone(q,(.3,3.9,-6.9),(.7,4.5,-8.3),.13,.03),k=.1)
    F.add(chain(q,[(0,3.9,-.5),(0,4.9,1.0),(0,6.6,2.1),(0,7.9,2.7)],[.8,.68,.5,.34]),k=.3); F.add(ell(rot(q-A((0,5.6,1.35)),-.55),(0,0,0),(.8,1.4,.5)),k=.2)
    # wing cases over the back
    F.add(np.maximum(ell(q,(.62,4.55,-3.6),(1.0,.62,3.5),rz=-.35),-(ell(q,(.62,4.25,-3.6),(.95,.55,3.4),rz=-.35))),k=.06); F.add(chain(q,[(.25,4.9,-.7),(.35,5.2,-3.6),(.5,4.6,-6.6)],[.09,.1,.05]),GOLD)
    # head: a wide triangle with great eyes
    v=rot(q-A((0,8.4,3.0)),.2); f=ell(v,(0,.15,0),(1.0,.5,.5)); f=U(f,cone(v,(0,0,.15),(0,-1.0,.45),.5,.2),.25); f=U(f,cone(v,(.08,-.95,.45),(.35,-1.35,.7),.14,.04),.08); F.add(f,k=.15); F.add(ell(v,(1.0,.35,.12),(.42,.62,.46),rz=-.45),GLOW); F.add(chain(v,[(.25,.55,.2),(.7,1.7,.7),(1.5,2.4,.4),(2.0,2.5,-.5)],[.1,.075,.06,.035]),k=.05); F.add(torus(v,(1.0,.35,.12),.5,.08,rx=1.45),GOLD); F.add(ball(v,(0,.42,.45),.13),GLOW)
    # scythes
    F.add(chain(q,[(.6,6.4,2.2),(1.9,6.0,3.0),(2.1,7.6,4.5)],[.4,.38,.34]),k=.15); F.add(chain(q,[(2.1,7.6,4.5),(2.05,6.3,5.3),(1.85,4.7,5.1),(1.6,3.6,4.3)],[.33,.27,.18,.03]),k=.08)
    for i in range(5): t=i/4; F.add(cone(q,(2.05+.02*i,6.2+1.25*t,3.35+1.0*t),(2.0,5.9+1.2*t,3.95+.95*t),.12,.02),k=.05); F.add(cone(q,(2.02-.08*i,6.5-.6*i,5.2-.02*i*i),(1.98-.08*i,6.35-.6*i,4.65-.03*i*i),.11,.02),k=.05)
    F.add(torus_ax(q,(1.35,6.17,2.65),A((.8,-.25,.5))/np.linalg.norm((.8,-.25,.5)),.42,.08),GOLD)
    # four legs
    for z0,z1,z2,h in ((-.3,1.0,2.6,5.2),(-1.3,-3.0,-5.2,5.4)): F.add(chain(q,[(.6,3.8,z0),(2.3,h,z1),(3.0,2.6,(z1+z2)/2),(3.4,.1,z2)],[.42,.27,.21,.12]),k=.12); F.add(cone(q,(2.3,h,z1),(2.55,h+.7,z1-.2),.18,.03),k=.08); F.add(cone(q,(3.35,.3,z2),(3.5,.05,z2+.8),.14,.05),k=.06); F.add(torus_ax(q,(2.72,(h+2.6)*.47,z1+(z2-z1)*.27),A((.22,-.9,.2 if z2>0 else -.3)),.29,.07),GOLD)
    plinth(F,p,3.9,6.6,.45,z=-1.0); return F
def eye(p):
    F=Fig(p); c=A((0,7.1,0)); v=p-c; b=ln(v)-2.55; a=np.arctan2(v[...,0],v[...,1]); r=np.hypot(v[...,0],v[...,1]); front=v[...,2]>0
    F.add(b); lid=np.abs(np.hypot(v[...,0]/2.15,v[...,1]/1.25)-1)*1.1-.17; F.add(np.maximum(lid,np.maximum(np.abs(b)-.3,-v[...,2])),k=.12)
    F.cut(np.maximum(np.hypot(v[...,0]/2.0,v[...,1]/1.12)-1,np.maximum(-b-.22,-v[...,2])),.05)
    e=np.maximum(np.maximum(r-1.02+.05*np.sin(a*14),-v[...,2]),np.abs(b+.14)-.12); F.add(e,GLOW); F.add(np.maximum(np.maximum(np.hypot(v[...,0]/.2,v[...,1]/.86)-1,-v[...,2])*.4,np.abs(b+.08)-.1),DARK); F.add(np.maximum(np.maximum(np.abs(r-1.08)-.05,-v[...,2]),np.abs(b+.1)-.13),GOLD)
    for i in range(6): # veins at the back
        t=i*1.047+.3; F.add(path(p,[c+A((np.cos(t)*2.45,np.sin(t)*2.45,-.5)),c+A((np.cos(t+.4)*1.9,np.sin(t+.4)*1.9,-1.75)),c+A((0,0,-2.6))],[.06,.13,.3])[0],k=.1)
    # five arms grow out of the ground and hold it
    for i in range(5):
        t=i*2*np.pi/5+np.pi/2+np.pi; cs,sn=np.cos(t),np.sin(t); lat=A((-sn,0,cs)); f=lambda R,y,w=0: A((cs*R,y,sn*R))+lat*w; hi=9.4 if i else 5.2
        pts=[f(3.4,-.6),f(2.6,1.2,.25),f(2.1,3.0,-.15),f(3.1,5.2,.1),f(3.0,7.8,.1),f(2.0,9.6,-.2),f(1.0,10.9,.1),f(1.7,11.9,.4)] if sn<.6 else [f(3.4,-.6),f(2.8,1.0,.3),f(2.3,2.6,-.2),f(3.0,4.0,.0),f(2.75,4.9,.6),f(3.4,5.1,1.2)]
        rs=[.95,.8,.62,.55,.46,.36,.24,.06] if sn<.6 else [.95,.75,.55,.42,.27,.05]; d,s=path(p,pts,rs,.05,9.); F.add(d,k=.22)
        for m in range(3): F.add(torus_ax(p,f(2.35-.12*m,1.7+.62*m,.12-.13*m),A((cs*-.25,.97,sn*-.25)),.76-.08*m,.05),GOLD) if m==1 else None
    for i in range(7): t=i*.9+.2; F.add(cone(p,(np.cos(t)*.9,-.2,np.sin(t)*.9),(np.cos(t)*1.0,2.0+1.3*(i%3),np.sin(t)*1.0),.55,.1),k=.4)
    F.add(ell(p,(0,-.35,0),(4.4,1.0,4.4))+.12*N(p,1.6),k=.5); plinth(F,p,3.7,3.7,y=-.1); return F
def alienhead(F,p,c,s,ry,rx=0,rz=0):
    w=rot(p-A(c),rx,ry,rz)/s; v=mir(w); f=ell(v,(0,3.4,-.35),(1.55,3.3,1.75)); f=U(f,ell(v,(0,1.3,.25),(1.15,1.8,1.25)),.4); f=U(f,cone(v,(0,.2,.35),(0,-1.2,.5),.85,.5),.3); f=U(f,cone(v,(0,-1,-.4),(0,-3,-.6),.8,.9),.3)
    f=U(f,cone(v,(.15,2.75,1.35),(1.15,3.35,.75),.27,.3),.2); f=cut(f,ell(v,(.62,2.2,1.38),(.62,.34,.55),rz=.38),.08); f=U(f,cone(v,(0,2.6,1.4),(0,1.1,1.62),.13,.16),.15); f=cut(f,ball(v,(.1,.95,1.75),.09),.05)
    f=U(f,cone(v,(1.0,1.5,.8),(.5,.2,1.05),.2,.12),.2); f=cut(f,box(v,(0,.25,1.45),(.42,.05,.4),.02),.05); f=U(f,ell(v,(0,.05,1.18),(.42,.12,.2)),.08)
    for i in range(4): f=U(f,chain(v,[(.25+.36*i,3.6-.1*i,1.32-.32*i),(.3+.33*i,5.3-.25*i,.85-.3*i),(.12+.15*i,6.6-.2*i,-.3-.2*i)],[.05,.13,.05]),.12)
    F.add(f*s,k=.1); F.add(ell(v,(.62,2.2,1.12),(.5,.2,.26),rz=.38)*s,GLOW); d=np.abs(w-A((0,4.3,1.38))); F.add(np.maximum(d[...,0]*.9+d[...,1]*.55-.26,d[...,2]-.2)*s,GLOW); F.add(torus(v,(0,-.75,.1),1.0,.13,flat=.7)*s,GOLD)
def heads(p):
    F=Fig(p); alienhead(F,p,(0,1.7,-.3),1.42,.0,-.12,.05); alienhead(F,p,(-5.4,.75,1.5),.92,-.35,-.05,-.13); alienhead(F,p,(5.5,-.7,2.0),.98,.45,-.3,.2)
    F.add(ell(p,(0,-.95,.3),(8.6,1.5,5.4))+.25*N(p,1.1),k=.4); return F
def worm(p):
    F=Fig(p); pts=[(-4.4,-1.6,0),(-4.5,1.6,0),(-3.4,5.6,0),(0,8.0,0),(3.4,5.6,.1),(4.5,1.9,0),(5.4,.15,-.3),(7.0,.3,-.5),(8.0,2.4,-.2),(7.7,4.9,.3),(7.4,6.6,1.6),(7.3,7.0,3.0)]; rs=[1.5,1.42,1.3,1.22,1.18,1.12,1.08,1.05,.98,.92,.98,1.12]
    d,s=path(p,pts,rs,.17,4.6,n=80); F.add(d)
    P=A(pts,float)
    for i in range(1,11): # blades along the back
        for t in (0,.33,.66):
            a=P[i]*(1-t)+P[min(i+1,11)]*t; b=(P[min(i+1,11)]-P[i]); b/=np.linalg.norm(b); mid=A((0,3.,0)) if i<6 else A((5.6,5.5,1.5)); o=a-mid; o-=(o@b)*b; o/=np.linalg.norm(o); r=rs[i]*1.02; 
            if a[1]+o[1]*2<.4: continue
            c=a+o*(.25 if i>5 else .2 if t else 0); F.add(cone(p,c+o*r*.75,c+o*(r+1.15)-b*.55,.34,.04),k=.12)
    for x in (0,1): F.add(torus_ax(p,[(-4.5,1.75,0),(4.52,2.0,0)][x],A((.05,1,0)),1.42-.2*x,.13),GOLD)
    # the mouth: round, open, full of teeth
    h=A((7.3,7.0,3.3)); ax=A((-.08,-.05,1.)); ax/=np.linalg.norm(ax); v=p-h; z=v@ax; w=v-z[...,None]*ax; r=ln(w); a=np.arctan2(w[...,1],w[...,0])
    F.add(np.maximum(r-(1.35+.18*z),np.abs(z-.2)-.75),k=.25); F.add(torus_ax(p,h+ax*.95,ax,1.42,.2),k=.08); F.cut(np.maximum(r-1.08,-z-.6),.08); F.add(np.maximum(r-1.0,np.abs(z+.45)-.12),GLOW)
    e1=np.cross(ax,[0,1,0]); e1/=np.linalg.norm(e1); e2=np.cross(e1,ax)
    for i in range(12): t=i*np.pi/6; o=e1*np.cos(t)+e2*np.sin(t); F.add(cone(p,h+ax*.95+o*1.3,h+ax*(1.35 if i%2 else 1.0)+o*.5,.17,.03),k=.05)
    for i in range(4): t=i*np.pi/2+.78; o=e1*np.cos(t)+e2*np.sin(t); F.add(chain(p,[h+o*1.3+ax*.3,h+o*2.2+ax*1.2,h+o*1.7+ax*2.5],[.32,.24,.04]),k=.12); F.add(ball(p,h+(e1*np.cos(t+.78)+e2*np.sin(t+.78))*1.42+ax*.25,.2),GLOW)
    for x,z0 in ((-4.4,0),(4.6,0),(7.0,-.4)): F.add(ell(p,(x,-.55,z0),(2.0 if x<5 else 2.6,.95,2.2))+.14*N(p,1.7),k=.5)
    return F
K.SPEC.clear(); K.SPEC.update({
 'watcher':(watcher,(-5,-2.6,-4.0),(5,12.2,4.0),[],9000),'priest':(priest,(-5,-2.6,-4.8),(5,14.2,4.8),[],11000),'mantis':(mantis,(-5.4,-2.2,-9.4),(5.4,11.6,7.6),[],10500),
 'eye':(eye,(-5.2,-2.9,-5.2),(5.2,12.7,5.2),[],9500),'heads':(heads,(-9.4,-2.3,-6.4),(9.4,12.4,6.6),[],9000),'worm':(worm,(-7.2,-1.5,-3.4),(11.2,10.6,7.4),[],11000)})
if __name__=='__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    with Pool(4) as P:
        for r in P.imap_unordered(K.make,sys.argv[1:] or list(K.SPEC)): print(*r,flush=True)

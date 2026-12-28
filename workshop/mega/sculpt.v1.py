# Six giant statues, sculpted as distance fields and turned into meshes. Units: a standing figure is 10 tall; y up, front = +z
import numpy as np, sys, struct, os
from skimage.measure import marching_cubes
import fast_simplification as fs
from multiprocessing import Pool
A=np.array
def ln(v): return np.sqrt((v*v).sum(-1))
def ball(p,c,r): return ln(p-A(c))-r
def ell(p,c,r,rx=0,rz=0,ry=0):
    q=rot(p-A(c),rx,ry,rz)/A(r); k=ln(q); k2=ln(q/A(r)); return k*(k-1)/np.maximum(k2,1e-6)
def rot(q,rx=0,ry=0,rz=0): # brings a point into the frame of a part that is turned by these angles
    x,y,z=q[...,0],q[...,1],q[...,2]
    if ry: c,s=np.cos(ry),np.sin(ry); x,z=c*x-s*z,s*x+c*z
    if rx: c,s=np.cos(rx),np.sin(rx); y,z=c*y+s*z,-s*y+c*z
    if rz: c,s=np.cos(rz),np.sin(rz); x,y=c*x+s*y,-s*x+c*y
    return np.stack([x,y,z],-1)
def cone(p,a,b,ra,rb): # a limb: a round cone
    a,b=A(a,float),A(b,float); ba=b-a; t=np.clip(((p-a)@ba)/(ba@ba),0,1); return ln(p-a-t[...,None]*ba)-(ra+(rb-ra)*t)
def chain(p,pts,rs,k=.05):
    d=None
    for i in range(len(pts)-1): e=cone(p,pts[i],pts[i+1],rs[i],rs[i+1]); d=e if d is None else U(d,e,k)
    return d
def box(p,c,h,r=.05,rx=0,ry=0,rz=0):
    q=np.abs(rot(p-A(c),rx,ry,rz))-(A(h)-r); return ln(np.maximum(q,0))+np.minimum(q.max(-1),0)-r
def cyl(p,c,r,h,e=.04): # upright
    q=p-A(c); d=np.stack([np.hypot(q[...,0],q[...,2])-r+e,np.abs(q[...,1])-h+e],-1); return ln(np.maximum(d,0))+np.minimum(d.max(-1),0)-e
def torus(p,c,R,r,rx=0,rz=0,flat=1): q=rot(p-A(c),rx,0,rz); return np.hypot(np.hypot(q[...,0],q[...,2])-R,q[...,1]*flat)-r
def U(a,b,k=.2): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def cut(a,b,k=.06): return -U(-a,b,k)
def mir(p): q=p.copy(); q[...,0]=np.abs(q[...,0]); return q
def N(p,f,s=0): # smooth noise
    return (np.sin(p[...,0]*f+s+1.3*np.sin(p[...,1]*f*.7+s))*np.sin(p[...,1]*f*1.1+2*s+np.sin(p[...,2]*f*.8))*np.sin(p[...,2]*f*.9+3*s+np.sin(p[...,0]*f*.6)))
STONE,GOLD,GLOW,DARK=0,1,2,3
class Fig:
    def __init__(s,p): s.p=p; s.d=None; s.parts=[]
    def add(s,d,m=STONE,k=.18):
        if m==STONE: s.d=d if s.d is None else U(s.d,d,k)
        else: s.parts.append((d,m))
    def cut(s,d,k=.06): s.d=cut(s.d,d,k)
    def out(s):
        d=s.d; m=np.zeros(d.shape,np.uint8)
        for e,c in s.parts: w=e<d; d=np.where(w,e,d); m=np.where(w,c,m)
        return d,m
def torso(F,q,big=1.0,lean=0):
    F.add(ell(q,(0,5.15,0),(1.0*big,.62,.72)));  F.add(ell(q,(0,6.05,.02),(.88*big,.95,.62)),k=.3)
    F.add(ell(q,(0,7.3,-.05),(1.36*big,1.12,.82)),k=.35)
    F.add(ell(q,(.6*big,7.6,.6),(.66*big,.5,.4),rz=-.12),k=.12)      # chest
    for i in range(3): F.add(ell(q,(.24*big,6.62-.42*i,.56-.03*i),(.24*big,.19,.16)),k=.06) # stomach
    F.add(ell(q,(.95*big,6.75,.1),(.34*big,.85,.5),rz=.16),k=.15)         # flank
    F.add(cone(q,(.35,8.55,-.1),(1.45*big,8.12,-.05),.42,.38),k=.25)      # shoulder line
    F.add(cone(q,(0,8.1,-.05),(0,8.95,.05),.52,.46),k=.2)                 # neck
def leg(F,q,hip,knee,ank,s=1.0,foot=True,toe=(0,0,1)):
    h,k,a=A(hip,float),A(knee,float),A(ank,float)
    F.add(cone(q,h,k,.66*s,.42*s),k=.22); m=h+(k-h)*.45; F.add(ell(q,m+A((.12,0,.18)),(.42*s,1.0*s,.42*s)),k=.15)
    F.add(ell(q,k+A((0,.05,.2)),(.34*s,.36*s,.26*s)),k=.1); F.add(cone(q,k,a,.42*s,.25*s),k=.12); c=k+(a-k)*.32; F.add(ell(q,c+A((.04,0,-.16)),(.38*s,.82*s,.4*s)),k=.14)
    if foot: t=A(toe,float); F.add(cone(q,a+A((0,-.2,0)),a+t*.95*s+A((0,-.36,0)),.32*s,.22*s),k=.15); F.add(cone(q,a+A((0,-.25,0)),a-t*.25*s+A((0,-.32,0)),.3*s,.26*s),k=.1)
def arm(F,q,sh,el,wr,s=1.0,hand=True):
    a,b,c=A(sh,float),A(el,float),A(wr,float)
    F.add(ball(q,a,.56*s),k=.2); F.add(cone(q,a,b,.42*s,.33*s),k=.15); F.add(ell(q,a+(b-a)*.55+A((0,0,.14)),(.34*s,.55*s,.32*s)),k=.12); F.add(cone(q,b,c,.36*s,.22*s),k=.1); F.add(ball(q,b+(c-b)*.28,.37*s),k=.12)
    if hand: d=(c-b)/np.linalg.norm(c-b); F.add(ell(q,c+d*.28*s,(.3*s,.33*s,.3*s)),k=.1)
def fist(F,q,c,ax,s=1.0): # fingers around a shaft that runs along ax
    c=A(c,float); ax=A(ax,float); ax/=np.linalg.norm(ax)
    F.add(ball(q,c,.33*s),k=.08)
    for i in range(4): F.add(torus_ax(q,c+ax*(.27-.18*i)*s,ax,.24*s,.1*s),k=.03)
def torus_ax(q,c,ax,R,r): v=q-A(c); h=v@ax; return np.hypot(ln(v-h[...,None]*ax)-R,h)-r
def plinth(F,p,w,d,h=.55,y=0,x=0,z=0): F.add(box(p,(x,y-h*.5,z),(w,h*.5,d),.05),k=.02); F.add(box(p,(x,y-h*1.5,z),(w*1.14,h*.5,d*1.14),.05),k=.02); F.add(box(p,(x,y-h*3,z),(w*1.3,h,d*1.3),.05),k=.02); F.add(box(p,(x,y-h*.5,z),(w+.05,.09,d+.05),.02),GOLD)
def face(F,q,c,s=1.0,beard=0,rx=0): # q may be mirrored. A stern stone face
    c=A(c,float); v=rot(q-c,rx)/s
    f=ell(v,(0,.1,0),(.66,.84,.76)); f=U(f,ell(v,(0,-.42,.16),(.46,.46,.52)),.2); f=U(f,ell(v,(.36,-.12,.42),(.2,.16,.2)),.12) # skull, jaw, cheeks
    f=U(f,box(v,(.24,.2,.62),(.26,.07,.12),.05,rz=-.16),.1); f=cut(f,ell(v,(.27,.03,.78),(.17,.11,.2)),.06); f=U(f,ell(v,(.27,.02,.58),(.14,.075,.1)),.03) # brow, eye hollow, eye
    f=U(f,cone(v,(0,.2,.7),(0,-.16,.92),.075,.12),.06); f=U(f,ball(v,(.1,-.17,.8),.08),.05); f=U(f,ell(v,(0,-.4,.68),(.22,.055,.1)),.04); f=U(f,ell(v,(0,-.52,.66),(.18,.06,.1)),.04); f=cut(f,box(v,(0,-.455,.8),(.2,.012,.12),.01),.02); f=U(f,ell(v,(0,-.76,.56),(.2,.14,.16)),.08)
    if not beard: f=U(f,ell(v,(.68,-.02,-.02),(.07,.2,.14)),.05)
    F.add(f*s,k=.1)
    if beard:
        b=None
        for i in range(5): e=cone(v,(.1*i+.02,-.5+.06*i,.62-.1*i),(.07*i,-1.5-beard+.16*i,.52-.05*i),.17,.07); b=e if b is None else U(b,e,.05)
        F.add(b*s,k=.05); F.add(ell(v,(.16,-.33,.76),(.2,.07,.1),rz=-.3)*s,k=.04)
# ---------------------------------------------------------------- the six
def minotaur(p):
    F=Fig(p); q=mir(p); big=1.28
    torso(F,q,big); F.add(ell(p,(0,8.25,-.45),(1.3,.8,.75)),k=.3)
    leg(F,q,(.72,5,0),(1.05,2.75,.32),(1.15,.75,-.12),1.22,foot=False)
    hoof=cone(q,(1.15,.75,-.1),(1.22,.26,.22),.3,.5); F.add(hoof,k=.12); F.add(box(q,(1.22,.02,.25),(.8,.2,.8),.05),k=.02); F.cut(box(q,(1.24,.25,.72),(.035,.4,.35),.02)); 
    for i in range(5): F.add(cone(q,(1.15+.3*np.cos(i*1.3),1.25,-.12+.3*np.sin(i*1.3)),(1.18+.5*np.cos(i*1.3),.62,.05+.46*np.sin(i*1.3)),.16,.05),k=.06) # fur above the hooves
    # head
    h=(0,9.35,.42); v=rot(q-A(h),.18)
    f=ell(v,(0,.2,-.12),(.62,.6,.72)); f=U(f,cone(v,(0,.02,.25),(0,-.42,1.05),.5,.36),.18); f=U(f,ell(v,(.2,-.5,1.16),(.24,.2,.22)),.08); f=cut(f,ell(v,(.2,-.45,1.38),(.09,.07,.12)),.04); f=cut(f,box(v,(0,-.68,1.2),(.36,.025,.35),.02),.03)
    f=U(f,cone(v,(.1,.32,.45),(.46,.26,.36),.12,.12),.08); f=cut(f,ell(v,(.36,.1,.56),(.13,.08,.14)),.05); f=U(f,cone(v,(.6,.28,-.1),(1.08,.12,-.12),.16,.05),.06)
    for i in range(6): f=U(f,cone(v,(.05+.12*(i%3),.62-.08*(i%2),.35-.2*(i//3)),(.03+.13*(i%3),.3-.1*(i%2),.62-.1*(i//3)),.13,.04),.04) # forelock
    F.add(f,k=.16); F.add(ball(v,(.36,.1,.5),.085),GLOW)
    F.add(chain(v,[(.42,.55,-.02),(1.0,.7,0),(1.5,1.05,.14),(1.68,1.6,.34),(1.52,2.12,.5)],[.25,.23,.19,.13,.03]),k=.08); F.add(torus_ax(v,(.86,.66,0),A((.96,.27,0))/ln(A((.96,.27,0))),.23,.06),GOLD)
    F.add(torus(v,(0,-.75,1.32),.17,.045,rx=1.45),GOLD)
    for i in range(7): F.add(cone(q,(.12+.16*i,9.2-.16*i,-.25-.02*i),(.2+.2*i,8.0-.1*i,-.86),.3,.08),k=.07) # mane
    # belt and cloth
    F.add(torus(q,(0,5.45,0),1.0,.17,flat=.7),GOLD); F.add(cyl(p,(0,5.45,1.02),.34,.34),STONE,.02); F.add(torus(p,(0,5.45,1.1),.27,.08,rx=1.57),GOLD)
    F.add(box(p,(0,4.1,.78),(.62,1.3,.17),.05,rx=-.06)+.05*np.sin(p[...,0]*9),k=.05); F.add(box(p,(0,4.1,-.72),(.75,1.3,.18),.05)+.05*np.sin(p[...,0]*9),k=.05)
    F.add(box(p,(0,2.95,.86),(.62,.09,.13),.03),GOLD)
    # right side: the axe stands on the ground; left side: a fist
    ax=3.45; arm(F,p,(1.95,8.05,0),(2.85,6.6,.1),(3.3,6.4,.9),1.2,hand=False); F.add(cone(p,(2.85,6.6,.1),(ax,6.6,1.25),.42,.3),k=.12); fist(F,p,(ax,6.6,1.35),(0,1,0),1.35)
    F.add(cone(p,(ax,-.1,1.35),(ax,10.9,1.35),.2,.2),k=.03); F.add(ball(p,(ax,11.1,1.35),.26),GOLD)
    b=p-A((ax,9.7,1.35)); r=np.abs(b[...,0]); w=.32+.62*np.clip(r/1.5,0,1)**1.6; bl=np.maximum(np.abs(b[...,1])-w*1.35,np.maximum(np.hypot(r-.25,b[...,1])-1.62,np.abs(b[...,2])-np.maximum(.2*(1-r/2.4),.075))); F.add(bl*.8,k=.03)
    F.add(np.maximum(np.abs(np.hypot(r-.25,b[...,1])-1.25)-.05,np.maximum(np.abs(b[...,1])-w*1.2,np.abs(b[...,2])-.17)),GOLD)
    for y in (3.2,8.4): F.add(torus(p,(ax,y,1.35),.18,.07),GOLD)
    arm(F,p,(-1.95,8.05,0),(-2.6,6.35,-.1),(-2.45,4.75,.5),1.22,hand=False); fist(F,p,(-2.42,4.5,.6),(.2,.1,1),1.4)
    for x,y,z in ((-2.5,5.25,.35),(-2.2,7.25,-.02)): F.add(torus_ax(p,(x,y,z),A((.05,-.98,.2) if y<6 else (-.36,-.93,-.05)),.42 if y<6 else .46,.1),GOLD)
    F.add(torus_ax(p,(2.2,7.3,.05),A((.36,-.93,.05)),.46,.1),GOLD)
    plinth(F,p,4.1,2.5); return F
def knight(p):
    F=Fig(p); q=mir(p); torso(F,q,1.12)
    leg(F,q,(.6,5,0),(.88,2.75,.12),(.98,.55,-.02),1.08,toe=(.25,0,.97))
    # plates: breastplate, skirt, greaves, shoulders
    F.add(ell(q,(0,7.35,.02),(1.5,1.18,.98)),k=.05); F.add(np.maximum(ell(q,(0,7.35,.02),(1.56,1.24,1.04)),np.abs(q[...,0]-.02)-.07),k=.04)
    F.add(torus(q,(0,6.42,.02),1.03,.12,flat=.8),GOLD); F.add(torus(q,(0,5.62,0),1.06,.13,flat=.7),GOLD)
    for i in range(4): r=1.02+.17*i; y=5.45-.36*i; d=np.maximum(np.abs(np.hypot(q[...,0]*.9,q[...,2]*1.12)-(r+(y-q[...,1])*.28))-.07,np.abs(q[...,1]-y)-.23); F.add(d*.8,k=.02)
    F.add(box(p,(0,3.9,1.36),(.46,1.5,.07),.03,rx=-.05),k=.03); F.add(box(p,(0,2.55,1.44),(.46,.07,.1),.02),GOLD)
    d=np.abs(p-A((0,4.1,1.42))); F.add(np.maximum(d[...,0]+d[...,1]*.6-.26,d[...,2]-.1),GOLD)
    F.add(cone(q,(.9,2.5,.2),(.98,.75,.1),.5,.36),k=.04); F.add(ell(q,(.88,2.85,.42),(.38,.42,.24)),k=.04); F.add(torus_ax(q,(.9,2.35,.18),A((.04,-1,-.05)),.47,.07),GOLD)
    for i in range(3): F.add(ell(q,(1.72+.1*i,8.2-.3*i,-.02),(.86-.04*i,.42,.82-.06*i),rz=-.42),k=.03)
    F.add(torus(q,(1.86,8.12,-.02),.6,.07,rz=-.42),GOLD); F.add(cone(q,(1.5,8.5,0),(2.2,9.25,-.12),.2,.04),k=.06)
    for i in range(3): F.add(torus(q,(0,7.0-.3*i,.02),1.3-.09*i,.075,flat=.6),k=.03) # bands of the belly plate
    F.add(cone(q,(2.0,7.55,.35),(2.08,6.75,.7),.5,.42),k=.03); F.add(torus_ax(q,(2.03,7.2,.5),A((.08,-.9,.42)),.47,.07),GOLD); F.add(cone(q,(2.35,6.55,.35),(2.75,6.75,-.05),.26,.03),k=.05) # arm plates, spike at the elbow
    F.add(torus_ax(q,(1.25,6.42,1.52),A((-.68,-.06,.73)),.42,.07),GOLD)
    # helmet: a visor with a glowing slit, a crest
    h=(0,9.45,.1); v=q-A(h); f=ell(v,(0,.12,0),(.72,.8,.8)); f=U(f,cyl(v,(0,-.25,.05),.7,.5,.2),.08); f=U(f,np.maximum(np.abs(v[...,0])*.75+np.abs(v[...,2]-.02)-.9,np.abs(v[...,1]+.34)-.33),.2); f=U(f,cyl(v,(0,-.72,0),.72,.14),.05); f=U(f,box(v,(0,-.05,.8),(.05,.7,.12),.04,rx=-.08),.05); f=cut(f,box(v,(.34,.12,.72),(.3,.07,.4),.02,rz=.14),.03)
    for i in range(4): f=cut(f,box(v,(.14+.12*i,-.38,.85),(.03,.18,.3),.01),.02)
    F.add(f,k=.06); F.add(ell(v,(.3,.12,.56),(.26,.08,.12),rz=.14),GLOW); F.add(np.maximum(np.abs(ell(v,(0,.12,0),(.74,.82,.82)))-.05,np.abs(v[...,1]-.32)-.07),GOLD)
    a=np.arctan2(v[...,1]-.1,-v[...,2]); r=np.hypot(v[...,1]-.1,v[...,2]); cr=np.maximum(np.abs(v[...,0])-.1,np.maximum(np.abs(r-1.05)-.34-.05*np.sin(a*22),-(v[...,1]+.25*0-.0)*.5+np.where(v[...,2]>.45,v[...,2]-.45,0)-.12)); F.add(cr*.8,k=.03)
    # cape: hangs from the shoulders, folds, spreads on the ground
    y=p[...,1]; t=np.clip((8.5-y)/8.5,0,1); an=np.arctan2(p[...,0],-(p[...,2]+.05)); R=1.25+1.55*t**1.25+(.05+.2*t)*np.sin(an*11+1.2*np.sin(y*.5))+.1*np.sin(an*4+y*.45); ra=np.hypot(p[...,0]*.92,p[...,2]+.05); lim=np.abs(an)-(1.42+.2*t)
    c=np.maximum(np.maximum(np.abs(ra-R)-.17,lim*ra),np.maximum(y-8.55,-.05-y)); F.add(c*.62,k=.05)
    F.add(np.maximum(np.maximum(np.abs(ra-R)-.22,lim*ra),np.abs(y-.42)-.1)*.62,GOLD); F.add(cone(q,(1.0,8.45,.55),(1.5,8.55,-.5),.16,.2),k=.08); F.add(ball(q,(.98,8.4,.62),.2),GOLD); F.add(cone(p,(-.95,8.38,.66),(.95,8.38,.66),.07,.07),GOLD)
    # the sword, tip in the ground, both hands on the hilt
    Z=2.15; s=p-A((0,0,Z)); w=.56-.12*np.clip((5.3-y)/5.3,0,1); bl=np.maximum(np.abs(s[...,0])/w-1,-1)*.3; blade=np.maximum(np.maximum(np.abs(s[...,0])-w,np.abs(s[...,2])-np.maximum(.17*(1-np.abs(s[...,0])/w)+.08,.06)),np.maximum(y-5.4,-.6-y)); F.add(blade*.85,k=.02); F.add(np.maximum(np.abs(s[...,0])-.08,np.maximum(np.abs(s[...,2])-.29,np.maximum(y-5.2,1.2-y))),GOLD)
    F.add(chain(q,[(0,5.45,Z),(.85,5.5,Z),(1.25,5.3,Z)],[.2,.17,.13]),GOLD); F.add(cone(p,(0,5.4,Z),(0,7.0,Z),.15,.15),k=.03); F.add(ball(p,(0,7.12,Z),.27),GOLD)
    arm(F,q,(1.78,8.0,.05),(2.05,6.5,.75),(.62,6.35,1.95),1.08,hand=False); F.add(cone(q,(2.0,6.52,.8),(1.0,6.38,1.72),.46,.38),k=.03); F.add(ell(q,(2.12,6.5,.62),(.38,.4,.36)),k=.04)
    fist(F,p,(0,6.55,Z),(0,1,0),1.3); fist(F,p,(0,6.02,Z),(0,1,0),1.2); F.add(cone(q,(.95,6.38,1.75),(.2,6.3,Z),.3,.26),k=.08)
    plinth(F,p,3.1,3.1,z=0); return F
def oracle(p):
    F=Fig(p); q=mir(p); y=p[...,1]; t=np.clip((8.3-y)/8.3,0,1); an=np.arctan2(p[...,0],p[...,2]); R=1.12+1.35*t**1.5+(.03+.17*t)*np.sin(an*13+.9*np.sin(y*.6))+.06*np.sin(an*5+y); ra=np.hypot(p[...,0]*.94,p[...,2]*1.12)
    F.add(np.maximum(ra-R,np.maximum(y-8.3,-.05-y))*.7); F.add(ell(q,(0,8.0,-.05),(1.55,.75,.95)),k=.3); F.add(torus(p,(0,5.9,0),1.33,.1,flat=.7),GOLD)
    F.add(box(p,(0,3.4,1.72),(.42,2.35,.08),.03,rx=-.2),k=.05); 
    for i in range(6): d=np.abs(p-A((0,5.2-.72*i,1.38+.145*i*1.02))); F.add(np.maximum(d[...,0]*.8+d[...,1]-.2,d[...,2]-.13),GOLD if i%2 else GLOW)
    # hood: deep, with two lights inside
    v=q-A((0,9.3,.15)); h=ell(v,(0,.1,-.12),(.95,1.12,1.02)); h=U(h,cone(v,(0,.6,-.2),(0,1.05,-.75),.55,.12),.25); h=U(h,cone(v,(.62,.5,.55),(.7,-1.0,.62),.26,.34),.2); h=U(h,cone(v,(0,1.0,.5),(.6,.55,.6),.24,.26),.15); h=cut(h,ell(v,(0,-.12,.85),(.56,.86,.95)),.1); F.add(h,k=.15); F.add(ell(v,(0,-.1,.05),(.5,.7,.5)),DARK); F.add(ell(v,(.19,.08,.5),(.11,.05,.1),rz=.25),GLOW)
    F.add(np.maximum(np.abs(np.hypot(v[...,0]/.66,(v[...,1]+.1)/.98)-1)*.6-.045,np.abs(v[...,2]-.86)-.14),GOLD)
    # wide sleeves, open hands, and the light between them
    F.add(chain(q,[(1.5,7.9,.05),(1.95,6.75,.7),(1.05,6.55,2.05)],[.5,.62,.72]),k=.2); F.add(cone(q,(1.75,6.4,.9),(1.15,5.5,1.85),.4,.18),k=.25); F.cut(cone(q,(1.25,6.55,1.75),(.85,6.5,2.6),.4,.62),.05); F.add(torus_ax(q,(1.0,6.54,2.12),A((-.56,-.1,.82)),.74,.07),GOLD)
    F.add(cone(q,(1.4,6.55,1.4),(.8,6.5,2.35),.3,.2),k=.1); F.add(ell(q,(.62,6.42,2.55),(.36,.16,.4),rz=.5),k=.1)
    for i in range(4): F.add(chain(q,[(.62+.12*(i-1),6.42,2.75),(.66+.2*(i-1),6.62,3.08+.03*i),(.55+.2*(i-1),6.98,3.16)],[.11,.09,.055]),k=.05)
    F.add(ball(p,(0,7.35,2.7),.62),GLOW); F.add(torus(p,(0,7.35,2.7),.86,.045,rx=.5,rz=.3),GOLD); F.add(torus(p,(0,7.35,2.7),.98,.04,rx=-.7,rz=-.4),GOLD)
    F.add(cone(q,(0,4.2,-2.6),(0,.0,-3.1),.2,.7),k=.8)
    plinth(F,p,3.0,3.0); return F
def sphinx(p):
    F=Fig(p); q=mir(p); s=1.0 # a lion that lies down, head at +z. Its back is about 5 high
    F.add(ell(q,(0,3.0,-1.4),(1.75,1.75,3.6)),k=.3); F.add(ell(q,(0,3.4,1.5),(1.75,2.1,1.7)),k=.5); F.add(ell(q,(.55,3.5,2.7),(.85,1.0,.55)),k=.2)
    F.add(ell(q,(1.55,2.0,-3.6),(.95,1.75,1.6)),k=.25); F.add(cone(q,(1.95,.55,-3.6),(2.15,.45,-1.2),.55,.42),k=.2); F.add(ell(q,(2.2,.4,-.75),(.55,.42,.75)),k=.12)
    F.add(cone(q,(1.35,2.6,1.6),(1.4,.75,1.7),.85,.62),k=.25); F.add(cone(q,(1.4,.68,1.5),(1.4,.55,5.4),.62,.5),k=.2); F.add(ell(q,(1.4,.5,5.8),(.66,.5,.8)),k=.12)
    for i in range(4): F.add(ell(q,(1.02+.26*i,.38,6.42),(.15,.3,.36)),k=.05)
    F.add(torus_ax(q,(1.4,.6,4.7),A((0,0,1.)),.55,.1),GOLD)
    F.add(chain(p,[(.3,2.0,-5.0),(1.5,.8,-5.7),(2.6,.5,-4.6),(2.9,.45,-2.8),(2.8,.55,-1.9)],[.34,.3,.26,.24,.42]),k=.15)
    F.add(cone(q,(0,4.4,1.9),(0,6.2,2.2),.95,.62),k=.35); face(F,q,(0,7.25,2.45),1.18)
    # headdress: a striped cloth and a high crown
    v=q-A((0,7.3,2.2)); st=.05*np.sin(v[...,1]*13); c=np.maximum(ell(v,(0,.12,-.2),(1.12,1.15,1.0)),v[...,2]-.45); F.add(c-st*.4,k=.05); w=np.maximum(np.abs(v[...,0]-.92-(-v[...,1])*.16)-.3,np.maximum(np.abs(v[...,2]-.18)-.42,np.maximum(v[...,1]-.55,-2.0-v[...,1]))); F.add(w*.8-.04-st*.6,k=.12); F.add(ell(v,(0,-.7,-.75),(.8,1.7,.6)),k=.2)
    F.add(np.maximum(np.abs(ell(v,(0,.12,-.2),(1.14,1.17,1.02)))-.05,np.maximum(np.abs(v[...,2]-.4)-.1,-v[...,1]+.1)),GOLD); F.add(cone(v,(0,.85,.55),(0,1.45,.72),.16,.06),GOLD); F.add(ball(v,(0,1.0,.72),.16),GLOW); F.add(torus(q,(0,5.2,2.05),.95,.16,rx=.12,flat=.8),GOLD)
    F.add(np.maximum(cyl(v,(0,1.3,-.2),.72,.55),-(v[...,1]-.8)),k=.06)
    # wings: raised, three rows of feathers
    for i in range(9):
        t=i/8; a=.25+1.15*t; L=5.6-2.3*t*t; b=A((1.5,4.0,.6-.35*i*.55)); tip=b+A((1.25+.45*t,np.cos(a)*L*.95,-np.sin(a)*L)); 
        u=q-b; d=tip-b; l=np.linalg.norm(d); d=d/l; h=u@d; e=u-h[...,None]*d; n=A((.93,-.2,.3)); n=n-(n@d)*d; n/=np.linalg.norm(n); m=np.cross(d,n); W=.46*np.sqrt(np.clip(1-(np.clip(h/l,0,1)-.45)**2*1.5,.05,1)); f=np.maximum(np.hypot(np.maximum(np.abs(e@m)-W*.6,0),(e@n)*1.5+.0)-W*.42,np.maximum(h-l+.4*np.abs(e@m),-h)); F.add(f*.75,k=.05)
    F.add(chain(q,[(1.3,3.9,1.1),(2.0,6.2,1.0),(2.75,8.9,.2)],[.6,.42,.2]),k=.15); F.add(cone(q,(2.0,6.2,1.12),(2.72,8.8,.36),.12,.07),GOLD)
    plinth(F,p,3.5,7.0,.45); return F
def giant(p): # half out of the ground: the head, a shoulder, and two hands
    F=Fig(p); q0=p.copy(); v=rot(p-A((0,2.6,0)),-.32,0,.16); q=mir(v)
    face(F,q,(0,0,0),3.3,beard=.35); F.add(cone(q,(0,-3.0,-.6),(0,-5,-1.4),2.0,2.4),k=.5); F.add(ell(q,(2.6,-4.4,-1.5),(3.0,1.7,2.2)),k=.6)
    F.add(torus(q,(0,1.55,-.15),2.32,.3,rx=-.12,flat=.62),GOLD)
    for i in range(11): a=i/10*np.pi-np.pi/2; x,z=2.32*np.sin(a),2.32*np.cos(a)-.15; F.add(cone(v,(x,1.75,z),(x*1.12,3.5 if i%2 else 2.8,z*1.12),.36,.09),k=.05)
    for i in range(6): F.add(chain(q,[(2.0,1.3-.1*i,.5-.5*i),(2.7,-.6,.4-.55*i),(2.5,-2.6,.4-.5*i)],[.5,.5,.25]),k=.1) # hair
    e=ell(q,(.88,.1,1.98),(.36,.17,.2)); F.add(e,GLOW)
    def hand(c,ry,s,m):
        w=rot(p-A(c),0,ry); w=w/s; w[...,0]*=m
        G=cone(w,(0,-3,-.2),(0,.4,0),.85,.72); G=U(G,box(w,(0,1.5,.05),(1.0,.95,.42),.35),.3)
        for i in range(4): x=-.78+.52*i; L=[1.0,1.18,1.1,.85][i]; G=U(G,chain(w,[(x,2.2,.05),(x*1.18,2.2+L,.3),(x*1.22,2.2+L*1.65,.95),(x*1.15,2.2+L*1.7,1.5)],[.29,.27,.24,.17]),.06)
        G=U(G,chain(w,[(.8,.75,.15),(1.55,1.3,.65),(1.6,1.95,1.2)],[.36,.3,.2]),.1); F.add(G*s,k=.05); F.add(torus(w,(0,-.4,-.03),.82,.14)*s,GOLD)
    hand((-6.2,.6,2.4),-.25,1.45,1); hand((6.4,-1.1,3.2),.5,1.3,-1)
    g=ell(p,(0,-.9,.2),(8.6,1.5,6.0))+.25*N(p,1.1); F.add(g,k=.35); return F
def titan(p): # stands with his legs far apart and carries the globe of his world
    F=Fig(p); q=mir(p); dy=A((0,.55,0)); r=q-dy; torso(F,r,1.25)
    leg(F,r,(.75,5,0),(2.15,2.95,.42),(3.15,.3,-.05),1.2,toe=(.42,0,.9))
    F.add(torus(r,(0,5.4,0),1.12,.18,flat=.6),GOLD)
    for i in range(9): a=(i/8-.5)*3.0; F.add(box(r,(1.05*np.sin(abs(a))*1.05,4.6,.92*np.cos(a)),(.2,.85,.07),.03,ry=-abs(a)),k=.03)
    face(F,r,(0,9.0,.62),.95,beard=.5,rx=.42); F.add(ell(r,(0,9.2,.1),(.75,.8,.75)),k=.15)
    F.add(torus(r,(0,9.42,.42),.7,.09,rx=.45),GOLD)
    arm(F,r,(1.85,8.15,-.1),(3.0,9.05,.1),(2.35,10.55,-.05),1.18,hand=False)
    for i in range(4): F.add(chain(r,[(2.3,10.6,-.3+.22*i),(2.35,11.05,-.45+.32*i),(2.05,11.6,-.5+.36*i)],[.22,.17,.11]),k=.08)
    F.add(ball(r,(2.3,10.6,-.05),.36),k=.1); F.add(torus_ax(r,(2.55,10.1,0),A((-.4,.92,-.1)),.33,.1),GOLD); F.add(torus_ax(r,(2.45,8.62,0),A((.78,.62,.1)),.5,.1),GOLD)
    c=A((0,12.65,-.15)); b=ball(r,c,2.75); w=rot(p-dy-c,.35,0,.4); la=np.arctan2(w[...,0],w[...,2]); land=N(w,1.25,.7)+.5*N(w,2.6,2.); b=b-.1*np.clip(land*6,0,1); F.add(b*.9,k=.04)
    F.add(torus(w,(0,0,0),2.8,.13),GOLD); F.add(torus(w,(0,0,0),2.8,.09,rx=np.pi/2),GOLD); F.add(torus(w,(0,0,0),3.55,.1,rx=.42,rz=.2),GOLD)
    for x in (-3.3,3.3): plinth(F,p,1.25,1.75,.42,y=.42,x=x,z=.15)
    return F
SPEC={ # field, box, a few pieces that have broken off, triangles near and far
 'minotaur':(minotaur,(-6.0,-2.6,-3.6),(6.0,12.0,4.0),[(-4.55*0+1.5,11.95,1.0,.0)],9500),
 'knight':(knight,(-4.4,-2.6,-4.4),(4.4,11.3,4.4),[],10500),
 'oracle':(oracle,(-4.2,-2.6,-4.4),(4.2,11.0,4.4),[],8500),
 'sphinx':(sphinx,(-5.2,-2.2,-9.4),(5.2,10.4,9.4),[],10500),
 'giant':(giant,(-9.6,-2.2,-7),(9.6,9.6,7.4),[],9500),
 'titan':(titan,(-5.4,-1.6,-4.2),(5.4,16.9,4.2),[],10500)}
def field(name,P):
    f=SPEC[name][0](P); d,m=f.out(); w=.028*N(P,2.1,1.)+.014*N(P,5.3,2.)
    ck=np.abs(N(P,.62,4.)+.35*N(P,1.9,1.)); d=np.where(m==0,d-w+.055*np.clip(1-ck/.03,0,1),d) # weather and cracks
    return d,m
def make(name):
    fn,lo,hi,br,tn=SPEC[name]; h=.085; ax=[np.arange(lo[i],hi[i]+h,h) for i in range(3)]; sh=[len(a) for a in ax]
    D=np.empty(sh,np.float32)
    for i in range(0,sh[0],8): G=np.stack(np.meshgrid(ax[0][i:i+8],ax[1],ax[2],indexing='ij'),-1); D[i:i+8]=field(name,G)[0]
    D[0]=D[-1]=1; D[:,0]=D[:,-1]=1; D[:,:,0]=D[:,:,-1]=1
    v,f,_,_=marching_cubes(D,0); v=v*h+A(lo); out=[]
    # small loose crumbs go
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    n=len(v); k,lab=connected_components(coo_matrix((np.ones(len(f)*2),(np.r_[f[:,0],f[:,1]],np.r_[f[:,1],f[:,2]])),(n,n)),False); big=np.bincount(lab)>400; f=f[big[lab[f[:,0]]]]
    for goal in (tn,2200):
        V,T=fs.simplify(v.astype(np.float32),f.astype(np.uint32),target_count=goal,agg=4); used=np.unique(T); re=np.full(len(V),-1); re[used]=np.arange(len(used)); V=V[used].astype(np.float64); T=re[T]
        e=.05; nr=np.stack([field(name,V+A(d)*e)[0]-field(name,V-A(d)*e)[0] for d in np.eye(3)],-1); nr/=np.maximum(ln(nr),1e-9)[:,None]
        fnm=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); vn=np.zeros_like(V); [np.add.at(vn,T[:,i],fnm) for i in range(3)]; vn/=np.maximum(ln(vn),1e-9)[:,None]
        if (vn*nr).sum(-1).mean()<0: T=T[:,::-1]; vn=-vn
        nr=nr*.55+vn*.45; nr/=np.maximum(ln(nr),1e-9)[:,None]
        mt=field(name,V-nr*.03)[1]; ao=np.zeros(len(V))
        for r in (.15,.35,.8,1.6): ao+=np.clip(1-field(name,V+nr*r)[0]/r,0,1)*(.4 if r<.5 else .32)
        out.append((V,T,nr,mt,np.clip(1-ao*.75,0,1)))
    np.savez(f'{name}.npz',**{f'{k}{i}':o[j] for i,o in enumerate(out) for j,k in enumerate(['v','t','n','m','a'])}); return name,[(len(o[0]),len(o[1])) for o in out],np.bincount(out[0][3])
if __name__=='__main__':
    with Pool(3) as P:
        for r in P.imap_unordered(make,sys.argv[1:] or list(SPEC)): print(*r,flush=True)

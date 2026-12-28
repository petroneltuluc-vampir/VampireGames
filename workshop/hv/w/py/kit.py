# recipes for the whole cast: faces, clothes, hair, beards, cloth materials
from fig import *
import faces as F0, inspect
def person(sex,race,muscle,weight,old,spec,ex=''):
    h=mh.Human(sex,race,muscle=muscle,weight=weight,old=old); h.m(spec); 
    if ex: h.e(ex)
    return h
def batears(h,k=1.5,up=.18,out=.10):
    "much bigger ears of the same shape: spread evenly away from where they grow"
    V=h.V.copy(); h.m('ears/*ear-scale:1.'); d=np.linalg.norm(h.V-V,axis=1); h.V=V.copy()
    for sg in(-1,1):
        m=(d>1e-5)&(np.sign(V[:,0])==sg); q=np.percentile(d[m],96); t=np.clip(d/(.55*q),0,1)*m; t=t*t*(3-2*t); g=m&(d<.22*q)&(d>.04*q); root=V[g].mean(0); w=(k-1)*t[:,None]; e=(V-root); h.V=h.V+w*e; l=np.clip(np.linalg.norm(e,axis=1)/np.percentile(np.linalg.norm(e[m],axis=1),96),0,1.2)*t; h.V[:,1]+=up*l*np.ptp(V[m][:,1]); h.V[:,0]+=sg*out*l*np.ptp(V[m][:,1])
    return h
CAST=dict(
 vampM=lambda:person('male',{'caucasian':.85,'asian':.15},.62,.36,.04,'head/head-diamond:.35 head/head-fat:-.5 cheek/*cheek-bones:.9 cheek/*cheek-volume:-.7 cheek/*cheek-inner:-.3 chin/chin-prominent:.4 chin/chin-width:-.15 chin/chin-bones:.6 nose/nose-width2:-.3 nose/nose-width3:-.4 nose/nose-greek:.35 mouth/mouth-scale-horiz:.1 eyes/*eye-scale:.5 eyes/*eye-corner2:.6 eyebrows/eyebrows-angle:-.7 eyebrows/eyebrows-trans-forward:.4 ears/*ear-shape-pointed:1. ears/*ear-scale-vert:.4','eye-*-slit:.12 eyebrows-*-down:.5 mouth-corner-puller:.18'),
 vampF=lambda:person('female',{'caucasian':.7,'asian':.3},.52,.38,.02,'head/head-oval:.3 head/head-fat:-.2 cheek/*cheek-bones:.9 cheek/*cheek-volume:-.35 chin/chin-width:-.4 chin/chin-prominent:.35 nose/nose-scale-horiz:-.28 nose/nose-width3:-.45 nose/nose-width2:-.2 mouth/mouth-lowerlip-volume:.45 mouth/mouth-upperlip-volume:.35 mouth/mouth-cupidsbow:.3 eyes/*eye-scale:.7 eyes/*eye-corner2:1. eyebrows/eyebrows-angle:-.4 ears/*ear-shape-pointed:1. ears/*ear-scale-vert:.3','eye-*-slit:.10 mouth-corner-puller:.15 eyebrows-*-extern-up:.2'),
 nero=lambda:person('male',{'caucasian':1.},.80,.80,.32,'head/head-square:.45 head/head-fat:.35 cheek/*cheek-volume:.25 cheek/*cheek-bones:.3 chin/chin-width:.45 chin/chin-prominent:.45 chin/chin-bones:.6 chin/chin-cleft:.4 neck/neck-double:.35 nose/nose-greek:.6 nose/nose-scale-vert:.12 nose/nose-width2:.1 mouth/mouth-scale-horiz:.12 mouth/mouth-lowerlip-volume:.3 mouth/mouth-upperlip-volume:.1 eyes/*eye-bag:.25 eyes/*eye-scale:.45 eyes/*eye-corner2:.3 eyebrows/eyebrows-angle:-.5 eyebrows/eyebrows-trans-forward:.5 ears/*ear-shape-pointed:.8','mouth-corner-puller:.32 eyebrows-*-down:.4 eye-*-slit:.18 nose-*-elevation:.10'),
 vesper=lambda:person('male',{'caucasian':1.},.45,.24,.22,'head/head-invertedtriangular:.5 head/head-scale-vert:.15 head/head-fat:-.7 cheek/*cheek-volume:-.9 cheek/*cheek-inner:-.5 cheek/*cheek-bones:1. chin/chin-width:-.45 chin/chin-prominent:.25 nose/nose-scale-vert:-.45 nose/nose-point:.6 nose/nose-width3:.35 nose/nose-width2:.2 nose/nose-scale-depth:-.3 nose/nose-nostrils-angle:.6 mouth/mouth-scale-horiz:.25 mouth/mouth-upperlip-volume:-.4 mouth/mouth-lowerlip-volume:-.3 eyes/*eye-scale:1. eyes/*eye-corner2:.9 eyebrows/eyebrows-angle:-.8 eyebrows/eyebrows-trans-forward:.6 forehead/forehead-scale-vert:.3 ears/*ear-scale:1. ears/*ear-scale-vert:1. ears/*ear-shape-pointed:1. ears/*ear-wing:.8','eye-*-slit:.05 eyebrows-*-down:.6 mouth-corner-puller:.15 nose-*-elevation:.35'),
 grigore=lambda:person('male',{'caucasian':1.},.40,.06,.85,'head/head-rectangular:.4 head/head-fat:-.9 cheek/*cheek-volume:-1. cheek/*cheek-inner:-.9 cheek/*cheek-bones:.9 chin/chin-height:.25 chin/chin-prominent:.3 chin/chin-width:-.2 nose/nose-width3:-.1 nose/nose-width2:-.3 mouth/mouth-scale-horiz:.15 mouth/mouth-upperlip-volume:-.5 mouth/mouth-lowerlip-volume:-.4 eyes/*eye-bag:.6 eyes/*eye-scale:.35 eyebrows/eyebrows-angle:-.5 eyebrows/eyebrows-trans-forward:.7','eyebrows-*-down:.45 eye-*-slit:.10 mouth-depression:.15'),
 varga=lambda:person('male',{'caucasian':1.},.95,.58,.18,'head/head-rectangular:.45 cheek/*cheek-bones:.6 cheek/*cheek-volume:-.15 chin/chin-width:.35 chin/chin-bones:.8 chin/chin-prominent:.4 nose/nose-width2:.15 nose/nose-greek:.2 nose/nose-width1:.3 mouth/mouth-scale-horiz:.12 eyes/*eye-scale:.4 eyes/*eye-corner2:.3 eyebrows/eyebrows-angle:-.6 eyebrows/eyebrows-trans-forward:.9 ears/*ear-shape-pointed:.9','eyebrows-*-down:.65 eye-*-slit:.15 nose-*-elevation:.15'),
 keeper=lambda:batears(person('male',{'caucasian':1.},.86,.92,.42,'head/head-square:.55 head/head-fat:.75 head/head-scale-horiz:.20 cheek/*cheek-volume:.45 cheek/*cheek-bones:.35 chin/chin-width:.55 chin/chin-prominent:.10 chin/chin-bones:.4 neck/neck-double:.6 nose/nose-scale-vert:-.70 nose/nose-scale-depth:-.55 nose/nose-width3:.35 nose/nose-width2:.25 nose/nose-point:.7 nose/nose-nostrils-angle:.7 mouth/mouth-scale-horiz:.45 mouth/mouth-upperlip-volume:-.4 mouth/mouth-lowerlip-volume:.1 eyebrows/eyebrows-trans-forward:.8 forehead/forehead-scale-vert:-.2 ears/*ear-scale:1.4 ears/*ear-scale-vert:1.3 ears/*ear-shape-pointed:1.4 ears/*ear-wing:1.1','eyebrows-*-down:.6 mouth-depression:.45 nose-*-elevation:.45 mouth-upward-retraction:.15'),1.62),
 drac=lambda:person('male',{'caucasian':1.},.55,.38,.66,'head/head-diamond:.3 head/head-scale-horiz:-.12 head/head-fat:-.5 eyes/*eye-bag:.30 cheek/*cheek-inner:-.4 cheek/*cheek-bones:.85 cheek/*cheek-volume:-.55 chin/chin-prominent:.6 chin/chin-width:.1 chin/chin-bones:.7 nose/nose-width2:-.3 nose/nose-width3:-.35 nose/nose-greek:.5 mouth/mouth-scale-horiz:.2 eyes/*eye-scale:.75 eyes/*eye-corner2:.45 eyebrows/eyebrows-angle:-.7 eyebrows/eyebrows-trans-forward:.7 ears/*ear-shape-pointed:1. ears/*ear-scale-vert:.8 ears/*ear-wing:.4','eye-*-slit:.12 eyebrows-*-down:.6 mouth-corner-puller:.12'),
 ada=lambda:person('female',{'caucasian':.8,'asian':.2},.50,.42,.0,'head/head-oval:.5 cheek/*cheek-bones:.7 cheek/*cheek-volume:-.15 chin/chin-width:-.45 chin/chin-prominent:.25 nose/nose-scale-horiz:-.28 nose/nose-point:.2 nose/nose-width3:-.45 mouth/mouth-lowerlip-volume:.6 mouth/mouth-upperlip-volume:.45 mouth/mouth-cupidsbow:.4 eyes/*eye-scale:.85 eyes/*eye-corner2:.75 eyes/*eye-height2:.3 eyebrows/eyebrows-angle:-.2 ears/*ear-shape-pointed:1.','eye-*-slit:.08 mouth-corner-puller:.25 eyebrows-*-extern-up:.2'),
 ilka=lambda:person('female',{'caucasian':.9,'asian':.1},.50,.48,.10,'head/head-oval:.5 cheek/*cheek-bones:.45 cheek/*cheek-volume:.05 chin/chin-width:-.3 chin/chin-prominent:.15 nose/nose-scale-horiz:-.22 nose/nose-width3:-.35 nose/nose-point:.1 mouth/mouth-lowerlip-volume:.3 mouth/mouth-upperlip-volume:.2 mouth/mouth-scale-horiz:.1 eyes/*eye-scale:.6 eyes/*eye-height2:.2 eyes/*eye-corner2:.2','mouth-corner-puller:.30 eyebrows-*-inner-up:.20'),
 emil=lambda:person('male',{'caucasian':1.},.42,.50,.55,'head/head-oval:.4 cheek/*cheek-volume:-.15 cheek/*cheek-bones:.3 chin/chin-prominent:.2 chin/chin-width:-.05 nose/nose-width2:-.15 nose/nose-width3:-.2 nose/nose-greek:.2 mouth/mouth-scale-horiz:.08 eyes/*eye-bag:.25 eyes/*eye-scale:.3','mouth-corner-puller:.25 eyebrows-*-inner-up:.35'),
 hum0=lambda:person('male',{'caucasian':.75,'asian':.25},.55,.42,.0,'head/head-oval:.4 head/head-fat:-.1 cheek/*cheek-bones:.35 cheek/*cheek-volume:-.2 chin/chin-prominent:.2 chin/chin-bones:.3 nose/nose-width2:-.2 nose/nose-width3:-.25 eyes/*eye-scale:.75 ears/*ear-wing:-.7 ears/*ear-scale:-.35','eyebrows-*-inner-up:.35 eye-*-opened-up:.40'),
 hum1=lambda:person('female',{'asian':.8,'caucasian':.2},.50,.44,.0,'head/head-oval:.5 cheek/*cheek-bones:.5 chin/chin-width:-.35 ears/*ear-wing:-.4 nose/nose-width3:-.2 nose/nose-scale-horiz:-.15 mouth/mouth-lowerlip-volume:.3 mouth/mouth-upperlip-volume:.2 eyes/*eye-scale:.6','eyebrows-*-inner-up:.35 eye-*-opened-up:.34'),
 hum2=lambda:person('male',{'african':1.},.70,.52,.12,'head/head-oval:.3 cheek/*cheek-bones:.35 cheek/*cheek-volume:-.15 chin/chin-prominent:.15 chin/chin-bones:.35 ears/*ear-wing:-.4 nose/nose-width3:-.25 nose/nose-scale-horiz:-.15 eyes/*eye-scale:.35','eyebrows-*-inner-up:.25 eye-*-opened-up:.28'),
 hum3=lambda:person('female',{'caucasian':1.},.50,.50,.04,'head/head-round:.3 cheek/*cheek-bones:.4 cheek/*cheek-volume:.12 chin/chin-width:-.25 ears/*ear-wing:-.4 nose/nose-scale-horiz:-.2 nose/nose-point:.3 nose/nose-width3:-.25 mouth/mouth-lowerlip-volume:.3 mouth/mouth-upperlip-volume:.15 eyes/*eye-scale:.6','eyebrows-*-inner-up:.35 eye-*-opened-up:.34'),
 zom0=lambda:person('male',{'caucasian':1.},.35,.05,.35,'head/head-rectangular:.3 head/head-fat:-1. cheek/*cheek-volume:-1. cheek/*cheek-inner:-.9 cheek/*cheek-bones:1. chin/chin-prominent:.1 eyes/*eye-scale:.5 eyes/*eye-bag:.6 eyebrows/eyebrows-trans-forward:.8 nose/nose-scale-vert:-.15 nose/nose-width3:-.2','mouth-open:.45 eyebrows-*-down:.5 nose-*-elevation:.4'),
 zom1=lambda:person('male',{'african':.45,'caucasian':.55},.75,.45,.30,'head/head-square:.3 head/head-fat:-.6 cheek/*cheek-volume:-.9 cheek/*cheek-inner:-.7 cheek/*cheek-bones:.8 chin/chin-bones:.7 chin/chin-width:.2 eyes/*eye-scale:.4 eyes/*eye-bag:.5 eyebrows/eyebrows-trans-forward:.9 nose/nose-width2:.2','mouth-open:.35 eyebrows-*-down:.6 nose-*-elevation:.45 mouth-upward-retraction:.3'),
 zom2=lambda:person('female',{'caucasian':.7,'asian':.3},.40,.16,.20,'head/head-oval:.3 head/head-fat:-.9 cheek/*cheek-volume:-1. cheek/*cheek-inner:-.8 cheek/*cheek-bones:1. chin/chin-width:-.2 eyes/*eye-scale:.8 eyes/*eye-bag:.5 nose/nose-width3:-.3 nose/nose-scale-horiz:-.2','mouth-open:.40 eyebrows-*-down:.35 nose-*-elevation:.3'),
 zom3=lambda:person('male',{'caucasian':.6,'asian':.4},.50,.28,.45,'head/head-oval:.3 head/head-fat:-.7 cheek/*cheek-volume:-.9 cheek/*cheek-inner:-.7 cheek/*cheek-bones:.7 chin/chin-prominent:.2 eyes/*eye-scale:.45 eyes/*eye-bag:.7 eyebrows/eyebrows-trans-forward:.7 nose/nose-greek:.2','mouth-open:.55 eyebrows-*-down:.45 nose-*-elevation:.35 mouth-depression:.2'),
)
# ---------------------------------------------------------------- clothes
def hsh(x,k=1.): return np.modf(np.abs(np.sin(np.asarray(x)*127.1+k*311.7)*43758.5453))[0]
def rag(a,k=1.,n=9):
    "a torn line: -1..1 along the angle a"
    x=np.asarray(a)*n/6.2832*2; i=np.floor(x); f=x-i; f=f*f*(3-2*f); return (hsh(i,k)*(1-f)+hsh(i+1,k)*f)*1.4-.7+.35*np.sin(x*9.1+k)
def pants(f,top=10.3,bot=2.2,off=.15,grow=.09,wide=0.,ragged=0.,frames=26,name='pants',tuck=True,**k):
    A=f.A; ha=lambda P:np.arctan2(P[:,0]-np.sign(P[:,0])*1.1,P[:,2])*np.sign(P[:,0])
    def v(P): y=P[:,1]; return np.where(A.armness(P)>0,-9,np.minimum(top-y,y-bot-(ragged*rag(ha(P),np.sign(P[:,0])) if ragged else 0)))
    return f.garment(name,v,(lambda P:off+wide*ss(6.5,3.2,P[:,1])) if wide else off,lambda P:np.maximum(ss(top-.5,top-.2,P[:,1]),ss(bot+.5,bot+.2,P[:,1]) if tuck else 0*P[:,1]),grow=grow,frames=frames,key=repr(('pants',top,bot,off,wide,ragged,tuck)),**k)
def shirt(f,name='shirt',nk=.25,sleeve=1.88,bot=10.0,off=.10,grow=.075,neckv=0.,neckw=.5,frames=26,over=(),ragged=0.,cuff=True,opening=None,back=0.,pinbot=True,**k):
    "opening(y): half the width of the open front"
    A=f.A; n0=f.b.J['Neck'][1]; ns=f.b.sex; zf=.35 if ns=='m' else .35
    def v(P):
        t=A.arm(P); a=A.armness(P); y=P[:,1]; x=np.abs(P[:,0]); fr=ss(-.3,.2,P[:,2]+(.0 if ns=='m' else .45)); top=n0+nk-y-zf*np.clip(P[:,2]+(0 if ns=='m' else .5),-.6,1.)-neckv*fr*np.clip(1-x/neckw,0,1)
        q=np.minimum(np.minimum(top,np.where(a>0,(sleeve-t)*2.8-(ragged*rag(P[:,2]*3+P[:,1],3.) if ragged else 0),9.)),np.where(a>0,9.,y-bot-(ragged*rag(np.arctan2(P[:,0],P[:,2]),2.) if ragged else 0)))
        if opening is not None: q=np.where((P[:,2]>(-.1 if ns=='m' else -.5))&(a<0),np.minimum(q,(x-opening(y))*1.),q)
        return q
    def pin(P): a=A.armness(P); p=np.maximum(ss(sleeve-.12,sleeve-.02,A.arm(P))*(a>0) if cuff else 0*a,np.maximum(ss(n0+nk-.55,n0+nk-.25,P[:,1]+zf*np.clip(P[:,2]+(0 if ns=='m' else .5),-.6,1.))*(a<0),(ss(bot+.4,bot+.1,P[:,1])*(a<0) if pinbot else 0*a))); return p
    return f.garment(name,v,off,pin,grow=grow,over=over,frames=frames,key=repr(('shirt',nk,sleeve,bot,off if not callable(off) else inspect.getsource(off),neckv,neckw,ragged,cuff,back,pinbot,[round(float(q),3) for q in np.ravel(opening(np.linspace(9,15,13)))] if opening is not None else 0)),**k)
def coatskirt(f,name,ytop,ybot,gap=.45,vent=True,flare=.55,folds=5,amp=.12,mat='coat',lining='lining',over=('pants',),off=.07,frames=34,nu=45,nv=33,wave=.8,backgap=.0,**k):
    "the lower part of a long coat, open in front; two halves when it has a slit at the back"
    kw=dict(off=off,flare=flare,folds=folds,amp=amp,mat=mat,lining=lining,over=over,frames=frames,wave=wave,nv=nv,**k); g=gap
    if vent: skirt(f,name+'l',f.dress,g,math.pi+.10-backgap,ytop,ybot,nu=nu,**kw); skirt(f,name+'r',f.dress,-math.pi+.02+backgap,-g,ytop,ybot,nu=nu,**kw)
    else: skirt(f,name,f.dress,g,2*math.pi-g,ytop,ybot,nu=nu*2-13,**kw)
# ---------------------------------------------------------------- cloth materials
TN=[] # names of materials that take the colour of the person in the game
def lum(c): return .2126*c[0]+.7152*c[1]+.0722*c[2]
def cloth(name,col,rough=.85,weave=60.,sheen=.25,sheencol=(.8,.8,.85),k=.45,dirt=0.,dirtcol=(.030,.024,.016),blood=0.,fade=0.,fadecol=None,wear=0.,coat=0.,spec=.25,pat=None,tint=False,bumpk=.25,cavk=.5):
    "woven cloth: soft uneven colour, weave, wrinkled bump, dirt and stains if wanted; tint: the game gives the colour"
    g=G(name); p=g.pos(); n=g.noise(p,4.,5.,.6); w=g.noise(p,weave,2.,.5); base=tuple(col)
    c=g.mix(n,tuple(x*(1-k) for x in base),tuple(min(1,x*(1+k*.6)) for x in base)) if pat is None else g.mix(1.,pat(g),g.mix(n,(1-k,)*3,(1+k*.4,)*3),'MULTIPLY')
    if fade: q=g.noise(p,1.1,3.,.6); c=g.mix(g.mul(g.ss(.42,.72,q),fade),c,fadecol or tuple(min(1,x*2.2+.05) for x in base))
    if wear: e=g.attr('edge','Fac'); c=g.mix(g.mul(g.ss(.9,.6,e),wear),c,tuple(min(1,x*2.5+.08) for x in base))
    if dirt:
        q=g.warp(p,.5,1.6); a=g.noise(q,.9,5.,.62); b=g.noise(q,3.1,4.,.6); y=g.n('ShaderNodeSeparateXYZ',Vector=p).outputs['Z']; low=g.map(y,0.,7.,.16,-.02); m=g.ss(.50,.72,g.add(g.add(g.mul(a,.7),g.mul(b,.3)),low)); c=g.mix(g.mul(m,dirt),c,dirtcol)
    if blood:
        q=g.warp(p,.8,1.1); a=g.noise(g.vscale(q,(1,1,.55),off=(3.1,7.7,1.3)),.75,4.,.55); m=g.ss(.60,.66,a); c=g.mix(g.mul(m,blood),c,(.050,.006,.006))
    m=g.out(g.pbr(base=c,rough=rough,sheen=sheen,sheenrough=.4,sheentint=sheencol,spec=spec,coat=coat,coatrough=.25,normal=g.bump(g.add(w,g.mul(n,.6)),bumpk,.012)))
    if tint: m['tn']=float(lum(base)); TN.append(name)
    return m
def denim(name='pants',col=(.045,.075,.16),fade=.55,dirt=0.,**k):
    g=G(name); p=g.pos(); n=g.noise(p,3.,5.,.6); tw=g.noise(g.vscale(p,(70,70,9),rot=(.6,0,0)),1.,2.,.5); q=g.noise(p,.9,3.,.6); xyz=g.n('ShaderNodeSeparateXYZ',Vector=p).outputs; th=g.mul(g.mul(g.ss(8.8,7.4,xyz['Z']),g.ss(3.4,5.0,xyz['Z'])),g.ss(.2,-.8,xyz['Y'])); f=g.add(g.mul(th,.75),g.mul(g.ss(.45,.75,q),.35))
    c=g.mix(n,tuple(x*.62 for x in col),tuple(x*1.25 for x in col)); c=g.mix(g.mul(f,fade),c,(.20,.27,.40)); c=g.mix(g.mul(g.ss(.55,.8,tw),.25),c,(.32,.38,.48))
    if dirt: a=g.noise(g.warp(p,.5,1.6),.9,5.,.62); low=g.map(xyz['Z'],0.,6.,.18,-.02); c=g.mix(g.mul(g.ss(.50,.70,g.add(a,low)),dirt),c,(.030,.024,.018))
    return g.out(g.pbr(base=c,rough=.88,sheen=.15,sheentint=(.6,.7,1.),spec=.2,normal=g.bump(g.add(g.mul(tw,.6),g.mul(n,.6)),.35,.014)))
def plaid(cols,su=.55,sv=.55):
    "a checked pattern from the pattern coordinates PQ (u round the body, v along it)"
    def f(g):
        q=g.n('ShaderNodeSeparateXYZ',Vector=g.attr('PQ','Vector')).outputs; fr=lambda x,s:g.m('FRACT',g.mul(x,1/s)); band=lambda x,a,b:g.mul(g.ss(a-.012,a+.012,x),g.ss(b+.012,b-.012,x)); u,v=fr(q[0],su*2),fr(q[1],sv*2); a,b=cols[0],cols[1]; c=g.mix(g.mul(band(u,.0,.5),.55),b,a); c=g.mix(g.mul(band(v,.0,.5),.55),c,a)
        for x in(u,v): c=g.mix(g.mul(band(x,.71,.78),.75),c,cols[2]); c=g.mix(g.mul(band(x,.21,.25),.6),c,cols[3] if len(cols)>3 else cols[2])
        return c
    return f
def coated(name,col,rough=.26,tint=False,dirt=0.):
    "a raincoat: smooth and shiny"
    g=G(name); p=g.pos(); n=g.noise(p,2.5,4.,.55); c=g.mix(n,tuple(x*.78 for x in col),tuple(min(1,x*1.10) for x in col)); 
    if dirt: a=g.noise(g.warp(p,.5,1.6),.9,5.,.62); c=g.mix(g.mul(g.ss(.52,.7,a),dirt),c,tuple(x*.35 for x in col))
    m=g.out(g.pbr(base=c,rough=g.add(rough,g.mul(g.add(n,-.5),.2)),spec=.5,coat=.35,coatrough=.15,normal=g.bump(n,.12,.03)))
    if tint: m['tn']=float(lum(col)); TN.append(name)
    return m
def knit(name,col,tint=False,rib=11.,vert=True):
    g=G(name); p=g.pos(); x=g.n('ShaderNodeSeparateXYZ',Vector=p).outputs; a=g.m('ARCTAN2',x['X'],g.mul(x['Y'],-1.)); w=g.m('ABSOLUTE',g.m('SINE',g.mul(a,rib*2) if vert else g.mul(x['Z'],rib*2))); st=g.m('ABSOLUTE',g.m('SINE',g.mul(x['Z'],38.))); n=g.noise(p,6.,4.,.6); c=g.mix(g.ss(.15,.7,w),tuple(q*.45 for q in col),g.mix(n,col,tuple(min(1,q*1.2) for q in col))); m=g.out(g.pbr(base=c,rough=.95,sheen=.5,spec=.12,normal=g.bump(g.add(g.mul(w,.8),g.mul(st,.4)),.6,.05)))
    if tint: m['tn']=float(lum(col)); TN.append(name)
    return m
def paintcol(name,rough=.5,metal=0.,coat=0.,spec=.4,sheen=0.,k=.25,tint=None):
    "colour comes from the sculptor"
    g=G(name); c=g.attr('Col'); n=g.noise(None,6.,5.,.6); cv=g.attr('cav','Fac'); c=g.mix(g.mul(g.ss(.85,.4,cv),.6),c,g.mix(1.,c,(.25,.22,.22),'MULTIPLY')); c=g.mix(g.mul(n,k),c,g.mix(1.,c,(.6,.6,.62),'MULTIPLY')); m=g.out(g.pbr(base=c,rough=rough,metal=metal,coat=coat,spec=spec,sheen=sheen,normal=g.bump(n,.15,.012)))
    if tint: m['tn']=float(tint); TN.append(name)
    return m
# ---------------------------------------------------------------- hair
AZ=[0,.10,.30,.55,.80,1.0,1.12,1.22,1.30,1.42,1.60,1.85,1.98,2.2,3.2]; HM=[8.78,8.86,8.98,8.95,8.78,8.60,8.36,7.95,7.86,8.44,8.50,8.47,7.98,7.55,7.45]; HS=[8.86,8.90,8.95,8.92,8.72,8.56,8.34,7.98,7.90,8.44,8.50,8.45,7.98,7.52,7.38]; HF=[8.96,8.98,9.00,8.95,8.80,8.62,8.40,8.05,8.00,8.42,8.48,8.44,7.95,7.52,7.42]
def hline(y=HM,soft=.05,patch=None):
    def d(P):
        r=ss(-.015,soft,P[:,1]-np.interp(np.arctan2(np.abs(P[:,0]),P[:,2]-.35),AZ,y))
        if patch is not None: r=r*patch(P)
        return r
    return d
def patches(k=1.,amount=.5,s=2.3): return lambda P:ss(amount-.12,amount+.12,.5+.5*np.sin(P[:,0]*s+k*3.1)*np.sin(P[:,1]*s*1.3+k*1.7)*1.1+.35*np.sin(P[:,2]*s*2.1+k*5.3))
ST_=lambda f,Q:(lambda n,P,r0,r1,m,**a:strands(n,P,r0*f.hv.sc*Q**-.5,r1*f.hv.sc*Q**-.5,m,**a))
def swept(s,f,Q,mat,hl,L=2.0,n=115000,top=.12,lay=.095,clump=.72,wave=.018,streak=None,smat=None,name='hair',neck=1.1,keepears=True):
    "combed back over the head (the hero, the street vampire)"
    b=s.b; rng=s.rng; pose=f.headpose; ST=ST_(f,Q)
    def flow(p,t,r):
        x=r[:,0]; ax=np.abs(x); sg=np.sign(x); v=p-np.array([0,8.30,.25]); T=nz(np.stack([v[:,0]*.10,v[:,2],-v[:,1]],1)); side=ss(.34,.62,ax)[:,None]; back=nz(np.stack([sg*.12,.10-.55*ss(.25,-.25,p[:,2]),-np.ones(len(p))],1)); d=T*(1-side)+back*side; be=np.maximum(ss(-.02,-.42,p[:,2]),ss(8.0,7.6,p[:,1])*ss(.4,.1,p[:,2]))[:,None]; dn=nz(np.stack([v[:,0]*.25,-np.ones(len(p)),.12*np.ones(len(p))],1)); h=np.stack([np.sin(r[:,1]*31+r[:,0]*17),np.sin(r[:,2]*29+r[:,0]*23),np.sin(r[:,0]*37)],1)*.10; d=nz(d*(1-be)+dn*be+h); m=b.g(p); D=b.d(p); up=(ss(7.9,8.4,p[:,1])*ss(-.6,-.2,p[:,2]))[:,None]; return nz(d-up*m*((d*m).sum(1,keepdims=True)*.95+1.3*np.clip(D-.135,0,.5)[:,None]))
    gP,gN=s.scalp(2600,hl); tp=ss(8.7,9.2,gP[:,1])*ss(.0,.9,gP[:,2]); Lg=L*(1+.35*rng.rand(len(gP))); Lg=np.where(gP[:,1]<8.1,neck,Lg); la=(.015+lay*rng.rand(len(gP)))*(1+.5*tp); GD=grow(gP,gN,Lg,flow,b,steps=40,off=.025,layer=la,lift=.10+top*tp[:,None],stiff=.62)
    P,N=s.scalp(int(n*Q),hl); H,_=children(GD,P,N,rng,clump=clump,spread=.040,frizz=.006,wave=wave,wavef=1.6,body=b,lenvar=.25)
    if keepears: ea=(np.abs(H[:,:,0])>.66)&(H[:,:,2]>.12)&(H[:,:,2]<.95)&(H[:,:,1]<8.40)&(H[:,:,1]>7.55); fl=(np.abs(H[:,:,0])>.93)&(H[:,:,1]<8.55)&(H[:,:,2]>-.25); H=H[~(((H[:,:,2]>.45)&(H[:,:,1]<8.0)|ea|fl)&(np.arange(H.shape[1])[None]>5)).any(1)]
    if streak is not None: sv=streak(H[:,0],rng); ST('silver',pose(H[sv],1.),.0026,.0010,smat,taper=.75); H=H[~sv]
    ST(name,pose(H,1.),.0022,.0009,mat,taper=.75); return H
def comb(mode,b=None):
    def D(P):
        x,y,z=P.T; sg=np.sign(x)
        if mode=='fwd': return np.stack([x*.15,-.5*ss(8.6,8.2,y)-.05,.9*ss(-.7,.2,z)+.05],1)
        if mode=='back': return np.stack([x*.2,.15-.6*ss(.2,-.3,z),-np.ones(len(P))],1)
        if mode=='side': k=np.where(x>.34,1.,-1.); s_=ss(8.72,8.40,y); return np.stack([k*(.9*(1-s_)+.06*s_),-.30-.75*s_,.12-.42*s_*ss(.7,.2,z)],1)
        h=np.stack([np.sin(z*9+y*7),.45+0*x,np.sin(x*8+y*5)+.25],1); k=ss(8.7,8.3,y)[:,None]; return h*(1-k)+k*np.stack([sg*.1,-np.ones(len(P)),-.15*np.ones(len(P))],1)
    return D
def cropped(s,f,Q,mat,hl,L=.30,D=None,n=70000,lift=.5,clump=.09,cl=.55,frizz=.05,spread=.14,r=.0021,name='hair',grav=.12,seg=9,col=None):
    P,N=s.scalp(int(n*Q),hl); D=D or comb('side'); l=L(P) if callable(L) else L; H=fur(P,N,l,D(P),s.rng,seg=seg,lift=lift(P) if callable(lift) else lift,grav=grav,clump=clump,cl_amt=cl,frizz=frizz,spread=spread,lenvar=.35); q=H[:,1:]; d=s.b.d(q); g=s.b.g(q); H[:,1:]=q+g*np.clip(.012-d,0,.2)[...,None]; ST_(f,Q)(name,f.headpose(H,1.),r,r*.4,mat,taper=.5); return H
def curls(s,f,Q,mat,hl,L=.75,n=70000,curl=.075,curlf=1.8,name='hair',spread=.035,lift=.75):
    "short rich locks"
    rng=s.rng; b=s.b; gP,gN=s.scalp(420,hl); fl=lambda p,t,r:nz(comb('fwd')(r)*.7+np.stack([np.sin(r[:,1]*9+r[:,2]*7),np.cos(r[:,0]*8+r[:,2]*5),np.sin(r[:,0]*7-r[:,1]*6)],1)*.75); GD=grow(gP,gN,L*(.75+.5*rng.rand(len(gP))),fl,b,steps=22,off=.03,layer=.04+.05*rng.rand(len(gP)),lift=lift,stiff=.7); P,N=s.scalp(int(n*Q),hl); H,_=children(GD,P,N,rng,clump=.9,spread=spread,curl=curl,curlf=curlf,frizz=.006,body=b,k=1,lenvar=.2); ST_(f,Q)(name,f.headpose(H,1.),.0022,.0009,mat,taper=.7); return H
def longhair(s,f,Q,mat,hl,part=.12,L=3.2,dL=1.0,wave=.085,wavef=2.6,n=105000,fwd=.55,lift=.27,lay=.19,clump=.70,name='hair',drop=7.0,facefree=True,r=.0026,steps=56,ng=2600,outside=.022,behind=0.,col=None):
    b=s.b; rng=s.rng
    def flow(p,t,r):
        m=len(p); sg=np.where(r[:,0]>part,1.,-1.); v=p-np.array([0,8.25,.20]); T=nz(np.stack([sg*np.maximum(v[:,1],.05),-sg*v[:,0]*1.0-.12,-.62*ss(-.1,1.0,r[:,2])*ss(.9,.0,t)*np.ones(m)-.15],1)); fr=ss(-.15,.30,r[:,2]); lo=ss(8.25,7.75,p[:,1])[:,None]; fw=(fwd*fr-.10-behind)*ss(7.7,6.9,p[:,1])*ss(1.15,.6,p[:,2]); dn=nz(np.stack([sg*(.10*ss(8.,7.2,p[:,1])-.05*ss(6.9,5.5,p[:,1])),-np.ones(m),fw],1)); h=np.stack([np.sin(r[:,1]*23+r[:,0]*17),0*r[:,0],np.sin(r[:,2]*29+r[:,0]*23)],1)*.08; return nz(T*(1-lo)+dn*lo+h)
    off=lambda q:outside+.05*ss(6.75,6.35,q[...,1]); gP,gN=s.scalp(ng,hl); Lg=L+dL*rng.rand(len(gP)); tp=ss(8.6,9.2,gP[:,1]); pa=ss(.02,.38,np.abs(gP[:,0]-part)); la=(.03+lay*rng.rand(len(gP))*(1+.4*tp))*(.25+.75*pa); GD=grow(gP,gN,Lg,flow,b,steps=steps,off=off,layer=la,lift=(.03+lift*pa)[:,None],stiff=.66)
    P,N=s.scalp(int(n*Q),hl); S=np.concatenate([children(GD[g],P[k],N[k],rng,clump=clump,spread=.050,frizz=.006,wave=wave,wavef=wavef,body=b,off=off,lenvar=.22)[0] for g,k in((gP[:,0]>part,P[:,0]>part),(gP[:,0]<=part,P[:,0]<=part)) if g.sum()>3 and k.any()])
    if facefree: fz=(np.abs(S[:,:,0])<.62+.25*ss(8.7,9.1,S[:,:,1]))&(S[:,:,2]>.75)&(S[:,:,1]<8.93)&(S[:,:,1]>drop); S=S[~fz.any(1)]
    ST_(f,Q)(name,f.headpose(S,1.),r,r*.4,mat,taper=.75); return S
def pulled(s,f,Q,mat,hl,T0,n=80000,lay=.05,name='hair',ng=1800):
    "all hair goes to one place at the back of the head"
    b=s.b; rng=s.rng; T0=np.asarray(T0,float); fl=lambda p,t,r:nz(nz(T0-p)+np.stack([np.sin(r[:,1]*21+r[:,2]*9),np.sin(r[:,0]*23),0*t+np.sin(r[:,2]*19)],1)*.05); gP,gN=s.scalp(ng,hl); G_=grow(gP,gN,3.2,fl,b,steps=64,off=.020,layer=.012+lay*rng.rand(len(gP)),lift=.05,stiff=.45); d=np.linalg.norm(G_-T0,axis=2); e=np.where(d.min(1)<.2,np.argmax(d<.16+.0*d,axis=1),63); e=np.maximum(e,4); x=np.linspace(0,1,40)[None]*e[:,None]; j=np.minimum(x.astype(int),62); u=(x-j)[...,None]; i=np.arange(len(G_))[:,None]; G_=G_[i,j]*(1-u)+G_[i,j+1]*u; G_=G_[np.linalg.norm(G_[:,-1]-T0,axis=1)<.5]
    P,N=s.scalp(int(n*Q),hl); H,_=children(G_,P,N,rng,clump=.85,spread=.03,frizz=.004,body=b,lenvar=.0); ST_(f,Q)(name,f.headpose(H,1.),.0022,.0014,mat,taper=.95); return H
def bun(s,f,Q,mat,C,R=(.36,.33,.30),n=9000,name='bun'):
    rng=s.rng; C=np.asarray(C,float); m=int(n*Q); ax=nz(np.stack([.35*rng.randn(m),.35*rng.randn(m),np.ones(m)],1)); a=nz(np.cross(ax,np.array([.2,1.,.1]))); b=np.cross(ax,a); t=np.linspace(0,1,22)[None]*(3.6+1.5*rng.rand(m,1))+rng.rand(m,1)*6.283; rr=(.55+.45*rng.rand(m,1)**.4); S=C+((a[:,None]*np.cos(t)[...,None]+b[:,None]*np.sin(t)[...,None])*rr[...,None]+ax[:,None]*(.5*np.sqrt(np.clip(1-rr**2*.9,0,1))[...,None]*np.sign(rng.randn(m,1,1))))*np.array(R); ST_(f,Q)(name,f.headpose(S,1.),.0024,.0014,mat,taper=.95); return S
def tail(s,f,Q,mat,T0,L=1.9,n=16000,d0=(0,.25,-1.),name='tail',wave=.05,width=.11,sway=0.):
    b=s.b; rng=s.rng; T0=np.asarray(T0,float); m=120; q=rng.randn(m,3)*np.array([1,1,.4])*width*.6; gP=T0+q; fl=lambda p,t,r:nz(np.asarray(d0,float)*max(0,1-t*3.2)+np.stack([(p[:,0]-T0[0])*.5+sway*t,-np.ones(len(p))*min(1.,t*4),-.10*np.ones(len(p))],1)); G_=grow(gP,np.tile(nz(np.asarray(d0,float)),(m,1)),L*(.8+.3*rng.rand(m)),fl,b,steps=34,off=.04,layer=.12*rng.rand(m),lift=.8,stiff=.72); P=T0+rng.randn(int(n*Q),3)*np.array([1,1,.4])*width*.6; H,_=children(G_,P,np.tile(np.array([0,0,-1.]),(len(P),1)),rng,clump=.6,spread=.07,frizz=.008,wave=wave,wavef=1.8,body=b,lenvar=.25); ST_(f,Q)(name,f.headpose(H,1.),.0026,.0010,mat,taper=.7); return H
def beard(s,f,Q,mat,n=56000,L=.08,chinL=0.,chinw=.34,zone=None,grey=None,gmat=None,r=.0018,cheek=1.,mo=.10,frizz=.05,spread=.09,clump=.05,name='beard',curlg=.35,sideL=None):
    b=s.b; rng=s.rng; bz=s.beard_zone; dens=zone or (lambda p:bz(p)*np.where(p[:,1]>7.50,ss(.52*cheek,.66*cheek,p[:,2])*ss(.80,.72,np.abs(p[:,0])),1.)); F=b.F[(b.V[b.F][:,:,2].min(1)>0)&(b.V[b.F][:,:,1].min(1)>6.6)&(b.V[b.F][:,:,1].max(1)<8.6)&(np.abs(b.V[b.F][:,:,0]).max(1)<1.2)]; P,N=scatter(b.V,b.N,F,int(n*Q),rng,dens); x=np.abs(P[:,0]); ch=ss(chinw,.05,x)*ss(7.45,7.15,P[:,1])*ss(.9,1.25,P[:,2]); m=ss(7.52,7.58,P[:,1])*ss(1.2,1.4,P[:,2]); jaw=ss(7.55,7.2,P[:,1]); l=L*.6+L*.6*jaw+chinL*ch+mo*m+((sideL or 0.)*jaw*(1-ch)); D=np.stack([np.sign(P[:,0])*(.10+1.1*m)-P[:,0]*1.3*ch,-np.ones(len(P))*(1-.45*m),.25*ch+.05-.35*(1-m)*(1-ch)],1); H=fur(P,N,l,D,rng,seg=11,lift=.30,grav=curlg,clump=clump,cl_amt=.55,frizz=frizz,spread=spread,lenvar=.35); q=H[:,1:]; d=b.d(q); H[:,1:]=q+b.g(q)*np.clip(.008-d,0,.2)[...,None]; ST=ST_(f,Q); pose=f.headpose
    if grey is not None: gr=rng.rand(len(P))<grey(P); ST('silver2',pose(H[gr],1.),r*1.05,r*.4,gmat,taper=.5); H=H[~gr]
    ST(name,pose(H,1.),r,r*.4,mat,taper=.5); return H
# ---------------------------------------------------------------- face
VAMP=dict(base='dac6ba',lips='9c6a62',socket=.55,socketcol='6a4650',flush=.28,flushcol='b8706a',veins=.28,iris='b80c14',inner='ff5a28',glow=.30); 
def face(f,Q=1.,seed=1,base='dac6ba',lips='9c6a62',socket=.45,socketcol='6a4650',flush=.28,flushcol='b8706a',veins=.2,veincol=(.10,.10,.26),mottle=.55,lines=.0,lipgloss=.40,pores=.6,rough=.43,liner=0.,stub=0.,stubcol='6a6468',iris='b80c14',inner='ff5a28',glow=.30,pupil=.38,slit=None,sclera=None,gaze=(0,16.2,60.),brow=None,browm=None,browL=.085,brown=760,browr=.0019,browmess=.10,lashm=None,lash=(.045,.012,64,.0012),extra=None,scalp=None,browcol='1c1412',tone=(1.05,.70,.66),lines2=None,eyek=None,sss=.45):
    s=f.port(seed); b=s.b; b.grid()
    if hasattr(f,'full'): b.with_dress(f.full)
    ex0=extra; bp=np.array(brow,float) if brow is not None else None
    if bp is not None and BAKE_(): f.browp=(bp,rgb(browcol))
    def extra(V,c): # the skin under the hair has the colour of the hair; the light copy also gets painted brows
        if ex0 is not None: c=ex0(V,c)
        if scalp is not None: hl_,hc_,k_=scalp; m=(hl_(V)*k_*(V[:,1]>7.2))[:,None]; c=c*(1-m)+np.array(rgb(hc_))*m
        if False: # (now painted in texp.py)
            x=np.abs(V[:,0]); y=V[:,1]; d=np.full(len(V),9.); 
            for i in range(len(bp)-1): a=bp[i]; e=bp[i+1]-a; t=np.clip(((x-a[0])*e[0]+(y-a[1])*e[1])/(e@e),0,1); w=np.interp((i+t)/(len(bp)-1),[0,.5,1],[1.,1.,.45]); d=np.minimum(d,np.hypot(x-a[0]-e[0]*t,y-a[1]-e[1]*t)/w)
            m=(ss(.052,.022,d)*ss(.7,.9,V[:,2])*.93)[:,None]; c=c*(1-m)+np.array(rgb(browcol))*m
        return c
    if BAKE_(): liner=max(liner,.62 if f.hv.sex=='f' else .34) if hasattr(f.hv,'sex') else max(liner,.45); lashm0=lashm; lashm=None
    sk=skin_mat('skin',rgb(lips),veins=veins,veincol=veincol,mottle=mottle,lines=lines,lipgloss=lipgloss,pores=pores,rough=rough,liner=liner,tone=tone,sss=sss); skinpart(f,sk,rgb(base),socket=socket,socketcol=rgb(socketcol),flush=flush,flushcol=rgb(flushcol),stubble=stub,stubcol=rgb(stubcol),veinsf=lambda V:ss(.35,.7,np.abs(V[:,0]))*ss(8.1,8.4,V[:,1])*.8+ss(6.9,6.6,V[:,1])*.6,extra=extra)
    kw=dict(sclera=sclera) if sclera else {}
    if slit: kw['slit']=slit
    s.eyes(rgb(iris),glow=glow,pupil=pupil,gaze=getattr(f,'gaze',gaze),inner=rgb(inner),sc=b.sc,**kw); k=b.sc
    if lashm is not None: u,l,n,r=lash; s.lashes(lashm,up=u,low=l,n=n,r=r*k)
    if BAKE_(): fg=s.fangs; s.fangs=lambda m,x,L,r,out=.006:fg(m,x=x,L=L*1.12,r=r*1.45,out=out+.012)
    if brow is not None and not BAKE_(): s.brows(browm or lashm,brow,n=brown,w=(.034,.036,.012),L=browL,r=browr*k,mess=browmess)
    return s
def hm(melanin,red=.25,rough=.26,rnd=.18,coat=.05,name='hair'): return hair_mat(name,G,melanin=melanin,red=red,rnd=rnd,rough=rough,coat=coat)
def hc(col,rough=.28,rnd=.12,name='silver'): return hair_mat(name,G,col=col,rough=rough,rnd=rnd)
BROWM=[(.095,8.355),(.20,8.415),(.36,8.505),(.49,8.535),(.61,8.455)]; BROWF=[(.105,8.40),(.22,8.475),(.38,8.575),(.52,8.590),(.66,8.48)]; BROWH=[(.10,8.43),(.22,8.485),(.38,8.530),(.52,8.500),(.63,8.42)]
def freckles(k=.5,col='8a4a30'):
    def ex(V,c): x,y,z=V.T; h=.5+.5*np.sin(x*61+y*23)*np.sin(y*57-x*19)*np.sin(z*31+x*43); m=ss(.62,.80,h)*np.exp(-((y-7.95)/.28)**2)*ss(.8,1.1,z)*k; return c*(1-m[:,None])+np.array(rgb(col))*m[:,None]
    return ex
def makeup(e,lid='4a1c28',ck='a8505c',k=.62,k2=.40):
    def ex(V,col): x=np.abs(V[:,0]); y=V[:,1]; z=V[:,2]; f=ss(.6,1.,z); l=np.clip(ss(.30,.10,np.sqrt(((x-e[0]-.03)/1.15)**2+((y-e[1]-.05)/.75)**2))*f,0,1)[:,None]; col=col*(1-l*k)+np.array(rgb(lid))*l*k; c=ss(.24,.0,np.sqrt(((x-.52)/1.4)**2+((y-7.78+(x-.5)*-.5)/.6)**2))*f; return col*(1-c[:,None]*k2)+np.array(rgb(ck))*c[:,None]*k2
    return ex
def deadskin(seed=1,mouth=.8):
    "grey-green patches, dark round the eyes, a dark stained mouth"
    def ex(V,col):
        x,y,z=V.T; n=.5+.25*np.sin(x*3.1+y*2.3+seed)+.25*np.sin(y*4.7-z*3.9+seed*2); a=ss(.45,.85,n)[:,None]; col=col*(1-a*.5)+np.array(rgb('4c5a48'))*a*.5; h=.5+.5*np.sin(x*5.3+z*4.1+seed*3)*np.sin(y*6.1+seed); b=(ss(.80,.95,h)*.55)[:,None]; col=col*(1-b)+np.array(rgb('3a2430'))*b
        q=np.abs(x); f=ss(.8,1.1,z); m=np.clip(ss(.42,.18,np.sqrt((q/1.1)**2+((y-7.38)/.9)**2))*f*mouth*(.6+.4*np.sin(x*17+y*5)),0,1)[:,None]; m2=np.clip(ss(.10,.0,np.abs(x-.05*np.sin(y*9)))*ss(7.35,7.1,y)*ss(6.6,6.9,y)*f*mouth*.7,0,1)[:,None]; m=np.maximum(m,m2); return col*(1-m)+np.array(rgb('2a1012'))*m
    return ex
def furon(f,part,mat,L,n,D=None,rng=None,name='nfur',lift=.55,clump=.10,r=.0035,grav=.5,frizz=.05,spread=.18,Q=1.,where=None,col=None,seg=9):
    "fur on a sculpted part (fur trims, wolf skin)"
    import glob
    fl=[x for x in glob.glob(OUT+f.name+'_*_'+part+'.bin')]; x=[q for q in fl if '_h_' in q] if BAKE_() else [q for q in fl if '_p_' in q or '_h_' in q]; P,F,C=sculpted.load((x or fl)[0]); N=vnormals(P,F); rng=rng or np.random.RandomState(5); 
    if F.shape[1]==3: F=np.concatenate([F,F[:,:1]],1)
    q,m=scatter(P,N,F,int(n*Q),rng,where); d=D(q) if callable(D) else np.tile(np.array(D if D is not None else (0,-1.,.1)),(len(q),1)); l=L(q) if callable(L) else L; H=fur(q,m,l,d,rng,seg=seg,lift=lift,grav=grav,clump=clump,cl_amt=.6,frizz=frizz,spread=spread,lenvar=.45); W=f.gearw(q,part); H=f.bend(H,np.repeat(W[:,None],H.shape[1],1).reshape(-1,W.shape[1])) if getattr(f,'posed',False) else H; cc=col(q,rng) if callable(col) else None; strands(name,H,r*Q**-.5,r*.3*Q**-.5,mat,taper=.4,col=cc); return H
def BAKE_(): import fig; return fig.BAKE
# ---------------------------------------------------------------- what is stiff and hangs on one bone
def rig(f,head=(),boots=None,bootm=('boot','dark','belt','metal','leather','rubber','white','fur'),back=(),belt=(),collar=(),nk=None,extra=()):
    hv=f.hv; A=f.A; n=f.b.J['Neck'][1]; R=[]
    if belt: R.append(lambda P,k:((k in belt)&(P[:,1]>9.3)&(P[:,1]<11.0)&(A.armness(P)<0),{'Pelvis':.6,'Spine':.4}))
    if boots:
        for s in(1,-1): R.append(lambda P,k,s=s:((k in bootm)&(P[:,1]>1.45)&(P[:,1]<min(boots,4.7)+.12)&(P[:,0]*s>0)&(A.armness(P)<0),('L' if s>0 else 'R')+'_Calf'))
    if collar: R.append(lambda P,k:((k in collar)&(hv.I(P)[:,1]>5.9)&(P[:,1]>n-.35)&(np.abs(P[:,0])<2.3)&(A.armness(P)<.1),'Spine2'))
    if back: R.append(lambda P,k:((k in back)&(P[:,1]>10.2)&(P[:,2]<-.9),'Spine2'))
    if head: R.append(lambda P,k:((k in head)&(hv.I(P)[:,1]>7.3),'Head'))
    f.rigid=R+list(extra)
def full(f,prog,cell=.05): f.sculpt(prog,cell,f.name+'_u',uni=True); f.full=Field.file(OUT+f.name+'_u.grid'); return f.full
LEA=lambda n,c,r=.40:mats.leather(n,c,rough=r)
def chestr(names,y0=11.6,y1=15.2,b=None): return lambda P,k:((k in names)&(P[:,1]>y0)&(P[:,1]<y1)&(P[:,2]>.0)&(np.abs(P[:,0])<1.9),b or {'Spine2':.7,'Spine1':.3})
def capetop(f,w=2.05,off=.10,zs=-.30,nk=1.05,up=.10,n=29,**k):
    "the upper edge of a cape: over the shoulders and round the back of the neck, under the collar"
    x=np.linspace(-w,w,n); F=f.dress; ax=np.abs(x); y=np.full(n,17.4); z=np.full(n,zs)
    q=np.maximum(ax,nk); 
    for _ in range(160): y-=np.clip(F.d(np.stack([q,y,z],-1))-off,0,.3)*.7
    yn=y[ax>=nk].max()+up*(1-(ax/nk)**2); y=np.where(ax<nk,yn,y); zb=np.full(n,-3.4)
    for _ in range(90): zb+=np.clip(F.d(np.stack([x,y,zb],-1))-off,0,.3)*.8*(zb<zs)
    zb=np.minimum(zb,zs); k=ss(nk*.72,nk*1.05,ax); z=zb*(1-k)+zs*k
    P=np.stack([x,y,z],-1)
    for _ in range(6): P[1:-1]=(P[1:-1]*2+P[:-2]+P[2:])/4
    return P
def damask(a,b,s=.62,line=.10):
    "an old woven pattern: a net of pointed ovals with a flower in each"
    def f(g):
        q=g.n('ShaderNodeSeparateXYZ',Vector=g.attr('PQ','Vector')).outputs; u=g.mul(q[0],6.2832/s); v=g.mul(q[1],6.2832/(s*1.6)); cu,cv=g.m('COSINE',u),g.m('COSINE',v); n=g.add(cu,cv); an=g.m('ABSOLUTE',n); net=g.ss(line*2.2,line*1.2,an); pet=g.m('COSINE',g.mul(g.m('ARCTAN2',g.m('SINE',u),g.m('SINE',v)),6.)); r=g.add(2.,g.mul(n,-1.)); fl=g.ss(.06,-.06,g.add(r,g.add(-.42,g.mul(pet,-.16)))); r2=g.add(2.,n); fl2=g.ss(.06,-.06,g.add(r2,g.add(-.42,g.mul(pet,-.16)))); return g.mix(g.m('MAXIMUM',net,g.m('MAXIMUM',fl,fl2)),a,b)
    return f
def shoulderrig(mats_=('metal','gold','coat'),off=.14):
    def m(f,P,k): t=f.A.arm(P); return (k in mats_)&(P[:,1]>12.2)&(np.abs(P[:,0])>1.55)&(t<.72)&(f.bare.d(P)>off)
    return m

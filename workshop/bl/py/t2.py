import sys; sys.path.insert(0,'.')
from studio import *; from skin import *
OUT=sys.argv[1]; W=int(sys.argv[2]); SPP=int(sys.argv[3])
reset(W,W*5//4,SPP)
h=mh.Human('male',{'caucasian':1.},muscle=.75,weight=.38)
h.m('head/head-rectangular:.3 head/head-age:.35 head/head-fat:-.45 head/head-scale-vert:.15 forehead/forehead-scale-vert:.35 forehead/forehead-temple:-.25 cheek/*cheek-bones:.75 cheek/*cheek-volume:-.55 cheek/*cheek-inner:-.35 chin/chin-width:.12 chin/chin-prominent:.55 chin/chin-height:.25 chin/chin-bones:.55 chin/chin-cleft:.35 nose/nose-hump:.42 nose/nose-scale-vert:.18 nose/nose-width2:-.35 nose/nose-width3:-.35 nose/nose-point:-.18 nose/nose-greek:.25 nose/nose-nostrils-width:-.15 nose/nose-flaring:.22 mouth/mouth-scale-horiz:.10 mouth/mouth-upperlip-volume:-.12 mouth/mouth-cupidsbow:.3 eyes/*eye-scale:.22 eyes/*eye-corner2:.35 eyes/*eye-push1:-.1 eyebrows/eyebrows-angle:-.35 eyebrows/eyebrows-trans:-.18 ears/*ear-shape-pointed:1. ears/*ear-scale-vert:.55 ears/*ear-wing:.18 neck/neck-scale-horiz:.1')
h.e('eye-*-slit:.18 eyebrows-*-down:.35 mouth-corner-puller:.16 mouth-elevation:.10')
V,F,ids,fi=h.part('body'); c=np.array([0,8.2,.6]); inv={v:i for i,v in enumerate(ids)}
col=np.ones((len(V),3))*rgb('d9b9a6'); lips=np.unique(h.F[mh.faces_of('lips_solid')]); m=np.array([inv[i] for i in lips]); col[m]=rgb('8a4a48')
keep=V[:,1]>5.6; fk=keep[F].all(1); used=np.unique(F[fk]); re=-np.ones(len(V),int); re[used]=np.arange(len(used)); F2=re[F[fk]]
mat=human_skin('skin',None)
mesh('head',V[used],F2,mat,sub=3,attrs={'Col':col[used],'pore':np.ones(len(used)),'oil':np.zeros(len(used)),'veins':np.zeros(len(used))})
for s in 'lr':
    v=h.V[h.verts(f'helper-{s}-eye')]; ce=(v.min(0)+v.max(0))/2; R=(v[:,0].max()-v[:,0].min())/2; print(s,ce,R); eye([ce[0],ce[1],v[:,2].max()-R*1.02],R,[0,8.2,14],rgb('b0101a'),glow=.35)
lights(c); camera([0,7.75,.6],3.6)
render(OUT)

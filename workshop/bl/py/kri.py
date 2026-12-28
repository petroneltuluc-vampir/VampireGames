import sys,os; sys.path.insert(0,'.')
from studio import *; import mats, sculpted
OUT=sys.argv[1]; W=int(sys.argv[2]); SPP=int(sys.argv[3]); who=os.environ.get('WHO','krix'); F_=who=='vespira'
reset(W,W*5//4,SPP,threads=int(os.environ.get('TH','0')))
def chitin_mat(name,rough=.38,coat=.55,film=0.,filmior=1.7,metal=0.,sss=.12,radius=(.4,.6,.3),fine=34.,spec=.5):
    g=G(name); p=g.pos(); c=g.attr('Col'); cv=g.attr('cav','Fac'); ed=g.attr('edge','Fac'); n1=g.noise(p,2.6,6.,.65); n2=g.noise(p,14.,5.,.65); q=g.warp(p,.05,7.); v=g.voro(q,fine,'DISTANCE_TO_EDGE'); st=g.noise(g.vscale(p,(3,16,3)),2.,4.,.6)
    c=g.mix(g.mul(g.ss(.48,.74,n2),.45),c,g.mix(1.,c,(.50,.52,.50),'MULTIPLY')); c=g.mix(g.ss(.94,.50,cv),c,g.mix(1.,c,(.10,.10,.10),'MULTIPLY')); c=g.mix(g.mul(g.ss(.88,.52,ed),.40),c,g.mix(1.,c,(1.8,1.7,1.5),'MULTIPLY'))
    h=g.add(g.mul(g.ss(.0,.10,v),.30),g.add(g.mul(n2,.9),g.mul(st,.6))); b=g.bump(h,.36,.018); r=g.add(rough,g.mul(g.add(n1,-.5),.40)); k=dict(film=g.add(film,g.mul(n1,180.)),filmior=filmior) if film else {}
    return g.out(g.pbr(base=c,rough=r,metal=metal,normal=b,sss=sss,radius=radius,sssscale=.05,spec=spec,coat=coat,coatrough=.12,coatnormal=g.bump(n2,.12,.02),**k))
wetm=lambda n,rough=.18:(lambda g:g.out(g.pbr(base=g.attr('Col'),rough=rough,sss=.4,radius=(1.,.3,.2),sssscale=.06,spec=.6,coat=.6,coatrough=.08,normal=g.bump(g.noise(None,20.,4.,.6),.25,.015))))(G(n))
M=dict(skin=chitin_mat('skin',film=300. if F_ else 0.),skin2=wetm('sk2',.3),suit=chitin_mat('suit',rough=.30,coat=.9,film=360. if F_ else 420.,metal=.35,sss=0.),horn=mats.horn(),brow=chitin_mat('brow',rough=.3),tooth=mats.tooth(),mouth=wetm('mouth'),gold=mats.gold(),gem=mats.gem('gem',(1.,.16,.02) if not F_ else (.1,1.,.75),1.2))
sculpted.parts(who,M)
for l,sd in zip(open('../cc/out/%s.eyes'%who),(3,8)):
    v=np.array([float(x) for x in l.split()]); eye(v[:3],v[3],v[4:7],rgb('ff4a06') if not F_ else rgb('28e0b0'),slit=.13,glow=.55,seed=sd,sclera=(.30,.10,.05) if not F_ else (.12,.05,.18),inner=rgb('ffb030') if not F_ else rgb('d0ffe0'),dark=rgb('400802') if not F_ else rgb('102060'),iris_r=.88,limbal=.86)
if F_:
    from wings import wing; from groom import *
    for sd in (1,-1):
        wing('w1%d'%sd,sd,root=(.45,6.25,-.95),tip=(2.55,10.55,-1.55),lead=.42,trail=1.25,bend=.55,seed=2); wing('w2%d'%sd,sd,root=(.75,5.95,-1.05),tip=(3.65,8.10,-1.75),lead=.55,trail=.80,bend=.35,seed=5)
    rng=np.random.RandomState(4); n=52000; a=rng.rand(n)*2*np.pi; t=rng.rand(n)*2*np.pi; Ra,Rb,r0=.92,.80,.235; cx,cz=np.sin(a),np.cos(a); C=np.stack([cx*Ra,6.34+.16*np.abs(cx)-.13*cz,.02+cz*Rb],1); rd=nz(np.stack([cx/Ra,0*cx,cz/Rb],1)); N=rd*np.cos(t)[:,None]+np.array([0,1.,0])*np.sin(t)[:,None]; P=C+N*r0; ok=(N[:,1]>-.75); P,N,rd,a=P[ok],N[ok],rd[ok],a[ok]
    L=.34+.22*rng.rand(len(P)); S=fur(P,N,L,rd*.9+np.array([0,-.25,0]),rng,seg=9,lift=.9,grav=.55,clump=.13,cl_amt=.75,frizz=.16,spread=.16,lenvar=.45); k=rng.rand(len(P))[:,None]; f=np.clip(vnoise(a*5.,3)*1.3-.3,0,1)[:,None]; col=np.array(rgb('f2e2ee'))*(1-f*.75)+np.array(rgb('a24ab8'))*f*.75; col=col*(.65+.45*k)
    strands('ruff',S,.0042,.0012,hair_mat('ruff',G,rough=.42,rrough=.5,rnd=.2),col=np.clip(col,.01,.93),taper=.4)
lights(np.array([0,8.0,.5]),flip=F_); (camera([0,7.95,.6],3.2) if 'zoom' in sys.argv else camera([0,7.62,.6],6.1)); render(OUT,bloom=.5)

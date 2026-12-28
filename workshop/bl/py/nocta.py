import sys; sys.path.insert(0,'.')
from human import *; import faces, sculpted
OUT=sys.argv[1]; W=int(sys.argv[2]); SPP=int(sys.argv[3]); Q=float(sys.argv[4]) if len(sys.argv)>4 else 1.
reset(W,W*5//4,SPP,threads=int(os.environ.get('TH','0'))); b=Body(faces.nocta(1)); b.grid(); pose=make_pose(yaw=.22,pitch=.06,roll=-.05,body=-.14); s=Portrait(b,pose,seed=5)
def makeup(V,col):
    x=np.abs(V[:,0]); y=V[:,1]; z=V[:,2]; e=b.eyes['l'][0]; f=ss(.6,1.,z); lid=ss(.30,.10,np.sqrt(((x-e[0]-.03)/1.15)**2+((y-e[1]-.05)/.75)**2))*f; lid=np.clip(lid,0,1)[:,None]; col=col*(1-lid*.62)+np.array(rgb('4a1c28'))*lid*.62
    ck=ss(.24,.0,np.sqrt(((x-.52)/1.4)**2+((y-7.78+(x-.5)*-.5)/.6)**2))*f; return col*(1-ck[:,None]*.40)+np.array(rgb('a8505c'))*ck[:,None]*.40
sk=skin_mat('skin',rgb('6e0a18'),veins=.12,mottle=.35,lipgloss=.24,pores=.42,rough=.40,liner=.75); s.skin(sk,rgb('e2c4b4'),socket=.30,socketcol=rgb('8a5a68'),flush=.16,flushcol=rgb('c98078'),veinsf=lambda V:ss(.45,.75,np.abs(V[:,0]))*ss(8.1,8.4,V[:,1])+ss(6.8,6.5,V[:,1])*.7,extra=makeup)
s.eyes(rgb('b80c18'),glow=.22,pupil=.38,gaze=(0,7.6,30.),inner=rgb('ff6a30'))
hm=hair_mat('hair',G,melanin=.97,red=.2,rnd=.10,rough=.20,coat=.2); hb=hair_mat('hairb',G,melanin=.97,red=.2,rnd=.15,rough=.3)
s.lashes(hb,up=.105,low=.030,n=90,r=.0018); s.brows(hb,[(.105,8.40),(.22,8.475),(.38,8.575),(.52,8.590),(.66,8.48)],n=820,w=(.032,.036,.010),L=.080,r=.0017)
part=.12
def hl(P):
    x=np.abs(P[:,0]); az=np.arctan2(x,P[:,2]-.35); y=np.interp(az,[0,.15,.35,.60,.85,1.05,1.15,1.25,1.35,1.50,1.70,1.90,2.02,2.2,3.2],[8.96,8.99,9.00,8.95,8.80,8.62,8.40,8.05,8.00,8.42,8.48,8.44,7.95,7.55,7.45]); return ss(-.01,.05,P[:,1]-y)
def flow(p,t,r):
    n=len(p); sg=np.where(r[:,0]>part,1.,-1.); v=p-np.array([0,8.25,.20]); T=np.stack([sg*np.maximum(v[:,1],.05),-sg*v[:,0]*1.0-.12,-.62*ss(-.1,1.0,r[:,2])*ss(.9,.0,t)*np.ones(n)-.15],1); T=nz(T); fr=ss(-.15,.30,r[:,2]); lo=ss(8.25,7.75,p[:,1])[:,None]; fwd=(.55*fr-.10)*ss(7.7,6.9,p[:,1])*ss(1.15,.6,p[:,2]); dn=nz(np.stack([sg*(.10*ss(8.,7.2,p[:,1])-.05*ss(6.9,5.5,p[:,1])),-np.ones(n),fwd],1)); h=np.stack([np.sin(r[:,1]*23+r[:,0]*17),0*r[:,0],np.sin(r[:,2]*29+r[:,0]*23)],1)*.08; return nz(T*(1-lo)+dn*lo+h)
off=lambda q:.022+.16*ss(6.75,6.35,q[...,1]); gP,gN=s.scalp(2600,hl); L=3.2+1.0*s.rng.rand(len(gP)); top=ss(8.6,9.2,gP[:,1]); pa=ss(.02,.38,np.abs(gP[:,0]-part)); lay=(.03+.19*s.rng.rand(len(gP))*(1+.4*top))*(.25+.75*pa); GD=grow(gP,gN,L,flow,b,steps=56,off=off,layer=lay,lift=(.03+.27*pa)[:,None],stiff=.66)
P,N=s.scalp(int(105000*Q),hl); S=np.concatenate([children(GD[g],P[k],N[k],s.rng,clump=.70,spread=.050,frizz=.006,wave=.085,wavef=2.6,body=b,off=off,lenvar=.22)[0] for g,k in((gP[:,0]>part,P[:,0]>part),(gP[:,0]<=part,P[:,0]<=part))])
fz=(np.abs(S[:,:,0])<.62+.25*ss(8.7,9.1,S[:,:,1]))&(S[:,:,2]>.75)&(S[:,:,1]<8.93)&(S[:,:,1]>7.0); S=S[~fz.any(1)]; strands('hair',pose(S),.0026,.0010,hm,taper=.75)
s.fangs(mats.tooth(col=(.9,.84,.72)),x=.115,L=.095,r=.019,out=.004)
M=dict(suit=mats.velvet('suit',(.10,.004,.012),sheen=(1.,.25,.3),k=.8),metal=mats.steel('metal',rough=.24),gold=mats.gold(),cape=mats.velvet('cape',(.012,.010,.018),sheen=(.35,.35,.6),k=.5),red=mats.satin('red',(.36,.008,.014)),dark=mats.leather('dark',(.03,.02,.025)),gem=mats.gem('gem',(.75,.01,.03)))
bp=make_pose(body=-.14)
def pp(P,k):
    # diadem and choker belong to the head
    q=np.asarray(P); w=np.where((q[:,1]>8.6)&(q[:,2]>.3)&(np.abs(q[:,0])<.9),1.,0.); nk=(k in('gold','gem'))&(q[:,1]>6.5)&(q[:,1]<7.1)&(np.abs(q[:,0])<1.02); a=bp(q,0.); 
    if k in('gold','gem'): 
        m=w>0; a[m]=pose(q[m],1.); a[nk]=pose(q[nk])
    return a
sculpted.parts('nocta',M,pose=pp)
lights(np.array([0,8.0,.5]),flip=True); (camera([float(os.environ.get('ZX','0')),float(os.environ.get('ZY','7.95')),.6],float(os.environ.get('ZH','2.5'))) if 'zoom' in sys.argv else camera([0,7.42,.6],5.25)); render(OUT,bloom=.55)

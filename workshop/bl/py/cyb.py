import sys; sys.path.insert(0,'.')
from human import *; import faces, sculpted
OUT=sys.argv[1]; W=int(sys.argv[2]); SPP=int(sys.argv[3]); Q=float(sys.argv[4]) if len(sys.argv)>4 else 1.
who=os.environ.get('WHO','volt'); F_=who=='nyx'; sg=-1 if F_ else 1
reset(W,W*5//4,SPP,threads=int(os.environ.get('TH','0'))); b=Body(getattr(faces,who)(1)); b.grid(); by=-.14 if F_ else .12; pose=make_pose(yaw=.24 if F_ else -.24,pitch=.045,roll=-.04*sg*-1 if F_ else .03,body=by); s=Portrait(b,pose,seed=7)
def capy(P): x=np.abs(P[:,0]); az=np.arctan2(x,P[:,2]-.35); return np.interp(az,[0,.10,.25,.50,.75,.95,1.10,1.22,1.40,1.75,2.1,2.5,3.2],[8.70,8.80,8.90,8.86,8.72,8.50,8.10,7.74,7.60,7.58,7.45,7.36,7.34])
FP=np.array([.10,9.1,.115,8.56,.155,8.40,.128,8.22,.185,8.00,.30,7.80,.375,7.52,.46,7.83,.64,7.98,.84,8.20,.90,9.1]).reshape(-1,2)
def poly(x,y,P):
    d=np.full(x.shape,1e9); ins=np.zeros(x.shape,bool); n=len(P)
    for i in range(n):
        a=P[i]; c=P[i-1]; e=c-a; wx,wy=x-a[0],y-a[1]; t=np.clip((wx*e[0]+wy*e[1])/(e@e),0,1); d=np.minimum(d,(wx-e[0]*t)**2+(wy-e[1]*t)**2); k=((a[1]>y)!=(c[1]>y))&(x<e[0]*(y-a[1])/(e[1]+1e-12)+a[0]); ins^=k
    d=np.sqrt(d); return np.where(ins,-d,d)
def keep(V):
    cap=V[:,1]<capy(V)+.05; ear=s.earm<.35; lamp=(V[:,0]*sg>0)&(V[:,2]>.5)&(poly(np.abs(V[:,0]),V[:,1],FP)<-.025); return cap&ear&~lamp
base=rgb('6b4334') if not F_ else rgb('6f4438')
def make(V,col):
    x=np.abs(V[:,0]); y=V[:,1]; z=V[:,2]; e=b.eyes['l'][0]; f=ss(.6,1.,z)
    if F_: lid=ss(.28,.10,np.sqrt(((x-e[0]-.03)/1.15)**2+((y-e[1]-.05)/.75)**2))*f; col=col*(1-lid[:,None]*.6)+np.array(rgb('3a1440'))*lid[:,None]*.6
    return col
sk=skin_mat('skin',rgb('4a221e') if not F_ else rgb('5e1430'),veins=0.,mottle=.55,lipgloss=.36 if not F_ else .20,pores=.62 if not F_ else .42,rough=.42,sss=.30,radius=(1.,.42,.28),scale=.06,liner=.6 if F_ else .1,tone=(.92,.80,.80),coat=.04,spec=.50)
s.skin(sk,base,ymin=5.2,socket=.45,socketcol=rgb('2c1a1a'),flush=.22,flushcol=rgb('7a3c30'),keepf=keep,extra=make,stubble=0 if F_ else .22,stubcol=rgb('1c1416'))
live='l' if F_ else 'r'; ls=1 if F_ else -1
s.eyes(rgb('c01818') if not F_ else rgb('b81430'),only=live,glow=.30,pupil=.38,gaze=(0,7.7,30.),inner=rgb('ff6a30'),sclera=(.72,.66,.62))
hb=hair_mat('hairb',G,melanin=.98,red=.2,rnd=.15,rough=.3)
if F_: s.lashes(hb,up=.110,low=.030,n=90,r=.0018,sides=live); s.brows(hb,[(.105,8.40),(.22,8.475),(.38,8.565),(.52,8.575),(.66,8.47)],n=760,w=(.028,.032,.008),L=.070,r=.0016,sides=(ls,))
else: s.lashes(hb,up=.05,low=.018,n=60,r=.0015,sides=live); s.brows(hb,[(.10,8.355),(.20,8.41),(.36,8.49),(.50,8.515),(.62,8.44)],n=720,w=(.030,.034,.012),L=.070,r=.0017,sides=(ls,))
s.fangs(mats.tooth(col=(.9,.84,.72)),x=.118,L=.085 if F_ else .10,r=.018 if F_ else .022,out=.004)
gl=(.03,.46,1.) if not F_ else (.62,.06,1.)
M=dict(suit=mats.rubber('suit',(.016,.017,.022),rough=.5),metal=mats.steel('metal',rough=.26,scratch=.6),gold=mats.gold('gold',tint=(.86,.46,.22) if not F_ else (.95,.56,.40),rough=.22,old=.6),dark=mats.rubber('dark'),glow=mats.glow('glow',gl,1.5),gem=mats.lens('gem'),red=mats.rubber('red',(.30,.012,.016) if not F_ else (.20,.02,.26),rough=.35))
sculpted.parts(who,M,pose=lambda P,k:pose(P))
lights(np.array([0,8.0,.5]),flip=F_); (camera([0,7.95,.6],2.5) if 'zoom' in sys.argv else camera([0,7.42,.6],5.05)); render(OUT,bloom=1.)

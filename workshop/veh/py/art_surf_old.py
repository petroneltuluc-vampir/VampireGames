# the artwork on the surfboard: poured resin in the colours of a sunset, a bat in front of the sun, black ends with the edge of a bat's wing
import numpy as np, sys, os; from PIL import Image,ImageDraw; from scipy.ndimage import distance_transform_edt as edt,gaussian_filter
B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/out/'; K=1000; X0,X1,Z0,Z1=-.60,.60,-2.10,2.46; W,H=int((X1-X0)*K),int((Z1-Z0)*K); x,z=np.meshgrid((np.arange(W)+.5)/K+X0,Z1-(np.arange(H)+.5)/K); x=x.astype(np.float32); z=z.astype(np.float32)
def ss(a,b,t): t=np.clip((t-a)/(b-a),0,1); return t*t*(3-2*t)
def noise(x,y,seed,oc=5,g=.5):
    r=np.random.default_rng(seed+int(os.environ.get('SEED','0'))*50); T=r.random((64,64)).astype(np.float32); s=0; a=1.; t=0
    for k in range(oc):
        i=np.floor(x).astype(np.int32); j=np.floor(y).astype(np.int32); u=x-i; v=y-j; u=u*u*u*(u*(u*6-15)+10); v=v*v*v*(v*(v*6-15)+10); h=lambda a_,b_: T[(i+a_+k*17)&63,(j+b_+k*29)&63]; s=s+a*((h(0,0)*(1-u)+h(1,0)*u)*(1-v)+(h(0,1)*(1-u)+h(1,1)*u)*v); t+=a; a*=g; x=x*2.03+5.2; y=y*2.03+1.7
    return s/t
def ramp(t,S): t=np.clip(t,0,1); p=[a for a,_ in S]; c=np.array([b for _,b in S],float)/255; return np.stack([np.interp(t,p,c[:,k]) for k in range(3)],-1)
# colours that ran into each other: the place is bent by noise, and the result bent once more
def pour():
    a=noise(x*1.5+3,z*.62,1,3); b=noise(x*1.5+9,z*.62+4,2,3); u=x*1.7+1.9*(a-.5)+.35*np.sin(z*1.5+3*b); v=z*.40+1.2*(b-.5); c=noise(u*1.3,v*1.5,3,3); d=noise(u*1.3+7,v*1.5+3,4,3); e=noise(u*1.1+1.9*c,v*1.0+1.9*d,5,5,.42); f=e*2.7+.5*c-z*.13+.16*noise(u*5,v*3,8,3); t=f-np.floor(f); tri=1-np.abs(2*t-1); return e,f,tri,noise(u*9+3*c,v*4+3*d,6,4)
e,f,tri,fine=pour()
S=[(0,(74,6,26)),(.10,(120,8,24)),(.24,(206,28,14)),(.42,(255,92,12)),(.62,(255,150,22)),(.80,(255,208,60)),(.93,(255,238,170)),(1,(255,250,226))]
t=ss(0,1,tri)*(.66+.10*(z+2)/4.4)+.26*ss(-1.3,1.3,z)-.05+.12*(fine-.5); C=ramp(t,S)
line=ss(.055,.018,np.abs(tri-.10+.05*(fine-.5))); C=C*(1-line[...,None]*.85)+np.array([40,4,26])/255*line[...,None]*.85                         # dark veins
gold=ss(.030,.010,np.abs(tri-.66+.06*(fine-.5)))*ss(.42,.56,e); C=C*(1-gold[...,None]*.9)+np.array([255,232,150])/255*gold[...,None]*.9                 # light veins
cell=noise(x*26,z*17,11,2); pass
mask=np.ones((H,W),np.float32); carbon=np.zeros((H,W),np.float32)
def lay(a,col,m=0.): global C,mask; a=np.asarray(a,np.float32); C=C*(1-a[...,None])+np.asarray(col,np.float32)/255*a[...,None]; mask=mask*(1-a)+m*a
aa=1.5/K
def fill(d): return ss(aa,-aa,d)
# the outline of the board, for the lines that follow it
O=np.array([2.40,0,2.30,.062,2.12,.170,1.82,.305,1.40,.430,.90,.505,.25,.530,-.45,.508,-1.05,.450,-1.55,.355,-1.90,.240,-2.04,.150,-1.95,.060,-1.86,.0]).reshape(-1,2); O=np.concatenate([O,O[-2:0:-1]*[1,-1]])
def soft(P,sub=14): n=len(P); r=[]; [r.append(.5*((2*P[i])+(P[(i+1)%n]-P[i-1])*s+(2*P[i-1]-5*P[i]+4*P[(i+1)%n]-P[(i+2)%n])*s*s+(3*P[i]-P[i-1]-3*P[(i+1)%n]+P[(i+2)%n])*s**3)) for i in range(n) for s in np.arange(sub)/sub]; return np.array(r)
def dist(P): # signed distance to a closed line of points (z,x)
    im=Image.new('L',(W,H),0); ImageDraw.Draw(im).polygon([((q[1]-X0)*K,(Z1-q[0])*K) for q in P],fill=255); a=np.asarray(im)>0; return ((edt(~a)-edt(a))/K).astype(np.float32)
o=dist(soft(O))
# the sun and the bat
cz=1.115; r=np.hypot(x,z-cz); R=.268; sun=r-R; g=ramp(ss(-.27,.27,z-cz),[(0,(255,120,20)),(.45,(255,190,40)),(1,(255,246,176))]); a=fill(sun); rays=ss(.0,.006,np.sin(np.arctan2(x,z-cz)*36)*.012*ss(R+.13,R+.02,r)); 
lay(ss(R+.115,R+.03,r)*rays*.85,(255,226,120),1.); lay(fill(np.abs(sun)-.0175),(28,8,22)); C=C*(1-a[...,None])+g*a[...,None]; mask=mask*(1-a); lay(fill(np.abs(sun)-.0055),(255,232,170)); st=np.sin((z-cz)*150)*.5+.5; lay(a*ss(.86,.95,st)*ss(-.02,-.10,z-cz)*.55,(200,50,20))
def bat(s,cx,cz_,turn=0.):
    P=[(0,-7.2),(1.1,-6.2),(2.5,-10.4),(3.5,-6.6),(3.4,-3.6),(5.0,-1.6),(7.6,-2.6),(10.2,-5.8),(12.0,-9.8),(13.0,-7.2),(17.0,-6.8),(21.4,-5.0),(25.6,-1.6),(28.6,3.4),(25.2,1.4),(22.0,1.6),(19.8,4.0),(18.6,7.2),(16.6,4.4),(14.0,3.4),(11.6,4.6),(9.8,8.0),(8.0,5.2),(5.6,4.4),(3.6,6.0),(2.2,9.0),(0,13.4)]; P=[(-1*(q[1]),q[0]) for q in P]; P=np.array(P+[(q[0],-q[1]) for q in P[-2:0:-1]])*s; c,s_=np.cos(turn),np.sin(turn); P=np.stack([P[:,0]*c-P[:,1]*s_+cz_,P[:,0]*s_+P[:,1]*c+cx],-1); return dist(P)
b=bat(.0122,0,cz-.004); lay(fill(b-.010),(255,214,120)); lay(fill(b),(20,8,18)); 
for s,cx,z_,tu in((.0030,.30,.62,.35),(.0024,-.33,.70,-.4),(.0021,.36,1.42,.2),(.0026,-.31,1.50,-.3),(.0018,.22,1.66,.1)): lay(fill(bat(s,cx,z_,tu)),(24,6,20))
# black ends with the scallops of a wing, cream and gold line
def ends(d,w1=.010,w2=.0045):
    lay(fill(np.abs(d-.028)-w1),(24,6,20)); lay(fill(np.abs(d-.006)-w2),(255,232,170)); a=fill(d); lay(a,(17,15,20)); return a
sc=lambda n,p,h: h*np.abs(np.sin(np.pi*n*x/.5+p))**.75
carbon+=ends((1.63-.13*np.abs(x)/.4-sc(1.5,np.pi/2,.17))*1.-z); carbon+=ends(z-(-1.30+.10*np.abs(x)/.4+sc(1.5,np.pi/2,.15)))
# rim: a black line and a cream one all round
rim=o+.040; lay(fill(np.abs(rim)-.0085)*(1-carbon),(24,6,20)); lay(fill(np.abs(rim+.017)-.0030)*(1-carbon),(255,232,170)); lay(fill(np.abs(o+.030)-.0035)*carbon,(255,206,96)); lay(fill(np.abs(x)-.0045)*(1-carbon)*(np.abs(z-cz)>R+.02),(60,8,24))
yy=ss(.55,.9,t)*(mask>.5)
im=np.concatenate([np.clip(C,0,1),np.clip(carbon,0,1)[...,None]],-1); Image.fromarray((im*255+.5).astype(np.uint8),'RGBA').save(B+'art-surf.png'); Image.fromarray((np.stack([mask,mask*0,mask*0],-1)*255).astype(np.uint8)[::2,::2]).save(B+'art-surf-m.png'); q=Image.fromarray((np.clip(C,0,1)*np.where(o<0,1,.15)[...,None]*255).astype(np.uint8)); q=q.rotate(90,expand=True).resize((1140,300)); q.save(B+'art-look%s.png'%os.environ.get('SEED','')); print(W,H)

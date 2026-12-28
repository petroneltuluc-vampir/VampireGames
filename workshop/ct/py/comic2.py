# the ground and the plain building materials as drawings. Same measures as ground2.py.   comic2.py name ...  -> cpic/<name>.png
import sys,os; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ct/py'); import comic; from comic import *; import tex as T, ground2 as G; from tex import h1,rows,rrect,fb
hx=comic.hexl
def res(rgb,edges,ppm=None): h,w=rgb.shape[:2]; return dict(rgb=rgb.astype(np.float32),d=ink(edges,0.,w) if edges else np.full((h,w),99.,np.float32),glass=np.zeros((h,w),bool),ppm=T.PX)
def flat(c): return np.ones(T.X.shape+(3,),np.float32)*hx(c)
def lay(a,m,c): return np.where(m[...,None],hx(c) if isinstance(c,str) else c,a)
def poly(pts,thick,n=None): # lines through points (metres), seamless
    m=np.zeros((T.NY,T.NX),np.uint8)
    for P in pts:
        for ox in(-T.W,0,T.W):
            for oy in(-T.H,0,T.H): q=np.array([((x+ox)*T.PX,(T.H-(y+oy))*T.PX) for x,y in P]); cv2.polylines(m,[np.round(q*8).astype(np.int32)],False,1,thick,cv2.LINE_8,3)
    return m>0
def walk_line(r,x,y,a,n,step=.12,wild=.5):
    P=[(x,y)]
    for i in range(n): a+=r.normal()*wild; x+=np.cos(a)*step; y+=np.sin(a)*step; P.append((x,y))
    return P
def smooth(seed,lo): return fb(seed,3.,lo,1.8)
def tufts(r,n,s,W=None): # small strokes of grass
    L=[]
    for _ in range(n):
        x,y=r.uniform(0,T.W),r.uniform(0,T.H)
        for e in(-1,0,1): L.append([(x+e*s*.25,y),(x+e*s*.8,y+s*r.uniform(.8,1.3))])
    return L
def road(kind):
    G.grid(62/11,5.5,1024); r=np.random.default_rng(50+kind); X,Y=T.X,T.Y; a=flat('#565464'); a=lay(a,(smooth(60+kind,.35)>1.62)&(Y>.4),'#504e5d'); a=lay(a,Y>T.H-.42+.03*smooth(9,.2),'#3d3b49'); L=[]; E=[]
    for i in range(3): L.append(walk_line(r,r.uniform(0,T.W),r.uniform(1,5),r.uniform(0,6.3),9,.17))
    L+=[walk_line(r,*P[4],r.uniform(0,6.3),4,.13) for P in L[:3]]; E.append((poly(L,1),.2))
    def paint(x0,x1): 
        nonlocal a
        m=(Y<.07)&(X>x0)&(X<x1); a=lay(a,m,'#dccfa6')
    if kind==0: paint(.35,2.75)
    if kind==1:
        d=np.minimum(np.minimum(X-1.0,3.05-X),np.minimum(Y-1.55,4.15-Y)); a=lay(a,d>0,'#3b3947'); E.append((np.abs(d)<.012,.6)); R=np.hypot(X-4.45,Y-2.0); a=lay(a,R<.40,'#2f2d38'); a=lay(a,R<.33,'#6a5f5c'); E.append(((np.abs(R-.40)<.008)|(np.abs(R-.33)<.006),.8)); q=(np.abs(((X-4.45)/.11)%1-.5)<.16)&(np.abs(((Y-2.0)/.11)%1-.5)<.16)&(R<.27); a=lay(a,q,'#4a4143'); paint(1.6,4.0)
    if kind==2:
        f=smooth(77,.25)*.5+1.9*np.exp(-(((X-2.8)/1.15)**2+((Y-2.7)/.95)**2))-1.05; m=f>0; dx,dy,i,u,v,w,rr=rows(int(T.H/.23),lambda q:[(q%2)*.14+j*T.W/20+(h1(q*97+j,3)-.5)*.05 for j in range(20)],20,.012); st=rrect(dx,dy,.05)>.018; c=np.where((h1(i,5)<.3)[...,None],hx('#7a7280'),np.where((h1(i,5)<.6)[...,None],hx('#6a6371'),hx('#726a78'))); a=np.where((m&~st)[...,None],hx('#393643'),a); a=np.where((m&st)[...,None],c,a); E.append((np.abs(f)<.018,.8)); paint(.6,3.0)
    return res(a,E)
def walk(kind):
    G.grid(3,3,1024); s=400+kind*13; r=np.random.default_rng(s); dx,dy,i,u,v,w,q=rows(4,lambda q:[(q%2)*.5+j*1.0 for j in range(3)],s,.0015); k=h1(i,s+5); a=flat('#a39dab'); E=[(np.minimum(dx,dy)<.0016,.15)]; L=[walk_line(r,r.uniform(0,3),r.uniform(0,3),r.uniform(0,6.3),6,.13) for _ in range(2 if kind else 1)]; E.append((poly(L,1),.0)); X,Y=T.X,T.Y
    if kind:
        x0,x1,y0,y1=1.75,2.65,1.75,2.35; d=np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y)); a=lay(a,d>0,'#5b5563'); a=lay(a,(d>.05)&(np.abs(((X-x0)/.09)%1-.5)<.30),'#23212b'); E.append((np.abs(d)<.006,.9)); 
        for _ in range(5): x,y=r.choice([.5,1.,1.5,2.,2.5,3.]),r.choice([.75,1.5,2.25,3.]); t=[[(x+e*.02,y),(x+e*.055,y+.09+.03*r.random())] for e in(-1,-.3,.4,1)]; m=poly(t,7); a=lay(a,m,'#66803e'); E.append((poly(t,1),.0))
    return res(a,E)
def cobble():
    G.grid(4,4,1024); dx,dy,i,u,v,w,q=rows(20,lambda q:[(q%2)*.12+j*.25+(h1(q*97+j,3)-.5)*.05 for j in range(16)],31,.010); d=rrect(dx,dy,.05); st=d>.013; a=flat('#6b6472'); f=smooth(33,.45); e=(~st)&(f>.35); return res(a,[(e,-1.2)])
def grass():
    G.grid(4,4,1024); r=np.random.default_rng(8); a=flat('#5c6c40'); a=lay(a,smooth(41,.4)>1.0,'#4a5832'); a=lay(a,smooth(43,.4)>1.45,'#745c49'); t=tufts(r,26,.10); a=lay(a,poly(t,7),'#7d9050'); return res(a,[(poly(t[::2],1),.0)])
def dirt():
    G.grid(4,4,1024); r=np.random.default_rng(9); a=flat('#745c49'); a=lay(a,smooth(51,.4)>1.0,'#5d4939'); X,Y=T.X,T.Y; e=np.zeros(X.shape,bool)
    for _ in range(26): x,y,s=r.uniform(.1,3.9),r.uniform(.1,3.9),r.uniform(.02,.05); q=np.hypot((X-x)/1.3,Y-y)-s; a=lay(a,q<0,'#8a7c74'); e|=np.abs(q)<.004
    t=tufts(r,8,.09); a=lay(a,poly(t,6),'#6d7f45'); return res(a,[(e,.2),(poly(t,1),.0)])
def roof():
    G.grid(3,3,1024); X,Y=T.X,T.Y; a=flat('#403d49'); a=lay(a,((Y%1)<.10),'#383541'); m=np.minimum(np.minimum(X-1.1,2.05-X),np.minimum(Y-1.25,1.95-Y)); a=lay(a,m>0,'#4b4855'); return res(a,[(np.abs((Y%1)-.10)<.004,.2),(np.abs(m)<.005,.3)])
def slate():
    G.grid(3,3,1024); nr=12; dx,dy,i,u,v,w,q=rows(nr,lambda q:[(q%2)*.125+j*.25 for j in range(12)],531,.0014); vv=(T.Y%(T.H/nr)); k=h1(i,5); a=flat('#4d546c');  return res(a,[(vv<.006,.6),((dx<.003)&(k<.62),.0)])
def ashlar(c,c1,c2,seed,W0=3.): # big stones, only some of them drawn
    G.grid(3.,3.2,1024); hs=8; dx,dy,i,u,v,w,q=rows(hs,lambda q:[(q%2)*.375+j*.75+(h1(q*7+j,seed)-.5)*.16 for j in range(4)],seed,.004); k=h1(i,seed+1); a=flat(c); d=rrect(dx,dy,.012); e=(d<.0035)&((k<.30)|(k>.80)); return res(a,[(e,.2)])
def stone(): return ashlar('#a59c98','#9a918e','#b0a7a2',21)
def stoneD(): return ashlar('#776d7a','#645b67','#776e7a',22)
def wood():
    G.grid(2,2,1024); r=np.random.default_rng(4); nb=8; k=np.floor(T.Y/T.H*nb).astype(int); v=(T.Y/T.H*nb)%1; e=np.minimum(v,1-v)*T.H/nb; t=h1(k,553); a=flat('#9b6c45'); a=lay(a,t<.30,'#916440'); L=[]
    for q in range(nb):
        for _ in range(2): x=r.uniform(0,2); y=(q+r.uniform(.25,.75))*T.H/nb; l=r.uniform(.25,.6); L.append([(x,y),(x+l*.5,y+r.normal()*.008),(x+l,y)])
    return res(a,[(e<.004,.8),(poly(L,1),-.2)])
def rust(): G.grid(2,2,1024); a=flat('#a89f98'); a=lay(a,smooth(61,.12)>1.0,'#a1633b'); a=lay(a,smooth(61,.12)>1.45,'#83462a'); return res(a,[])
def concrete(): G.grid(3,3,1024); r=np.random.default_rng(6); a=flat('#96919a'); a=lay(a,smooth(71,.4)>1.1,'#8c8791'); return res(a,[(poly([walk_line(r,.7,2.2,.4,7,.12)],1),.0)])
def white(): G.grid(3,3,1024); return res(flat('#ece7de'),[])
def canvas(): G.grid(2,2,1024); X=T.X; a=flat('#eee6d6'); a=lay(a,((X/.5)%1)>.82,'#ddd3c0'); return res(a,[(np.abs((X%.5)-.02)<.0025,.0)])
def bark():
    G.grid(1.5,1.5,1024); f=X=T.X; w=.05*np.sin(T.Y/T.H*2*np.pi*2)+.03*np.sin(T.Y/T.H*2*np.pi*3+1)+.012*fb(5,.6,.05,1.4); q=((T.X+w)/T.W*7)%1; k=np.floor((T.X+w)/T.W*7).astype(int)%7; a=flat('#6b5148'); a=lay(a,(h1(k,3)<.4),'#5d453e'); a=lay(a,(h1(k,3)>.75),'#7a5e53'); y=(T.Y/T.H+h1(k,8))%1; gap=(np.abs(y-.5)<.10*h1(k,9)+.03); return res(a,[((np.abs(q-.02)<.028)&~gap,.8)])
J={'road0':lambda:road(0),'road1':lambda:road(1),'road2':lambda:road(2),'walk0':lambda:walk(0),'walk1':lambda:walk(1),**{f.__name__:f for f in(cobble,grass,dirt,roof,slate,stone,stoneD,wood,rust,concrete,white,canvas,bark)}}
if __name__=='__main__':
    from PIL import Image
    for n in sys.argv[1:] or J: p=J[n](); A,g=sheet(p,512,512); Image.fromarray((preview(A,2)*255).astype(np.uint8)).save(S+f'cpic/{n}.png'); print(n,p['rgb'].shape,flush=True)

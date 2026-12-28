# the pictures of the cars:  cpaint.py real|comic  ->  low/cars-<style>-c.png (colour + class) and -n.png (relief + gloss)
import sys,os,time,numpy as np,cv2; from multiprocessing import Pool; from scipy.ndimage import distance_transform_edt; from PIL import Image,ImageDraw,ImageFont
D=os.path.dirname(os.path.abspath(__file__))+'/'; RES=2048; R2=RES*2; OTHER,PANE=.45,.10; STYLE=sys.argv[1] if len(sys.argv)>1 else 'real'; COM=STYLE=='comic'; T0=time.time(); NAMES='city sedan pickup hearse ambu bus'.split()
PAINT,TRIM,STEEL,DARK,RUBBER,CHROME,AMBER,SEAT,GLOW,RED,GLASS,WOOD,PLATE,INNER,GRILL,EYE,BLUE,LENS,CLOTH,WHITE=range(20)
def srgb(x): x=np.clip(x,0,1); return np.where(x<.0031308,x*12.92,1.055*x**(1/2.4)-.055)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
TB=np.random.default_rng(5).random(1<<14).astype(np.float32)
def vn(p):
    i=np.floor(p).astype(np.int64); f=(p-i).astype(np.float32); f=f*f*(3-2*f); X=[i[:,0]*73856093,(i[:,0]+1)*73856093]; Y=[i[:,1]*19349663,(i[:,1]+1)*19349663]; Z=[i[:,2]*83492791,(i[:,2]+1)*83492791]; h=lambda a,b,c: TB[(X[a]^Y[b]^Z[c])&16383]; L=lambda a,b,t: a+(b-a)*t
    return L(L(L(h(0,0,0),h(1,0,0),f[:,0]),L(h(0,1,0),h(1,1,0),f[:,0]),f[:,1]),L(L(h(0,0,1),h(1,0,1),f[:,0]),L(h(0,1,1),h(1,1,1),f[:,0]),f[:,1]),f[:,2])
def fbm(p,k,o=4): 
    s=0; a=.5; 
    for i in range(o): s=s+a*vn(p*k+i*17.3); k*=2.07; a*=.5
    return s/(1-.5**o)
# which windows show a room in the near copy (the others keep what lies behind the glass, painted), and the reach of the wipers: middle x, y, inner and outer radius
ROOM=dict(city=lambda p:np.ones(len(p),bool),sedan=lambda p:np.ones(len(p),bool),pickup=lambda p:np.ones(len(p),bool),hearse=lambda p:(p[:,2]>-.33)|(p[:,2]<-2.25),ambu=lambda p:p[:,2]>1.5,bus=lambda p:np.ones(len(p),bool))
WIPE=dict(city=(.10,.93,.14,.50),sedan=(.08,1.0,.12,.40),pickup=(.08,1.21,.14,.55),hearse=(.08,1.0,.14,.54),ambu=(.08,1.37,.16,.62),bus=(.10,1.18,.3,1.0))
FLAT={PAINT:None,TRIM:(.030,.030,.036),STEEL:(.36,.36,.39),DARK:(.012,.012,.016),RUBBER:(.022,.022,.027),CHROME:(.62,.64,.70),AMBER:(.90,.34,.03),SEAT:(.16,.06,.05),RED:(.66,.03,.03),GLASS:(.045,.065,.10),PLATE:(.70,.70,.64),INNER:(.06,.055,.06),BLUE:(.03,.13,.72),LENS:(.86,.88,.84),CLOTH:None,WHITE:(.8,.8,.8)}
INKC=np.float32([.0041,.0031,.0062])
def paint(car,k,H,n0,own):
    m=H['m'].astype(int); p=H['p'].astype(np.float32).copy(); c=H['c'].astype(np.float32).copy(); ao=np.clip(H['ao'],0,1); cav=H['cav']; ed=H['edge']; N=H['n']; q=p.copy(); q[:,0]=np.abs(q[:,0]); bad=m<0; W=k in('w','t'); n=len(m)
    if car in('city','sedan','pickup','hearse'): c[m==PAINT]=1. # the game gives the colour
    a=np.full(n,OTHER,np.float32); gl=np.zeros(n,np.float32); up=np.clip(N[:,1],0,1)
    if COM:
        for i,v in FLAT.items():
            if v is not None: c[m==i]=v
        c[m==PAINT]=c[m==PAINT]; a[m==PAINT]=1; gl[(m==CHROME)]=1; g=m==GLASS; a[g]=PANE; c[g]=np.array([.05,.075,.12],np.float32)+np.float32([.05,.07,.10])*(((q[g,2]*.9+q[g,0]*.9-q[g,1])*1.6)%1>.72)[:,None]; back=H['m2']==CLOTH; b=g&back; c[b]=c[b]*.35+H['c2'][b]*.75; sh=np.where((m==PAINT)|g,1.,.66+.34*ss(.06,.30,ao)); c=c*sh[:,None]; ink=(cav<.86)&(k!=2)&(m!=GLASS); c[ink]=INKC;  gl=np.where(m==CHROME,1,gl); return c,a,gl,bad
    f1=fbm(q,2.6,4); f2=fbm(q+9,11.,4); f3=fbm(q+3,47.,3); dirt=np.float32([.105,.086,.064]); dust=np.float32([.165,.150,.128]); shade=ao*.92+.08
    def put(sel,col,s=1.): c[sel]=col*s
    P=m==PAINT
    if P.any():
        w=c[P]*(.90+.16*(f1[P]-.5)+.10*(f2[P]-.5))[:,None]; gap=ss(.97,.55,cav[P]); w=w*(1-gap[:,None])+dirt*.35*gap[:,None]; du=np.clip(up[P]*.30*ss(.35,.75,f1[P])+.16*ss(.55,.80,f2[P]),0,.45); w=w*(1-du[:,None])+dust*2.4*du[:,None]; scr=ss(.80,.86,vn(q[P]*np.float32([6,140,5])+f1[P][:,None]*3))*ss(.55,.70,f1[P]); w=w*(1+.35*scr[:,None]); c[P]=w
        low=ss(.95,.25,q[P,1]/(2.2 if car=='bus' else 1.4 if car in('ambu','pickup') else 1.)); aff=np.clip(.62*f1[P]+.28*f2[P]+.22*f3[P]-.36+.20*low+.55*ss(.92,.45,ed[P])+.18*ss(.98,.7,cav[P]),0,1); a[P]=1-.17*np.round(aff*12)/12; gl[P]=0
    s=m==TRIM; c[s]=c[s]*(.75+.55*f1[s])[:,None]*(1+.8*ss(.75,.35,ed[s]))[:,None]; d=(.12+.45*up[s])*ss(.35,.7,f2[s]); c[s]=c[s]*(1-d[:,None])+dust*.8*d[:,None]; gl[s]=.12
    s=m==DARK; c[s]=c[s]*(.7+.6*f1[s])[:,None]
    s=m==RUBBER; d=(.30*ss(.35,.75,f1[s])+.35*ss(1.,.6,cav[s]))*(1. if W else .4); c[s]=c[s]*(.8+.5*f2[s])[:,None]*(1-d[:,None])+dust*.55*d[:,None]
    s=m==STEEL; r=ss(.60,.72,.5*f1[s]+.35*f2[s]+.15*f3[s]+.10*ss(1.,.7,cav[s])); c[s]=c[s]*(.55+.6*f1[s])[:,None]*(1-.35*ss(1.,.6,cav[s]))[:,None]; c[s]=c[s]*(1-r[:,None])+np.stack([.17+.10*f3[s],.065+.04*f3[s],.026+.012*f3[s]],1)*r[:,None]; gl[s]=.42*(1-r)
    s=m==CHROME; r=ss(.62,.74,.42*f1[s]+.30*f2[s]+.30*f3[s]+.14*ss(.9,.4,ed[s])); c[s]=c[s]*(.80+.25*f1[s])[:,None]; c[s]=c[s]*(1-r[:,None])+np.stack([.16+.12*f3[s],.065+.05*f3[s],.028+.016*f3[s]],1)*r[:,None]; gl[s]=1-.9*r
    for i,g in((AMBER,.5),(RED,.5),(BLUE,.5),(LENS,.55)):
        s=m==i; k1=(.55+.75*ss(.45,1.,cav[s]))*(.85+.3*f1[s]); 
        if i==LENS: k1=k1*(.45+.75*ss(.35,.95,ed[s]*cav[s]))*.85
        c[s]=c[s]*k1[:,None]; d=.25*ss(.4,.8,f1[s]); c[s]=c[s]*(1-d[:,None])+dust*.8*d[:,None]; gl[s]=g*(1-d)
    s=m==CLOTH; c[s]=c[s]*(.75+.5*f2[s])[:,None]; s=m==SEAT; c[s]=c[s]*(.7+.6*f3[s])[:,None]
    s=m==PLATE; c[s]=c[s]*.8 if k==2 else .02; # the numbers come on top s=m==WHITE; c[s]*=.8
    c*=shade[:,None]
    if W: c*=.92
    G=m==GLASS
    if G.any():
        x,y,z=q[G].T; Ng=N[G]; edge=np.clip(-H['win'][G],0,.24); rim=ss(.0,.022,edge); fr=Ng[:,2]>.30; du=.10+.38*ss(.32,.78,f1[G])+(0 if k==0 else .30)*ss(.10,.0,edge)*(.6+.8*f2[G])+.22*ss(.2,.7,Ng[:,1])*f2[G]; wx,wy,r0,r1=WIPE[car]; r=np.hypot(x-wx,(y-wy)*(1.25 if car!='bus' else 1.)); arc=ss(r0-.02,r0+.02,r)*ss(r1+.012,r1-.012,r)*fr; du=du*(1-.80*arc)+.18*np.exp(-((r-r1)/.012)**2)*fr; du=np.clip(du,0,.9)
        near=ROOM[car](p[G])&(k==0)
        A=np.repeat((du*rim)[:,None],3,1); m2=H['m2'][G].astype(int); in_=H['c2'][G]*np.clip(H['ao2'][G],0,1)[:,None]*np.where(m2==CLOTH,.9,.55)[:,None]; in_=np.where((m2==-2)[:,None],np.float32([.010,.011,.018]),in_); cloth=m2==CLOTH; B=in_*(1-.55*du[:,None])+dust*.42*du[:,None]
        c[G]=np.where(near[:,None],A,B); a[G]=np.where(cloth&~near,OTHER,PANE); gl[G]=np.where(near,edge/.24,np.where(cloth,.5,0.)) # near: how far to the rim of the window
    return np.clip(c,0,1),a,gl,bad
def one(car):
    Z=np.load(D+'low/'+car+'.hit.npz'); R=[]
    for k in(0,1,2,'w','t'):
        H=Z[f'H{k}']; n0=Z[f'n{k}']; own=Z[f'o{k}']; c,a,g,bad=paint(car,k,H,n0,own); dn=H['n']-n0; dn[bad]=0; R.append((Z[f'px{k}'],c.astype(np.float32),a.astype(np.float32),g.astype(np.float32),dn.astype(np.float32),bad,own))
    print(car,'painted %.1fs'%(time.time()-T0),flush=True); return [np.concatenate([r[i] for r in R]) for i in range(7)]
def signs(W,H): # 1.60 x 1.20 m, y down
    F=lambda n,s: ImageFont.truetype(D+'../fonts/'+n+'.ttf',int(s*W/1.6)); im=Image.new('RGB',(W,H),(20,20,22)); d=ImageDraw.Draw(im); u=W/1.6; rng=np.random.default_rng(3)
    P=['VG 1313','NOX 66','B 1897','HV 0713','ASH 404','RIP 21','OLD 77','BAT 9','CVR 199']
    for i,t in enumerate(P):
        x,y=(i%3)*.5333,(i//3)*.125; box=[x*u+1,y*u+1,(x+.5333)*u-2,(y+.125)*u-2]; bg,fg=[((206,200,182),(24,24,28)),((196,176,96),(26,22,18)),((30,34,44),(210,206,190))][i%3]; d.rounded_rectangle(box,radius=.012*u,fill=bg,outline=fg,width=max(1,int(.005*u))); f=F('fjalla-one',.098); b=d.textbbox((0,0),t,font=f); d.text(((box[0]+box[2]-b[2]-b[0])/2,(box[1]+box[3]-b[3]-b[1])/2),t,font=f,fill=fg)
        for q in(.05,.483): d.ellipse([(x+q-.006)*u,(y+.0625-.006)*u,(x+q+.006)*u,(y+.0625+.006)*u],fill=(90,80,70))
    def word(t,y,h,bg,fg,font='fjalla-one',pad=.02):
        d.rectangle([0,y*u,W,(y+h)*u],fill=bg); s=h*1.0; f=F(font,s); b=d.textbbox((0,0),t,font=f)
        while b[2]-b[0]>(1.6-2*pad)*u: s*=.97; f=F(font,s); b=d.textbbox((0,0),t,font=f)
        d.text(((W-b[2]-b[0])/2,(y+h/2)*u-(b[3]+b[1])/2),t,font=f,fill=fg)
    word('AMBULANCE',.375,.265,(255,255,255),(150,20,16)); word('13  CEMETERY',.65,.25,(12,11,10),(255,176,64),pad=.05); word('NOT IN SERVICE',.91,.25,(12,11,10),(255,176,64),pad=.05)
    return np.asarray(im)
if __name__=='__main__':
    T=np.zeros((R2*R2,3),np.float32); Al=np.zeros(R2*R2,np.float32); Gl=np.zeros(R2*R2,np.float32); DN=np.zeros((R2*R2,3),np.float32); hv=np.zeros(R2*R2,np.uint8)
    with Pool(3) as pool:
        for px,c,a,g,dn,bad,own in pool.imap_unordered(one,NAMES):
            for lvl in(False,True): # the spread rim first, the own points over it
                s=(own==lvl)&~bad; s=s&((hv[px]<2)|lvl); T[px[s]]=c[s]; Al[px[s]]=a[s]; Gl[px[s]]=g[s]; DN[px[s]]=dn[s]; hv[px[s]]=1+lvl
    A=np.load(D+'low/all.npz'); U=A['sign.U']*R2; Pq=A['sign.P']; W,H=1600,1200; im=signs(W,H); 
    if not COM: nz=cv2.GaussianBlur(np.random.default_rng(1).random((H,W)).astype(np.float32),(0,0),9); nz=(nz-nz.mean())/nz.std(); im=np.clip(im.astype(np.float32)*(.86+.09*nz)[...,None],0,255).astype(np.uint8)
    src=np.float32([[Pq[i][0]/1.6*W,Pq[i][1]/1.2*H] for i in range(4)]); M=cv2.getAffineTransform(src[:3],np.float32(U[:3])); L=im.astype(np.float32)/255; L=np.where(L<.04045,L/12.92,((L+.055)/1.055)**2.4).astype(np.float32); w1=cv2.warpAffine(L,M,(R2,R2),flags=cv2.INTER_AREA); mk=np.zeros((R2,R2),np.uint8); cv2.fillConvexPoly(mk,np.round(U[[0,1,2,3]]).astype(np.int32),1); s=mk.ravel()>0; T[s]=w1.reshape(-1,3)[s]; Al[s]=OTHER; Gl[s]=.15; DN[s]=0; hv[s]=2
    if COM: # the lines between doors and flaps get an even width
        K=(np.abs(T-INKC).max(1)<1e-5).reshape(R2,R2).astype(np.uint8); K=cv2.dilate(K,np.ones((4,4),np.uint8)).ravel()>0; K&=(hv>0)&(Al>.3); T[K]=INKC
    print('together %.1fs'%(time.time()-T0),flush=True)
    def dn2(x,w,k): x=x.reshape(R2,R2,-1); w=w.reshape(R2,R2,1); s=cv2.resize((x*w).astype(np.float32),(R2//k,R2//k),interpolation=cv2.INTER_AREA); q=cv2.resize(w.astype(np.float32),(R2//k,R2//k),interpolation=cv2.INTER_AREA); s=s if s.ndim==3 else s[...,None]; return s/np.maximum(q,1e-6)[...,None],q>0
    def fill(x,h): d,ix=distance_transform_edt(~h,return_distances=True,return_indices=True); return x[ix[0],ix[1]]
    w=(hv>0).astype(np.float32); C,h=dn2(np.concatenate([T,Al[:,None]],1),w,2); C=fill(C,h); out=np.concatenate([srgb(C[...,:3]),C[...,3:]],-1); Image.fromarray((np.clip(out,0,1)*255+.5).astype(np.uint8),'RGBA').save(D+f'low/cars-{STYLE}-c.png',compress_level=1)
    C,h=dn2(np.concatenate([DN*.5+.5,Gl[:,None]],1),w,4); C=fill(C,h); Image.fromarray((np.clip(C,0,1)*255+.5).astype(np.uint8),'RGBA').save(D+f'low/cars-{STYLE}-n.png',compress_level=1); print('done %.1fs'%(time.time()-T0))

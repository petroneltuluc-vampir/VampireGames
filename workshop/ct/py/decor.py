# drawn with numbers: curtains and blinds, broken panes, posters   -> ct/extra/<name>.npz with A (sRGB 8 bit, 512) and X (256: relief x, relief y, gloss, mask)
import sys,os; from post import *; from PIL import Image,ImageDraw,ImageFont
EX=S+'extra/'; os.makedirs(EX,exist_ok=True); FONT=S+'fonts/'
def save(n,a,m=None,N=None,g=None):
    A=(srgb(a)*255+.5).astype(np.uint8); X=np.zeros((256,256,4),np.float32); X[...,:2]=.5; X[...,2]=.2 if g is None else down(g,256,256)
    if N is not None: q=down(N,256,256); X[...,:2]=q[...,:2]*.5+.5
    X[...,3]=0 if m is None else down(m,256,256); np.savez(EX+n+'.npz',A=A,X=(np.clip(X,0,1)*255+.5).astype(np.uint8)); cv2.imwrite(EX+n+'.jpg',np.concatenate([A,cv2.resize((np.clip(X[...,3:],0,1)*255).astype(np.uint8).repeat(3,-1),(512,512))],1)[...,::-1])
def curtains():
    n=256; A=np.zeros((512,512,3),np.float32); M=np.ones((512,512),np.float32); y,x=np.mgrid[0:n,0:n].astype(np.float32)/n
    def folds(u,seed,f=13): r=np.random.default_rng(seed); w=u*f+.5*np.sin(u*5+seed)+.25*np.sin(u*17+seed*2); return .5+.5*np.sin(w*2*np.pi), .5+.5*np.sin(w*2*np.pi*1.9+1)
    def cloth(fo,fo2,seed): t=pn(n,n,1.4,seed); return (.30+.52*fo+.12*fo2)[...,None]*np.array([.80,.76,.68])*(.78+.4*t[...,None])
    # 0 closed, the two halves do not quite meet
    f,f2=folds(x+.012*np.sin(y*9),1); c=cloth(f,f2,1); gap=.012+.035*y**2; m=(np.abs(x-.52-.02*np.sin(y*4))>gap)*1.; hem=y>.965+.02*f; m=m*(1-hem); c[y<.05]*=.55; A[:n,:n]=c; M[:n,:n]=1-m
    # 1 drawn aside: heavy at both sides, tied back
    w=.30-.13*np.exp(-((y-.62)/.16)**2)+.05*np.maximum(y-.62,0); L=x/np.maximum(w,1e-3); Rr=(1-x)/np.maximum(w*.92,1e-3); u=np.where(x<.5,L,Rr+3); f,f2=folds(u*.42,2,9); c=cloth(f,f2,2); m=((L<1)|(Rr<1))*1.; val=y<.10+.035*np.sin(x*25)**2; f3,f4=folds(x,5,16); c=np.where(val[...,None],cloth(f3,f4,3)*.8,c); m=np.maximum(m,val); c[np.abs(y-.62)<.018]*=np.array([1.3,.95,.45]); A[:n,n:]=c; M[:n,n:]=1-m
    # 2 roller blind, half down, torn
    e=.56+.10*(pn(4,n,1.6,8)[0]-.5)*2+.16*np.clip((x[0]-.62)*4,0,1)*(x[0]<.80); m=(y<e[None])*1.; t=pn(n,n,1.8,9); c=(.50+.30*t)[...,None]*np.array([.86,.78,.58]); c*=(1-.35*ss(.0,.06,.06-np.abs(y-.02)))[...,None]; c*=(.82+.18*ss(0,.1,x)*ss(0,.1,1-x))[...,None]; st=pn(n,n,2.4,12)>.62; c=np.where(st[...,None],c*np.array([.72,.62,.48]),c); A[n:,:n]=c; M[n:,:n]=1-m
    # 3 venetian blind with crooked slats
    c=np.zeros((n,n,3)); m=np.zeros((n,n)); r=np.random.default_rng(4)
    for i in range(19):
        yy=.03+i*.048; a=r.normal()*.012+(.10 if i in(9,14) else 0)*(1 if i==9 else -1); d=y-yy-a*(x-.5); k=np.abs(d)<.0185; sh=.42+.45*ss(-.0185,.0185,d); 
        if i in(12,): k=k&(x<.55)
        c[k]=(sh[...,None]*np.array([.80,.79,.72]))[k]; m[k]=1
    for xx in(.2,.8): k=np.abs(x-xx)<.006; c[k]=.35; m[k]=1
    A[n:,n:]=c; M[n:,n:]=1-m; save('curtains',A,M)
def cracks():
    n=256; A=np.zeros((512,512,3),np.float32); M=np.zeros((512,512),np.float32); o=4; S2=n*o
    for q in range(4):
        r=np.random.default_rng(20+q); hole=Image.new('L',(S2,S2)); lin=Image.new('L',(S2,S2)); dh,dl=ImageDraw.Draw(hole),ImageDraw.Draw(lin)
        for cx,cy,R0 in ([(.46,.42,.26)],[(.30,.66,.20),(.72,.28,.17)],[(.55,.74,.36)],[(.5,.5,.50)])[q]:
            m=r.integers(11,16); an=np.sort(r.random(m)*2*np.pi/m*.9+np.arange(m)*2*np.pi/m); P=[]
            for i,a in enumerate(an): rr=R0*(r.uniform(.75,1.35) if i%2 else r.uniform(.35,.70)); P.append((cx+np.cos(a)*rr,cy+np.sin(a)*rr))
            dh.polygon([(p[0]*S2,p[1]*S2) for p in P],fill=255)
            for i,a in enumerate(an):
                p=P[i]; b=a
                for s in range(r.integers(3,9)):
                    b+=r.normal()*.18; w=(p[0]+np.cos(b)*.07,p[1]+np.sin(b)*.07); dl.line([p[0]*S2,p[1]*S2,w[0]*S2,w[1]*S2],fill=int(230-18*s),width=max(2,6-s//2)); p=w
            for rr in(1.45,1.9): 
                pp=[(cx+np.cos(a)*R0*rr*r.uniform(.9,1.1),cy+np.sin(a)*R0*rr*r.uniform(.9,1.1)) for a in an]
                for i in range(m):
                    if r.random()<.45: dl.line([pp[i][0]*S2,pp[i][1]*S2,pp[(i+1)%m][0]*S2,pp[(i+1)%m][1]*S2],fill=130,width=3)
        H=np.asarray(hole,np.float32)/255; Lk=np.asarray(lin,np.float32)/255; rim=np.clip(cv2.GaussianBlur(H,(0,0),6)*2,0,1)*(1-H); v=np.clip(Lk*.55+rim*.8,0,1); a=cv2.resize(v,(n,n),interpolation=cv2.INTER_AREA)[...,None]*np.array([.62,.74,.72])+.02; y0,x0=(q//2)*n,(q%2)*n; A[y0:y0+n,x0:x0+n]=a; M[y0:y0+n,x0:x0+n]=cv2.resize(H,(n,n),interpolation=cv2.INTER_AREA)
    save('cracks',A,M)
def posters():
    n=1024; O=np.zeros((1024,1024,3),np.float32); F=lambda f,s: ImageFont.truetype(FONT+f+'.ttf',s); h=512
    def fit(d,t,f,w,y,col,x=h//2,mx=200):
        s=mx
        while s>10 and d.textlength(t,font=F(f,s))>w: s-=2
        d.text((x,y),t,font=F(f,s),fill=col,anchor='mm'); return s
    def page(q,bg,fn):
        im=Image.new('RGB',(h,h),bg); d=ImageDraw.Draw(im); fn(d,im); a=lin(np.asarray(im,np.float32)/255); t=pn(h,h,1.5,40+q); t2=pn(h,h,2.4,50+q); fx=sum(np.abs(((np.mgrid[0:h,0:h][k]/h*4)%1)-.5)<.012 for k in(0,1)); a=a*(.62+.5*t)[...,None]*np.where(t2>.60,.72,1.)[...,None]; a=a*(1-.35*fx[...,None]); a=a*np.array([1,.94,.80]); e=pn(h,h,1.5,60+q); y,x=np.mgrid[0:h,0:h]/h; b=np.minimum(np.minimum(x,1-x),np.minimum(y,1-y)); torn=(b<.012+.05*(e-.42))|((x+y>1.72+.5*(e-.5)) if q in(1,2) else (y-x>.72+.4*(e-.5))); wall=np.array([.26,.235,.20])*(.6+.7*pn(h,h,1.2,70+q))[...,None]; ed=cv2.GaussianBlur(torn.astype(np.float32),(0,0),2.)[...,None]; a=a*(1-.35*ed*(1-torn[...,None]))+.35*ed*(1-torn[...,None])*.75; a=np.where(torn[...,None],wall,a); O[(q//2)*h:(q//2)*h+h,(q%2)*h:(q%2)*h+h]=a
    def p0(d,im):
        d.rectangle([0,0,h,150],fill='#7d1622'); fit(d,'STAY INSIDE','fjalla-one',470,76,'#f4e6c4'); d.ellipse([176,190,336,350],outline='#241a18',width=12); d.rectangle([236,226,276,330],fill='#241a18'); d.ellipse([240,196,272,222],fill='#241a18'); d.line([190,336,322,204],fill='#9a1c28',width=20); fit(d,'They hear you run.','special-elite',430,400,'#241a18'); fit(d,'CITY COUNCIL','fjalla-one',200,464,'#6a2a24')
    def p1(d,im):
        d.rectangle([0,0,h,h],fill='#141826'); d.ellipse([318,214,478,374],fill='#c8b07a'); d.ellipse([292,204,448,360],fill='#141826')
        for x,hh in zip(range(0,h,48),(150,210,120,250,170,300,140,220,180,260,150)): d.rectangle([x,h-hh,x+42,h],fill='#23283a'); [d.rectangle([x+8+i*14,h-hh+20+j*34,x+14+i*14,h-hh+32+j*34],fill='#c89a4a') for i in range(2) for j in range(3) if (x//48+i*3+j)%3==0]
        fit(d,'NOCTURNE','limelight',450,110,'#e8dcc0'); fit(d,'the last picture show','special-elite',380,180,'#c8a86a')
    def p2(d,im):
        for i in range(24): a0=i*15; d.pieslice([-300,-300,812,812],a0,a0+7.5,fill='#b0382e')
        d.ellipse([110,110,402,402],fill='#e8d8b0',outline='#3a1f1a',width=8); fit(d,'CIRCUS','cinzel',250,220,'#7d1622'); fit(d,'AURELIUS','cinzel',230,284,'#241a18'); fit(d,'ONE NIGHT ONLY','fjalla-one',430,466,'#f6e8c8'); fit(d,'* * *','cinzel',100,340,'#b8862c')
    def p3(d,im):
        fit(d,'MISSING','fjalla-one',440,70,'#241a18'); d.rectangle([146,130,366,350],fill='#4a4640'); d.ellipse([206,164,306,284],fill='#b8a890'); d.pieslice([166,280,346,440],180,360,fill='#2a2a30'); d.pieslice([200,146,312,266],180,360,fill='#2a1f1a'); d.rectangle([146,350,366,440],fill='#d8cba8'); fit(d,'last seen at the old church','special-elite',420,392,'#241a18'); fit(d,'please call home','special-elite',300,436,'#7d1622'); [d.line([32+i*64,466,32+i*64,h],fill='#6a5f4c',width=3) for i in range(8)]
    for q,(bg,f) in enumerate((('#cdb98f',p0),('#141826',p1),('#d8c290',p2),('#d8cba8',p3))): page(q,bg,f)
    save('posters',down(O,512,512))
curtains(); cracks(); posters(); print('ok')

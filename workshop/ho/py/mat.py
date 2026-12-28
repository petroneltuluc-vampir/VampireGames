# materials for the rooms: seamless pictures. each one gives the photo-like version (colour, height, gloss, glow) and the comic version (flat colour, ink lines)
# mat.py [name ...]  -> ho/tex/<name>.npz + .png
import numpy as np,sys,os,cv2,math; from scipy.ndimage import gaussian_filter,map_coordinates,distance_transform_edt
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; OUT=S+'ho/tex/'; TX=S+'city/osm/textures/cc0textures/'; N=1024
Y,X=np.mgrid[0:N,0:N].astype(np.float32); X=(X+.5)/N; Y=1-(Y+.5)/N # 0..1, y up
def hx(h,k=1.): h=h.lstrip('#'); c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]); return (np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)*k).astype(np.float32)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def pn(lo,hi,beta=1.,seed=0,an=(1,1)): "seamless noise, waves between lo and hi (shares of the picture), mean 0 spread 1"; r=np.random.default_rng(seed); f=np.fft.rfft2(r.standard_normal((N,N),dtype=np.float32)); ky=np.fft.fftfreq(N,1/N)[:,None]*an[1]; kx=np.fft.rfftfreq(N,1/N)[None]*an[0]; k=np.sqrt(kx*kx+ky*ky)+1e-9; w=k**(-beta)*ss(.5/hi,1/hi,k)*(1-ss(1/lo,2/lo,k)); w[0,0]=0; a=np.fft.irfft2(f*w,s=(N,N)).astype(np.float32); a-=a.mean(); return a/(a.std()+1e-9)
def h1(i,s=0): i=np.asarray(i,np.int64); n=(i*374761393+s*668265263+1013904223)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; n^=n>>16; return ((n&0xffffff)/16777216.).astype(np.float32)
bl=lambda a,s:gaussian_filter(a,s if a.ndim==2 else (s,s,0),mode='wrap')
def mix(a,b,t): t=np.asarray(t,np.float32); t=t[...,None] if t.ndim==2 else t; return a*(1-t)+b*t
def photo(name,rep=1,kind='Color',rot=0):
    a=Image.open(TX+f'{name}/{name}_{kind}.jpg').convert('RGB'); n=N//rep; a=np.asarray(a.resize((n,n),Image.LANCZOS),np.float32)/255; a=np.rot90(a,rot); a=np.tile(a,(rep,rep,1)); return np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4) if kind=='Color' else a
def rel(a,m=60): l=a.mean(-1) if a.ndim==3 else a; return l/np.maximum(bl(l,m),1e-4)
def warp(a,dx,dy): yy,xx=np.mgrid[0:N,0:N].astype(np.float32); f=lambda q:map_coordinates(q,[yy+dy*N,xx+dx*N],order=1,mode='grid-wrap'); return f(a) if a.ndim==2 else np.stack([f(a[...,i]) for i in range(a.shape[-1])],-1)
def srgb(c): c=np.clip(c,0,1); return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
def ground(c): return np.ones((N,N,3),np.float32)*np.asarray(c,np.float32)
def save(name,col,hgt,gloss,flat,line,size,glow=None,rel_=1.):
    "size: metres of the picture (width, height); line: 0..1 where ink goes"
    px=size[0]/N; py=size[1]/N; g0=(np.roll(hgt,-1,1)-np.roll(hgt,1,1))/(2*px)*rel_; g1=-(np.roll(hgt,-1,0)-np.roll(hgt,1,0))/(2*py)*rel_; l=np.sqrt(g0*g0+g1*g1+1); nx,ny=-g0/l,-g1/l
    ao=np.clip(1-np.maximum(bl(hgt,5)-hgt,0)*60,.35,1)*np.clip(1-np.maximum(bl(hgt,18)-hgt,0)*22,.5,1); col=np.clip(col*ao[...,None],0,1); glow=np.zeros((N,N),np.float32) if glow is None else glow
    T=np.concatenate([line>.5]*1); big=np.tile(line>.5,(3,3))[N-40:2*N+40,N-40:2*N+40]; d=distance_transform_edt(~big)[40:-40,40:-40] if big.any() else np.full((N,N),99.); ink=np.clip(1-(d/2.)/4.,0,1) # distance in points of the 512 picture
    np.savez(OUT+name+'.npz',col=col.astype(np.float16),nx=nx.astype(np.float16),ny=ny.astype(np.float16),gloss=np.clip(gloss*np.ones((N,N)),0,1).astype(np.float16),glow=glow.astype(np.float16),flat=np.clip(flat,0,1).astype(np.float16),ink=ink.astype(np.float16),size=np.array(size,float))
    nz=np.sqrt(np.clip(1-nx*nx-ny*ny,0,1)); a=srgb(col*np.clip(.5+.62*(nx*-.45+ny*.62+nz*.64),0,2)[...,None]+glow[...,None]*col*1.); b=srgb(flat)*(1-(ink>.8)[...,None]*.9); Image.fromarray((np.clip(np.concatenate([a,b],1),0,1)*255).astype(np.uint8)).resize((1024,512),Image.LANCZOS).save(OUT+name+'.png'); print(name,'ok',flush=True)
# ---- drawing smooth shapes: polygons in shares of the picture, repeated over the edges
class Pen:
    def __init__(s): s.m=np.zeros((N*2,N*2),np.uint8)
    def poly(s,P,v=255):
        P=np.asarray(P,float)
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                q=(np.stack([P[:,0]+dx,1-(P[:,1]+dy)],1)*2*N); 
                if q[:,0].max()<0 or q[:,0].min()>2*N or q[:,1].max()<0 or q[:,1].min()>2*N: continue
                cv2.fillPoly(s.m,[np.round(q*16).astype(np.int32)],int(v),cv2.LINE_AA,4)
        return s
    def out(s): return cv2.resize(s.m,(N,N),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def bez(P,n=14): # smooth closed line through points
    P=np.asarray(P,float); m=len(P); out=[]
    for i in range(m):
        a,b,c,d=P[(i-1)%m],P[i],P[(i+1)%m],P[(i+2)%m]
        for t in np.linspace(0,1,n,endpoint=False): out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(out)
def leaf(a,b,w,bend=0.,n=18): # leaf from a to b
    a,b=np.asarray(a,float),np.asarray(b,float); d=b-a; q=np.array([-d[1],d[0]]); t=np.linspace(0,1,n); c=a+d*t[:,None]+q*(bend*np.sin(np.pi*t))[:,None]; h=(w*np.sin(np.pi*t**.75)**.9)[:,None]*q/np.linalg.norm(q)*np.linalg.norm(d); return np.concatenate([c+h,(c-h)[::-1]])
def mir(P,cx): return np.stack([2*cx-P[:,0],P[:,1]],1)
def calm(m,s=9,least=2600): # only big, smooth patches stay
    q=bl((np.asarray(m)>.5).astype(np.float32),s)>.5; big=np.tile(q,(2,2)).astype(np.uint8); n,L,st,_=cv2.connectedComponentsWithStats(big,8); ok=np.zeros(n,bool); ok[1:]=st[1:,cv2.CC_STAT_AREA]>least; r=ok[L]; return (r[:N,:N]|r[N:,:N]|r[:N,N:]|r[N:,N:]).astype(np.float32)
def edge(m,w=.5): "line round a drawn shape"; g=np.abs(m-cv2.erode(m,np.ones((3,3),np.uint8))); return (g>.25).astype(np.float32)
def aged(col,seed,dirt=.35,hue='#b49a6a',spots=.5): # yellowed and faded; the stains come later, so that nothing repeats
    a=pn(.02,1.,1.4,seed); b=pn(.004,.12,.9,seed+1); col=col*(1+.07*a+.05*b)[...,None]; s=ss(.3,2.4,a+.35*b)*dirt*.55; return mix(col,col*hx(hue)*1.7,s)
def peel(col,flat,line,hgt,seed,under,uflat,k=2.05,d=.0014): return col,flat,line,hgt # torn places are pictures of their own (decals)
def carved(hgt,sx,sy,k=1.): "light from above on carved wood"; g=-(np.roll(hgt,-1,0)-np.roll(hgt,1,0))/(2*sy/N); x=(np.roll(hgt,-1,1)-np.roll(hgt,1,1))/(2*sx/N); return np.clip(1-k*(g*.75+x*.35),.35,1.9)
R={}
def mat(f): R[f.__name__]=f; return f
# ---------------------------------------------------------------- wallpapers
def damask():
    A=Pen(); B=Pen(); C=Pen()
    for ox,oy in((.25,.0),(.75,.5)):
        cx,cy=ox,oy+.25
        def both(P,q=A,v=255): q.poly(P,v); q.poly(mir(np.asarray(P,float),cx),v)
        both(bez([(cx,cy+.215),(cx+.018,cy+.17),(cx+.052,cy+.14),(cx+.044,cy+.095),(cx+.012,cy+.075),(cx,cy+.07),(cx-.001,cy+.14)])) # bud on top
        for a,b,w,k in(((cx+.012,cy+.055),(cx+.125,cy+.125),.17,.16),((cx+.016,cy+.03),(cx+.165,cy+.035),.17,.20),((cx+.016,cy+.005),(cx+.140,cy-.060),.18,.22),((cx+.012,cy-.02),(cx+.085,cy-.135),.19,.20)): both(leaf(a,b,w,k))
        A.poly(bez([(cx,cy+.06),(cx+.022,cy+.02),(cx+.014,cy-.05),(cx,cy-.10),(cx-.014,cy-.05),(cx-.022,cy+.02)]))
        both(leaf((cx+.004,cy-.10),(cx+.045,cy-.215),.16,-.25)); A.poly(leaf((cx,cy-.11),(cx,cy-.23),.13))
        for r,v in((.014,0),): both(np.array([(cx+.040+r*math.sin(t),cy+.115+r*math.cos(t)) for t in np.linspace(0,6.28,20)]),A,v)
        both(np.stack([cx+.013*np.sin(np.linspace(0,6.28,24)),cy+.045+.013*np.cos(np.linspace(0,6.28,24))],1),A,0)
    for i in(0,1): # the bands that frame the flowers
        for sg in(1,-1):
            t=np.linspace(0,1,80); x=.5*i+sg*(.25*(1-np.cos(np.pi*2*t))/2*.94+.012)+.0; w=.0075+.006*np.sin(np.pi*2*t)**2
            L=np.stack([x-w,t],1); Q=np.stack([x+w,t],1); B.poly(np.concatenate([L,Q[::-1]])); 
            for k in np.arange(.06,1,.11): xx=np.interp(k,t,x); B.poly(leaf((xx,k),(xx+sg*.030,k+.030),.24,.2)); B.poly(leaf((xx,k),(xx-sg*.028,k+.034),.22,-.2))
    return A.out(),B.out()
@mat
def papA():
    a,b=damask(); n=pn(.002,.012,.4,3); w=pn(.002,.01,.3,5,(1,.08)); c0=hx('#5a1c22'); c1=hx('#a5723c'); m=np.maximum(a,b*.85); wear=np.clip(.80+.16*pn(.01,.3,1.2,7),.35,1); col=mix(ground(c0)*(1+.07*n+.05*w)[...,None],ground(c1)*(1+.09*n)[...,None],m*wear); h=m*.0006+n*.00005+w*.00006; fl=mix(ground(hx('#5c1a26')),ground(hx('#94603a')),(m>.5)); ln=np.maximum(edge((a>.5)*1.),0)
    col=aged(col,11,.5,'#6a4a30'); col,fl,ln,h=peel(col,fl,ln,h,21,hx('#a89a84'),hx('#b0a28c'),2.5); save('papA',col,h,.10+.30*m,fl,ln,(1.3,1.3))
@mat
def papB():
    u=(X*6)%1; k=(X*6).astype(int); s=ss(.03,.05,u)*ss(.50,.48,u); t=ss(.535,.545,u)*ss(.565,.555,u)+ss(.965,.975,u)*ss(.995,.985,u); P=Pen(); G=Pen()
    for i in range(6):
        for j in range(4):
            cx=(i+.77)/6; cy=(j+.25+.5*(i%2))/4
            for q in range(5): a=q*2*np.pi/5+.3; P.poly(leaf((cx,cy),(cx+.021*math.sin(a),cy+.021*math.cos(a)),.34))
            for sg in(1,-1): G.poly(leaf((cx,cy-.018),(cx+sg*.030,cy-.050),.22,sg*.2))
            G.poly(np.array([(cx-.0022,cy-.012),(cx+.0022,cy-.012),(cx+.0022,cy-.075),(cx-.0022,cy-.075)]))
    p,g=P.out(),G.out(); n=pn(.002,.012,.4,33); w=pn(.002,.01,.3,35,(1,.08)); col=mix(ground(hx('#c9bf9c')),ground(hx('#6f8a6c')),s*.92); col=mix(col,ground(hx('#8a6a3a')),t*.9); col=mix(col,ground(hx('#4d6a48')),g*.9); col=mix(col,ground(hx('#a8483e')),p*.92); col=col*(1+.05*n+.03*w)[...,None]; fl=mix(mix(mix(mix(ground(hx('#cfc39a')),ground(hx('#6f8f6c')),s>.5),ground(hx('#8a6a3a')),t>.5),ground(hx('#456444')),g>.5),ground(hx('#b04a40')),p>.5); ln=edge((p>.5)*1.); h=(p+g)*.0002+n*.00005+w*.00005
    col=aged(col,41,.8,'#a8803c',.9); col,fl,ln,h=peel(col,fl,ln,h,51,hx('#9c9484'),hx('#a79c88'),2.25); save('papB',col,h,.10,fl,ln,(1.4,1.4))
@mat
def papC(): # big seventies pattern
    q=2; u=(X*q)%1; v=(Y*q)%1; k=((X*q).astype(int)+(Y*q).astype(int))%2; r=np.hypot(u-.5,v-.5); sq=np.maximum(np.abs(u-.5),np.abs(v-.5)); rr=sq*.45+r*.55; cs=[hx(c) for c in('#4a2a18','#c86a28','#e3b06a','#7a3a1c','#d98a3a')]; ed=[.09,.18,.28,.37,.45]; col=ground(hx('#dcc79c')); fl=col.copy(); ln=np.zeros((N,N),np.float32)
    for e,c in list(zip(ed,cs))[::-1]: c2=np.where((k==0)[...,None],c,cs[(ed.index(e)+2)%5]); m=ss(e+.004,e-.004,rr); col=mix(col,c2,m); fl=mix(fl,c2,(rr<e)*1.); ln=np.maximum(ln,(np.abs(rr-e)<.0035)*1.)
    n=pn(.002,.012,.4,63); col=col*(1+.06*n)[...,None]; col=aged(col*np.array([.92,.90,.88],np.float32),71,.8,'#8a6430',.8); h=n*.00006; col,fl,ln,h=peel(col,fl,ln,h,81,hx('#a89c8a'),hx('#b0a28c'),2.2); save('papC',col,h,.12,fl,ln,(1.2,1.2))
@mat
def papD(): # climbing flowers, blue grey
    P=Pen(); G=Pen(); D=Pen(); r=np.random.default_rng(9)
    for i in range(3):
        f=lambda y:(i+.5)/3+.060*np.sin(2*np.pi*(y+i*.33)); t=np.linspace(0,1,120); x=f(t); G.poly(np.concatenate([np.stack([x-.0032,t],1),np.stack([x+.0032,t],1)[::-1]]))
        for j in range(8):
            y=(j+.3*(i%2)+.2)/8; sg=1 if j%2 else -1; a=np.array([f(y),y]); b=a+np.array([sg*.055,.035]); G.poly(leaf(a,b+np.array([sg*.02,-.06]),.26,sg*.25)); G.poly(leaf(a,a+np.array([-sg*.050,.040]),.26,-sg*.2))
            if j%2==0:
                c=b
                for q in range(6): w=q*np.pi/3+r.uniform(0,.4); P.poly(leaf(c,c+.040*np.array([math.sin(w),math.cos(w)]),.36))
                D.poly(np.stack([c[0]+.0095*np.sin(np.linspace(0,6.28,20)),c[1]+.0095*np.cos(np.linspace(0,6.28,20))],1))
    p,g,d=P.out(),G.out(),D.out(); n=pn(.002,.012,.4,93); w=pn(.002,.01,.3,95,(1,.08)); col=ground(hx('#61707e'))*(1+.05*n+.05*w)[...,None]; col=mix(col,ground(hx('#3f5148')),g*.85); col=mix(col,ground(hx('#cdbfae'))*(1+.10*n)[...,None],p*.88); col=mix(col,ground(hx('#b98a3a')),d); fl=mix(mix(mix(ground(hx('#5f7186')),ground(hx('#3c5548')),g>.5),ground(hx('#d8c8b4')),p>.5),ground(hx('#c8943a')),d>.5); ln=np.maximum(edge((p>.5)*1.),edge((g>.5)*1.)*(p<.5)); h=(p+g)*.0002+n*.00005
    col=aged(col,101,.6,'#8a7a50',.9); col,fl,ln,h=peel(col,fl,ln,h,111,hx('#a59a88'),hx('#ad9f8a'),2.3); save('papD',col,h,.10,fl,ln,(1.3,1.3))
def cracks(seed,n=9): # fine broken lines
    r=np.random.default_rng(seed); M=np.zeros((N,N),np.float32)
    for i in range(n):
        p=r.uniform(0,N,2); a=r.uniform(0,6.28); w=r.uniform(.8,2.2)
        for s in range(int(r.uniform(25,90))):
            a+=r.normal(0,.38); q=p+np.array([math.cos(a),math.sin(a)])*N*.011
            for dx in(-N,0,N):
                for dy in(-N,0,N): cv2.line(M,(int((p[0]+dx)*8),int((p[1]+dy)*8)),(int((q[0]+dx)*8),int((q[1]+dy)*8)),1.,max(1,int(round(w))),cv2.LINE_AA,3)
            if r.random()<.06: a+=r.choice([-1,1])*.9
            p=q; w*=.985
    return M
@mat
def plast():
    ph=photo('Plaster002',2); d=rel(ph,40); a=pn(.02,1.,1.4,121); b=pn(.004,.1,.9,122); c=cracks(7,11); col=ground(hx('#b3a996'))*np.clip(d,.6,1.4)[...,None]*(1+.10*a+.04*b)[...,None]; m=ss(1.75,1.82,pn(.03,.5,1.3,125)+.12*b); under=ground(hx('#8d7f6e'))*(1+.15*b)[...,None]; col=mix(col,under,m); col=mix(col,col*.32,c*.8); st=ss(.7,2.3,pn(.05,.9,1.4,127,(2.2,.5)))*.5; col=mix(col,col*hx('#8f7a55')*1.6,st); h=-m*.004+b*.0003-c*.0012; fm=calm(m); fl=mix(ground(hx('#b9ae9a')),ground(hx('#94866f')),fm); fl=mix(fl,fl*.90,calm(a>1.1,16)); save('plast',col,h,.06,fl,np.maximum(edge(fm),(cracks(8,3)>.55)*1.),(2.4,2.4))
@mat
def ceil():
    ph=photo('Plaster002',2); d=rel(ph,40); a=pn(.03,1.,1.4,131); b=pn(.004,.1,.9,132); c=cracks(9,7); r=pn(.06,.6,1.3,135); ring=ss(1.7,2.1,r+.08*b); rim=ss(0,.45,ring)*ss(1,.55,ring); col=ground(hx('#c3b9a6'))*np.clip(d,.7,1.3)[...,None]*(1+.07*a)[...,None]; col=mix(col,col*hx('#8a6432')*1.7,rim*.75+ring*.28); col=mix(col,col*.4,c*.7); q=calm(ring); fl=mix(ground(hx('#c6bba6')),ground(hx('#b7a88a')),q); save('ceil',col,b*.0003-c*.001,.04,fl,(cracks(10,2)>.6)*1.,(3.,3.))
@mat
def socle(): # wood panelling, 1.2 m wide, 1.15 m high: skirting, two fields, rail
    g=rel(photo('Wood026',1,rot=1),30); lx=lambda a,b,w=.004:ss(a-w,a+w,X)*ss(b+w,b-w,X); ly=lambda a,b,w=.004:ss(a-w,a+w,Y)*ss(b+w,b-w,Y); h=np.zeros((N,N),np.float32); u=(X*2)%1; dx=np.minimum(u,1-u)/2*1.2; y=Y*1.15; f0,f1=.24,.97; dy=np.minimum(y-f0,f1-y); d=np.minimum(dx-.055,dy); h+=-.012*ss(0,.016,d)+.012*ss(.055,.085,d); h+=.012*ss(.150,.142,y)+.010*ss(.18,.15,y)*ss(.13,.15,y); h+=.020*ss(1.03,1.045,y)+.006*ss(1.085,1.095,y); seam=ss(.0018,.0,dx)*(y>.16)*(y<1.02); h-=seam*.003
    n=pn(.004,.2,1.1,141); gr=np.where((dy>0)&(dx>.055),g,np.clip(g,.7,1.3)); col=ground(hx('#5e3a24'))*np.clip(gr,.55,1.5)[...,None]*(1+.08*n)[...,None]*carved(h,1.2,1.15,.95)[...,None]; col=mix(col,col*.45,ss(.10,.0,y)*.5+seam*.7); col=mix(col,ground(hx('#9a7a58')),ss(2.4,3.0,n+pn(.002,.01,.4,144)*.4)*.25); e=np.zeros((N,N)); 
    for q in(d,d-.055): e=np.maximum(e,(np.abs(q)<.0016)*1.)
    e=np.maximum(e,((np.abs(y-.166)<.0016)|(np.abs(y-1.035)<.0016)|(np.abs(y-1.09)<.0016)|(np.abs(y-.012)<.0016))*1.); fl=mix(ground(hx('#50301e')),ground(hx('#613c26')),((d>.055)*1.)); fl=mix(fl,ground(hx('#432716')),((y<.166)|(y>1.035))*1.); save('socle',col,h,.40+.08*n,fl,e,(1.2,1.15))
@mat
def oil(): # glossy oil paint up to 1.4 m with a dark line, as in old staircases
    y=Y*1.5; a=pn(.02,1.,1.4,151); b=pn(.004,.1,.9,152); d=rel(photo('Plaster002',2),40); c=cracks(17,6); up=ss(1.38,1.386,y); st=ss(1.355,1.36,y)*(1-up); base=mix(ground(hx('#5b6f5c')),ground(hx('#b3a996')),up); base=mix(base,ground(hx('#3a2420')),st); ch=ss(2.15,2.22,pn(.03,.3,1.5,155)+.10*b)*(1-up); col=base*np.clip(.6+.4*d,.7,1.3)[...,None]*(1+.07*a)[...,None]; col=mix(col,ground(hx('#a99c86')),ch); col=mix(col,col*.4,c*.7); col=mix(col,col*.42,ss(.16,.0,y+.03*a)*.8); fl=mix(mix(mix(ground(hx('#5c7560')),ground(hx('#b9ae9a')),(up>.5)*1.),ground(hx('#3c2622')),(st>.5)*1.),ground(hx('#b0a28c')),calm(ch,7,1500)); ch2=calm(ch,7,1500); save('oil',col,b*.0002-ch*.0008-c*.0010,(1-up)*(.42-.35*ch)+.05,fl,np.maximum(np.maximum(edge(ch2),(cracks(18,2)>.6)*1.),np.maximum((np.abs(y-1.383)<.0016)*1.,(np.abs(y-1.357)<.0016)*1.)),(1.6,1.5))
@mat
def tilew():
    q=8; u=(X*q)%1; v=(Y*q)%1; i=(X*q).astype(int)+100*(Y*q).astype(int); d=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v)); g=ss(.018,.034,d); k=h1(i,3); br=(h1(i,5)<.05); a=pn(.02,1.,1.4,161); b=pn(.004,.1,.9,162); c=cracks(27,8)*(h1(i,6)<.16); col=mix(ground(hx('#6e6656')),ground(hx('#cfcabb'))*(.90+.14*k)[...,None],g); col=mix(col,ground(hx('#8a7c68'))*(1+.2*b)[...,None],br*g); col=mix(col,col*.35,c*g); dr=ss(.4,2.2,a+.3*pn(.02,.5,1.2,165,(2.5,.3))); col=mix(col,col*hx('#7a6038')*1.7,dr*.7); h=g*.0022*(1-br)+(k-.5)*.0010*(u-.5)*g; fl=mix(ground(hx('#8a8272')),mix(ground(hx('#d5d0c2')),ground(hx('#c2bcab')),(k>.75)*1.),(d>.026)*1.); fl=mix(fl,ground(hx('#93866e')),br*(d>.026)*1.); save('tilew',col,h,g*(1-br)*.82+.05,fl,np.maximum((np.abs(d-.012)<.012)*1.,(c>.6)*1.*g),(1.2,1.2))
# ---------------------------------------------------------------- floors
@mat
def parq(): # herringbone: boards L x W, L = 4 W
    n=8; W=1/n; k=4; x=X/W; y=Y/W; best=None; ids=np.zeros((N,N),np.int64); du=np.zeros((N,N),np.float32); dv=np.zeros((N,N),np.float32); ori=np.zeros((N,N),bool); done=np.zeros((N,N),bool)
    for j in range(-10,22): # rows of L-shaped pairs along the diagonal
        for i in range(-3,5):
            ox=j+i*2*k*1.; oy=j*1.
            for o in(0,1):
                bx,by,w,h_=(ox,oy,k,1) if o==0 else (ox+k-1.+0,oy+1.,1,k)
                bx,by=(ox,oy) if o==0 else (ox,oy+1)
                m=(x>=bx)&(x<bx+w)&(y>=by)&(y<by+h_)&~done
                if m.any(): ids[m]=(int(bx)%n)*97+(int(by)%n)*1009+o*31; du[m]=((x-bx)/w)[m]; dv[m]=((y-by)/h_)[m]; ori[m]=o==1; done|=m
    e=np.where(ori,np.minimum(np.minimum(du,1-du),np.minimum(dv,1-dv)*k),np.minimum(np.minimum(du,1-du)*k,np.minimum(dv,1-dv))); t=h1(ids,3); t2=h1(ids,5); ph=photo('Wood026',1); g1=rel(ph,40); g0=rel(np.rot90(ph,1),40); sh=(ids%1024).astype(int); yy,xx=np.mgrid[0:N,0:N]; ga=g0[(yy+sh*13)%N,(xx+sh*29)%N]; gb=g1[(yy+sh*17)%N,(xx+sh*11)%N]; g=np.where(ori,ga,gb) if ph.shape else ga
    a=pn(.03,1.,1.4,171); b=pn(.003,.03,.6,172); sc=pn(.002,.02,.5,173,(1,.15)); col=mix(ground(hx('#6a4024')),ground(hx('#a06c3c')),t)*np.clip(g,.45,1.6)[...,None]*(.86+.28*t2)[...,None]; gap=ss(.030,.006,e); col=mix(col,col*.16,gap*.9); wear=ss(.2,1.8,a); col=mix(col,col*hx('#c8b8a0')*1.25,wear*.35); col=mix(col,col*.6,ss(1.,2.4,-a)*.5); h=ss(.0,.05,e)*.0009+(t-.5)*.0004+(g-1)*.00018; fl=mix(ground(hx('#7a4a28')),ground(hx('#a87040')),np.round(t*3)/3); save('parq',col,h,np.clip(.52-.24*wear-.35*gap+.05*sc,.05,.8),fl,(e<.022)*1.,(1.,1.))
@mat
def plank():
    q=8; v=(Y*q)%1; r=(Y*q).astype(int); off=h1(r,3)*1.; u=(X+off)%1; L=2; b_=(u*L).astype(int); uu=(u*L)%1; i=r*10+b_; e=np.minimum(np.minimum(v,1-v),np.minimum(uu,1-uu)*q/L); ph=photo('Wood026',1); g0=rel(ph,40); yy,xx=np.mgrid[0:N,0:N]; sh=(h1(i,9)*1000).astype(int); g=g0[(yy+sh*3)%N,(xx+sh)%N]; t=h1(i,5); a=pn(.03,1.,1.4,181); n=pn(.003,.05,.7,182); col=mix(ground(hx('#5a4636')),ground(hx('#87694c')),t)*np.clip(g,.4,1.7)[...,None]; gap=ss(.035,.008,e); col=mix(col,col*.10,gap); nail=np.zeros((N,N),np.float32); 
    dn=np.minimum(np.hypot((uu-.03)*q/L,(v-.22)),np.minimum(np.hypot((uu-.03)*q/L,(v-.78)),np.minimum(np.hypot((uu-.97)*q/L,(v-.22)),np.hypot((uu-.97)*q/L,(v-.78))))); nail=ss(.05,.035,dn); col=mix(col,ground(hx('#241c18')),nail*.8); col=mix(col,col*hx('#cbbca6')*1.2,ss(.4,2.,a)*.4); col=col*(1+.06*n)[...,None]; h=ss(0,.06,e)*.002+(g-1)*.0004+(t-.5)*.001-nail*.0006; fl=mix(ground(hx('#64503c')),ground(hx('#8c6e50')),np.round(t*3)/3); save('plank',col,h,np.clip(.20-.1*gap,.02,1),fl,np.maximum((e<.026)*1.,(np.abs(dn-.03)<.012)*1.),(2.,1.6))
@mat
def cement(): # patterned tiles: four of them make a star
    q=4; u=np.abs(((X*q/2)%1)-.5)*2; v=np.abs(((Y*q/2)%1)-.5)*2; tu=(X*q)%1; tv=(Y*q)%1; d=np.minimum(np.minimum(tu,1-tu),np.minimum(tv,1-tv)); i=(X*q).astype(int)+10*(Y*q).astype(int); r=np.hypot(u,v); an=np.arctan2(v,u); star=r-(.52+.16*np.cos(an*4)*1.-.10*np.cos(an*8)); r2=np.hypot(1-u,1-v); an2=np.arctan2(1-v,1-u); fl2=r2-(.36+.09*np.cos(an2*4)); ring=np.abs(r-.24)-.045; dia=np.minimum(u+v,99)-.17; cr=hx('#cdbf9e'); dk=hx('#38302e'); ox=hx('#7e2e26'); gy=hx('#7d7f72'); w=.012
    col=ground(cr); z=lambda s:ss(w,-w,s); col=mix(col,ground(gy),z(star)); col=mix(col,ground(cr),z(star+.075)); col=mix(col,ground(ox),z(star+.12)); col=mix(col,ground(dk),z(ring)); col=mix(col,ground(cr),z(dia)); col=mix(col,ground(dk),z(fl2)); col=mix(col,ground(cr),z(fl2+.06)); col=mix(col,ground(ox),z(fl2+.12)); fl=col.copy(); ln=np.zeros((N,N))
    for s in(star,star+.12,ring,fl2,fl2+.12): ln=np.maximum(ln,(np.abs(s)<.010)*1.)
    g=ss(.010,.020,d); a=pn(.03,1.,1.4,191); n=pn(.003,.03,.6,192); k=h1(i,3); c=cracks(37,7); col=col*(1+.09*n)[...,None]*(.86+.22*k)[...,None]; col=mix(col,ground(hx('#9a8f7c')),np.clip(ss(.8,2.4,pn(.004,.06,.7,195)+.4*a)*.55,0,1)); col=mix(ground(hx('#3c342c')),col,g); col=mix(col,col*.35,c*.8); col=mix(col,col*.62,ss(.6,2.2,-a)*.6); h=g*.0012+(k-.5)*.0008*(tu-.5)-c*.0008; save('cement',col,h,g*.42*(1-.4*ss(0,2,a))+.04,fl,np.maximum(ln,np.maximum((d<.006)*1.,(c>.6)*1.)),(1.2,1.2))
@mat
def tilef():
    q=8; tu=(X*q)%1; tv=(Y*q)%1; ix=(X*q).astype(int); iy=(Y*q).astype(int); i=ix+100*iy; d=np.minimum(np.minimum(tu,1-tu),np.minimum(tv,1-tv)); g=ss(.018,.034,d); k=h1(i,3); b=(ix+iy)%2; a=pn(.03,1.,1.4,201); n=pn(.004,.1,.9,202); c=cracks(47,9)*(h1(i,6)<.3); col=mix(ground(hx('#b9b19c')),ground(hx('#2c2e30')),b*1.)*(.86+.24*k)[...,None]*(1+.05*n)[...,None]; col=mix(ground(hx('#4e463a')),col,g); col=mix(col,col*.35,c*.7*(b==0)); dr=ss(.2,2.,a); col=mix(col,ground(hx('#6a5a44')),dr*.30); fl=mix(ground(hx('#5a5244')),mix(ground(hx('#c4bba4')),ground(hx('#34363a')),b*1.),(d>.02)*1.); save('tilef',col,g*.0014+(k-.5)*.0008*(tv-.5),g*(.62-.3*dr)+.03,fl,np.maximum((np.abs(d-.01)<.010)*1.*(b==0),(c>.6)*(b==0)*1.),(1.2,1.2))
def pile(seed): return pn(.002,.006,.1,seed)*.6+pn(.002,.02,.5,seed+1,(.25,1))*.5
@mat
def runner(): # corridor carpet, the picture is as wide as the carpet
    x=np.abs(X-.5)*2; P=Pen(); 
    for j in range(4):
        cy=(j+.5)/4
        for sg in(1,-1):
            P.poly(leaf((.5,cy),(.5+sg*.17,cy+.055),.26,sg*.18)); P.poly(leaf((.5,cy),(.5+sg*.17,cy-.055),.26,-sg*.18)); P.poly(leaf((.5+sg*.19,cy),(.5+sg*.27,cy),.42))
        P.poly(leaf((.5,cy+.01),(.5,cy+.108),.24)); P.poly(leaf((.5,cy-.01),(.5,cy-.108),.24)); P.poly(np.array([(.5,cy+.030),(.5+.030,cy),(.5,cy-.030),(.5-.030,cy)]),90)
    p=P.out(); z=((Y*16)%1); tri=(np.abs(z-.5)*2)*.07; bd=(x>.70)&(x<.90); zz=(x-.735)<tri*1.; col=ground(hx('#6e161c')); c2=hx('#b5823c'); c3=hx('#241a28'); fl=ground(hx('#75161f')); M=(p>.7)*1.; M2=((p>.2)&(p<=.7))*1.; 
    for t,c in((M,c2),(M2,c3),((bd)*1.,c3),((bd&(x>.735)&(x<.865)&(np.abs(x-.80)<.028+.030*(np.abs(z-.5)*2)))*1.,c2),(((x>.665)&(x<.685))*1.,c2),(((x>.915)&(x<.935))*1.,c2)): col=mix(col,ground(c),t); fl=mix(fl,ground(c),t)
    n=pile(211); a=pn(.05,1.,1.3,213); col=bl(col,1.1)*(1+.17*n)[...,None]; worn=ss(.75,.0,x)*ss(-.8,1.6,a)*.45; col=mix(col,ground(hx('#7a6250'))*(1+.2*n)[...,None],worn); col=mix(col,col*.35,ss(1.6,2.4,a)*.7); fr=ss(.985,1.,x); col=mix(col,col*.4,fr); ln=np.zeros((N,N)); 
    for t in(M,bd*1.,((x>.665)&(x<.685))*1.): ln=np.maximum(ln,edge(t))
    save('runner',col,n*.0006,.0,fl,ln,(1.7,1.7))
@mat
def rug(): # one whole carpet
    x=np.abs(X-.5)*2; y=np.abs(Y-.5)*2; e=np.minimum((1-x)*1.5,(1-y)); r=np.hypot(x*1.42,y*1.0); an=np.arctan2(y,x*1.42); med=r-(.46+.07*np.cos(an*8)); med2=r-(.30+.05*np.cos(an*8+np.pi)); med3=r-(.13+.03*np.cos(an*8)); cor=np.hypot((1-x)*1.5-.24,(1-y)-.24)*1.; co=cor-(.33+.05*np.cos(8*np.arctan2((1-y)-.24,(1-x)*1.5-.24))); red=hx('#5e1620'); navy=hx('#1c2238'); gold=hx('#a87a3c'); crm=hx('#b9a888'); w=.006; z=lambda s:ss(w,-w,s); col=ground(red); inn=e>.27
    P=Pen(); rr=np.random.default_rng(4)
    for i in range(70):
        q=rr.uniform(.02,.98,2); a=rr.uniform(0,6.28)
        for sx in(1,-1):
            for sy in(1,-1):
                c=np.array([.5+sx*(q[0])*.5,.5+sy*q[1]*.5]); 
                for k in range(4): b=a*sx*sy+k*np.pi/2; P.poly(leaf(c,c+np.array([.016*math.sin(b),.022*math.cos(b)]),.34),255 if i%3 else 120)
    f=P.out(); L=[]
    def put(m,c):
        nonlocal col; col=mix(col,ground(c),m); L.append((np.asarray(m)>.5)*1.)
    put((f>.7)*inn*1.,gold); put(((f>.3)&(f<=.7))*inn*1.,crm); put(z(co)*inn,navy); put(z(co+.03)*inn,gold*.8); put(z(co+.045)*inn,navy); put(z(med),navy); put(z(med+.03),gold); put(z(med+.045),navy); put(z(med2),crm); put(z(med2+.025),red); put(z(med3),gold); put(z(med3+.03),navy)
    bd=(e<.27)*1.; col=mix(col,ground(navy),bd); t1=((X if 0 else X)*24)%1; tt=np.where((1-x)*1.5<(1-y),(Y*16)%1,(X*24)%1); bb=(e>.09)&(e<.21); dd=np.abs(e-.15)*9+np.abs(tt-.5)*1.7; put((bb&(dd<.62))*1.,gold); put((bb&(dd<.34))*1.,red)
    for a_,b_,c_ in((.055,.075,gold),(.225,.245,gold),(.0,.02,crm)): put(((e>a_)&(e<b_))*1.,c_)
    fl=col.copy(); n=pile(221); a=pn(.05,1.,1.3,223); col=bl(col,1.)*(1+.16*n)[...,None]; col=mix(col,ground(hx('#7a6656'))*(1+.2*n)[...,None],ss(-.2,2.,a)*.40); ln=np.zeros((N,N)); 
    for m in L[2:]: ln=np.maximum(ln,edge(m))
    save('rug',col,n*.0006,.0,fl,ln,(3.,2.))
# ---------------------------------------------------------------- furniture
@mat
def wood():
    ph=photo('Wood026',1); g=rel(ph,60); a=pn(.02,1.,1.3,231,(3,.4)); n=pn(.003,.03,.5,232); sc=(pn(.0015,.01,.3,233,(1,.06))>2.9)*1.; col=ground(hx('#5a3420'))*np.clip(.25+.75*g,.4,1.6)[...,None]*(1+.13*a)[...,None]; col=mix(col,ground(hx('#a88a68')),bl(sc,.7)*.4); fl=ground(hx('#643c26')); r=np.sin((Y*9+.30*pn(.25,1.,1.2,237,(.6,1)))*2*np.pi)*.5+.5; fl=mix(fl,fl*.82,(r>.86)*1.); save('wood',col,(g-1)*.00015+n*.00002,.50,fl,(np.abs(r-.90)<.02)*0.,(1.2,1.2))
@mat
def fabric():
    q=96; u=(X*q)%1; v=(Y*q)%1; o=((X*q).astype(int)+(Y*q).astype(int))%2; w=np.where(o==0,np.sin(np.pi*u)*(1-.35*np.cos(2*np.pi*v)),np.sin(np.pi*v)*(1-.35*np.cos(2*np.pi*u))); a=pn(.03,1.,1.3,241); b=pn(.01,.15,1.,242); col=ground([.62,.60,.57])*(.62+.44*w)[...,None]*(1+.10*a+.07*b)[...,None]; col=mix(col,col*hx('#7a5c3a')*1.5,ss(1.1,2.2,a+.3*b)*.5); fl=ground([.62,.60,.57]); save('fabric',col,w*.0005,.0,fl,np.zeros((N,N)),(.7,.7))
@mat
def button(): # quilted with buttons (sofa back, coffin lining, head of a bed)
    q=4; a_=((X+Y)*q)%1; b_=((X-Y)*q)%1; d=np.minimum(np.minimum(a_,1-a_),np.minimum(b_,1-b_)); k=np.maximum(np.minimum(a_,1-a_),np.minimum(b_,1-b_)); bt=ss(.10,.075,k); h=np.sqrt(np.clip(d*2,0,1))*.030-bt*(-.010); fold=ss(.035,.0,d); a=pn(.03,1.,1.3,251); n=pn(.002,.02,.5,252); col=ground([.60,.57,.55])*(1+.10*a+.05*n)[...,None]*(1-.55*fold*(1-bt))[...,None]; fl=ground([.60,.57,.55]); fl=mix(fl,ground([.42,.40,.39]),(d<.10)*1.); save('button',col,h,.22,fl,np.maximum((d<.012)*(k>.10)*1.,(np.abs(k-.085)<.010)*1.),(.9,.9),rel_=.55)
@mat
def metal():
    a=pn(.02,1.,1.3,261); b=pn(.004,.08,.9,262); r=ss(2.0,2.3,pn(.006,.2,1.3,263)+.5*a); sc=ss(2.2,2.8,pn(.0015,.012,.3,264,(1,.07))); col=ground([.60,.60,.59])*(1+.05*a+.04*b)[...,None]; col=mix(col,ground(hx('#6a3a1e'))*(1+.3*b)[...,None],r); col=mix(col,ground([.75,.75,.74]),bl(sc,.6)*.35); fl=ground([.60,.60,.59]); save('metal',col,b*.00012*r-r*.0004,.50*(1-r),fl,np.zeros((N,N)),(1.2,1.2))
@mat
def stone():
    d=rel(photo('Concrete034',1),60); a=pn(.02,1.,1.3,271); v=np.abs(pn(.05,.8,1.1,272)); ve=ss(.10,.0,v); col=ground(hx('#a59b8c'))*np.clip(d,.7,1.3)[...,None]*(1+.10*a)[...,None]; col=mix(col,col*.62,ve*.6); fl=ground(hx('#aca191')); save('stone',col,(d-1)*.0004,.34,fl,(ve>.93)*0.,(1.6,1.6))
@mat
def brickh():
    q=16; rw=(Y*q).astype(int); v=(Y*q)%1; u0=X*5+.5*(rw%2); u=u0%1; i=rw*100+(u0.astype(int)%5); d=np.minimum(np.minimum(u,1-u)*(q/5)*1.,np.minimum(v,1-v)); n=pn(.004,.08,.9,281); d2=d+n*.012; up=ss(.05,.11,d2); k=h1(i,3); g=rel(photo('Bricks029',1),25); col=mix(ground(hx('#8d8272'))*(1+.12*n)[...,None],mix(ground(hx('#5e2a1c')),ground(hx('#8f4a30')),k)*(1+.14*n)[...,None],up); a=pn(.04,1.,1.3,283); col=mix(col,ground(hx('#b9ae9c')),ss(1.,2.3,a+.3*n)*.7); fl=mix(ground(hx('#978b78')),mix(ground(hx('#6a3222')),ground(hx('#94503a')),np.round(k*3)/3),(d>.075)*1.); save('brickh',col,up*.008+n*.0006+(k-.5)*.002,.03,fl,(np.abs(d-.075)<.014)*1.,(1.25,1.25*16*.075/1.2/1.0))
# ---------------------------------------------------------------- doors, windows, pictures: parts of a picture (atlas)
def rect(x0,x1,y0,y1,w=.0012): return ss(x0-w,x0+w,X)*ss(x1+w,x1-w,X)*ss(y0-w,y0+w,Y)*ss(y1+w,y1-w,Y)
def rd(x0,x1,y0,y1): return np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y))
@mat
def doors(): # left half: painted room door .98 x 2.2 with four fields; right half: heavy entrance door of a flat, padded, with number and peephole. 1 = 2.2 m high, half width = 1.05 m
    g=rel(photo('Wood026',1),40); a=pn(.02,1.,1.3,291); b=pn(.004,.08,.9,292); h=np.zeros((N,N),np.float32); col=ground(hx('#8e8468')); fl=ground(hx('#958a6c')); ln=np.zeros((N,N)); L=X<.5; sx=2.1; sy=2.2
    for x0,x1,y0,y1 in((.055,.235,.08,.36),(.265,.445,.08,.36),(.055,.235,.43,.93),(.265,.445,.43,.93)):
        d=np.minimum(np.minimum(X-x0,x1-X)*sx,np.minimum(Y-y0,y1-Y)*sy); h+=-.012*ss(0,.014,d)+.010*ss(.045,.075,d); ln=np.maximum(ln,(np.abs(d)<.0022)*1.); ln=np.maximum(ln,(np.abs(d-.05)<.0022)*1.); fl=mix(fl,ground(hx('#a39878')),(d>.05)*1.); fl=mix(fl,ground(hx('#81775c')),((d>0)&(d<.05))*1.)
    ch=ss(2.45,2.55,pn(.010,.25,1.3,295)+.3*a); col=col*(1+.08*a+.03*b)[...,None]*np.clip(.7+.3*g,.8,1.2)[...,None]*carved(h,2.1,2.2,.8)[...,None]; col=mix(col,ground(hx('#5a3a24'))*np.clip(g,.5,1.5)[...,None],ch*L); col=mix(col,col*.5,ss(.10,.0,Y)*.6+ss(.06,.0,np.hypot((X-.46)*2.1,(Y-.47)*2.2)-.03)*.5)
    # right: padded door
    u=(X-.5)*sx; v=Y*sy; q=3.2; a_=((u+v)*q)%1; b_=((u-v)*q)%1; d=np.minimum(np.minimum(a_,1-a_),np.minimum(b_,1-b_)); k=np.maximum(np.minimum(a_,1-a_),np.minimum(b_,1-b_)); bt=ss(.10,.075,k); f=rd(.535,.965,.035,.965); pad=ss(.0,.004,f); hp=np.sqrt(np.clip(d*2,0,1))*.022*pad+bt*.006*pad; h=np.where(L,h,hp); cp=mix(ground(hx('#3a2620'))*np.clip(g,.5,1.5)[...,None],ground(hx('#4e1e1c'))*(1+.12*a+.05*b)[...,None]*(1-.5*ss(.035,.0,d)*(1-bt))[...,None],pad); cp=mix(cp,ground(hx('#b08a48')),bt*pad); col=np.where(L[...,None],col,cp); fr=mix(ground(hx('#40291f')),ground(hx('#5e2422')),(f>.002)*1.); fr=mix(fr,ground(hx('#c09a50')),(bt>.5)*(f>.002)*1.); fl=np.where(L[...,None],fl,fr); ln=np.where(L,ln,np.maximum((np.abs(f)<.0016)*1.,(d<.014)*(k>.10)*(f>0)*1.)); pl=rect(.70,.80,.70,.735); col=mix(col,ground(hx('#c09a50')),pl); fl=mix(fl,ground(hx('#c8a258')),(pl>.5)*1.); ln=np.maximum(ln*(1-pl),edge((pl>.5)*1.)); ph=np.hypot((X-.75)*sx,(Y-.665)*sy); pe=ss(.017,.014,ph); col=mix(col,ground(hx('#c09a50')),pe); col=mix(col,ground([.01,.01,.012]),ss(.009,.007,ph)); fl=mix(fl,ground(hx('#c8a258')),pe>.5); gl=np.where(L,.30*(1-ch),.42*pad+.2)+pl*.3; ln=np.maximum(ln,((np.abs(X-.5)<.0015)|(X<.0015))*0.); save('doors',col,h*np.ones((N,N)),gl,fl,ln,(2.1,2.2))
@mat
def night(): # what one sees through the window: roofs and the red moon. glows by itself
    r=np.random.default_rng(12); sky=mix(ground(hx('#1c0d18')),ground(hx('#4a1a22')),ss(.9,.2,Y)); mx,my=.62,.70; d=np.hypot((X-mx)*1.,(Y-my)*1.5); mo=ss(.100,.096,d); n=pn(.01,.2,1.2,301); sky=sky+hx('#c0402c')*(np.exp(-np.maximum(d-.09,0)*9)*.35)[...,None]; mc=ground(hx('#ff9a78'))*(1-.22*ss(-.2,1.4,n))[...,None]; col=mix(sky,mc,mo); cl=ss(.1,1.6,pn(.05,.9,1.4,303,(.6,2.6))); col=mix(col,col*.55+hx('#3a1420')*.5,cl*.7); fl=mix(mix(ground(hx('#2a1424')),ground(hx('#5a2030')),(Y<.55)*1.),ground(hx('#ff9e7c')),(mo>.5)*1.); W=np.zeros((N,N)); x=0; ln=edge((mo>.5)*1.); lit=np.zeros((N,N)); xs=0.
    for layer,(c,ba,va) in enumerate((('#2a1220',.30,.16),('#12080f',.16,.14))):
        xs=0.; m=np.zeros((N,N),bool)
        while xs<1:
            w=r.uniform(.06,.15); hgt=ba+r.uniform(-.3,1.)*va; k=(X>=xs)&(X<xs+w); top=hgt+np.where(r.random()<.5,(.5-np.abs((X-xs)/w-.5))*.10,0); m|=k&(Y<top); 
            for i in range(int(w/.022)):
                for j in range(12):
                    if r.random()<.10: yy=hgt-.03-j*.03; q=(X>xs+.006+i*.022)&(X<xs+.016+i*.022)&(Y>yy-.012)&(Y<yy); lit=np.where(q&m,1.,lit)
            if r.random()<.5: cx=xs+w*r.uniform(.2,.8); m|=(np.abs(X-cx)<.007)&(Y<hgt+.09)
            xs+=w
        lit=np.where(m&(lit<1),0,lit) if layer else lit; col=mix(col,ground(hx(c)),m*1.); fl=mix(fl,ground(hx(c)*(1.6 if layer==0 else 1.)),m*1.); ln=np.maximum(ln*(~m),edge(m*1.))
    col=mix(col,ground(hx('#ffb050')),lit*.8); fl=mix(fl,ground(hx('#ffbe64')),lit*1.); dirt=pn(.006,.4,1.2,305); col=col*np.clip(1-.16*dirt,.5,1.3)[...,None]; save('night',col,dirt*.0002,.9,fl,ln,(1.2,1.8),glow=np.ones((N,N),np.float32))
if __name__=='__main__':
    import time
    for n in (sys.argv[1:] or list(R)):
        t=time.time(); R[n]()

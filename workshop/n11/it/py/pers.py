# portraits for photos and posters: the hero as a human before the bite (scrubs, brown eyes, no fangs, smiling) and as he is now, asleep; Ilka laughing; Drăculea for the painting
import numpy as np,cv2; from PIL import Image
F='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/hv/w/tmp/f/'
def load(n): return np.asarray(Image.open(F+n+'.png').convert('RGBA')).astype(np.float32)/255
def im(a): return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8),'RGBA')
def warp(a,P): # P: (x,y,dx,dy,size): the picture around (x,y) moves by (dx,dy)
    h,w=a.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); U=np.zeros((h,w),np.float32); V=U.copy()
    for x,y,dx,dy,s in P: g=np.exp(-((X-x)**2+(Y-y)**2)/(2*s*s)).astype(np.float32); U+=dx*g; V+=dy*g
    return cv2.remap(a,X-U,Y-V,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def paint(a,poly,c,blur=.8,al=1.): # a soft polygon on top, four times finer
    m=Image.new('L',(a.shape[1]*4,a.shape[0]*4),0); from PIL import ImageDraw
    ImageDraw.Draw(m).polygon([(x*4,y*4) for x,y in poly],fill=255); m=np.asarray(m.resize((a.shape[1],a.shape[0]),Image.LANCZOS)).astype(np.float32)/255; m=(cv2.GaussianBlur(m,(0,0),blur) if blur else m)[...,None]*al; b=a.copy(); c=np.asarray(c,np.float32); c=c if c.ndim==3 else np.broadcast_to(c,a[...,:3].shape); b[...,:3]=a[...,:3]*(1-m)+c*m; return b
def curve(P,n=24): # smooth line through points
    P=np.array(P,float); t=np.linspace(0,1,len(P)); q=np.linspace(0,1,n); k=len(P)-1; return np.stack([np.polyval(np.polyfit(t,P[:,i],min(3,k)),q) for i in(0,1)],-1)
def mouth(a,up,low,teeth=(.93,.90,.84),n=9): # opens a smile: dark, then teeth
    U,L=curve(up),curve(low); a=paint(a,[*U,*L[::-1]],(.20,.06,.06),.9); m=U*.30+L*.70; x0,x1=U[0][0],U[-1][0]; k=lambda p,f:np.array([x0+(x1-x0)*.5,0])*[1,0]+[(p[0]-(x0+x1)/2)*f,p[1]]
    a=paint(a,[*[k(p,.86) for p in U],*[k(p,.86) for p in m[::-1]]],teeth,.7)
    for i in range(1,n): x=x0+(x1-x0)*(.07+.86*i/n); y0=np.interp(x,U[:,0],U[:,1]); y1=np.interp(x,m[:,0],m[:,1]); a=paint(a,[(x-.35,y0),(x+.35,y0),(x+.35,y1),(x-.35,y1)],(.55,.47,.42),.5,.45)
    return a
def nofang(a):
    m=np.zeros(a.shape[:2],np.uint8); cv2.line(m,(172,309),(172,325),255,8); cv2.line(m,(198,309),(199,328),255,8); q=cv2.inpaint((np.clip(a[...,:3],0,1)*255).astype(np.uint8),m,4,cv2.INPAINT_TELEA).astype(np.float32)/255; k=cv2.GaussianBlur(m,(0,0),1.).astype(np.float32)[...,None]/255; k=np.clip(k*2,0,1); a=a.copy(); a[...,:3]=a[...,:3]*(1-k)+q*k; return a
def brown(a,E=((164,236,9),(222,236,10)),c=(.62,.40,.24)): # eyes of a human
    Y,X=np.mgrid[0:448,0:448]; a=a.copy(); r,g=a[...,0],a[...,1]; red=np.clip((r-g*1.35)*4,0,1); m=np.zeros((448,448),np.float32)
    for x,y,s in E: m=np.maximum(m,np.clip((s-np.hypot(X-x,(Y-y)*1.25))/2,0,1))
    m=(m*red)[...,None]; l=np.maximum(r,g)[...,None]; a[...,:3]=a[...,:3]*(1-m)+l*np.array(c,np.float32)*m
    for x,y,s in E: a=paint(a,[(x+3.0+1.1*np.cos(t),y-3.2+1.1*np.sin(t)) for t in np.linspace(0,6.28,12)],(1,1,1),.4,.8)
    return a
def clean(a): # the clothes before that night: no blood on the shoulder
    Y,X=np.mgrid[0:448,0:448]; k=np.zeros((448,448),np.uint8); cv2.fillPoly(k,[np.array([(248,352),(300,338),(420,352),(447,372),(447,447),(236,447)])],255); r,g,b=a[...,0],a[...,1],a[...,2]; dirty=np.clip((r*1.12-g+.012)/.05,0,1)*np.clip((.42-np.maximum(r,b))/.06,0,1); m=cv2.GaussianBlur((dirty*(k>0)).astype(np.float32),(0,0),2.2)[...,None]; m=np.clip(m*1.6,0,1); l=cv2.GaussianBlur(a[...,:3].max(-1),(0,0),3.)[...,None]; t=np.clip(.10+l*.95,0,1)*np.array([.22,.52,.80],np.float32); a=a.copy(); a[...,:3]=a[...,:3]*(1-m)+t*m; return a
def before(smile=1): # the hero before that night
    a=nofang(brown(clean(load('scrubs')))); a=warp(a,[(166,212,1,-7,9),(199,213,-1,-7,9),(150,204,0,2,9),(236,200,0,3,11)])
    if smile: a=warp(a,[(164,309,-4,-7,10),(217,309,5,-7,11),(190,322,0,3,12),(150,262,0,-3,14),(236,262,0,-3,16)]); a=mouth(a,[(164,303.5),(176,308),(190,309.5),(204,308),(216,303)],[(164,303.5),(175,314),(190,319),(205,314),(216,303)])
    return im(a)
def asleep(): # as he is now, with closed eyes
    a=load('scrubs')
    for x0,x1,y in((144,180,236),(200,240,236)):
        x=np.linspace(x0,x1,20); c=(x0+x1)/2; u=1-((x-c)/((x1-x0)/2))**2; top=[(p,y-1-10*q) for p,q in zip(x,u)]; low=[(p,y+1+4.5*q) for p,q in zip(x,u)]; Y,X=np.mgrid[0:448,0:448]; s=a[222:226,int(c)-6:int(c)+7,:3].mean((0,1)); g=np.clip((Y-(y-10))/16,0,1)[...,None]; col=s*(1.02+.28*np.exp(-((g-.55)/.28)**2)-.10*g); a=paint(a,[*top,*low[::-1]],col.astype(np.float32),1.2); a=paint(a,[*[(p,q-.7) for p,q in low],*[(p,q+.9) for p,q in low[::-1]]],(.13,.08,.08),.5,.9)
    return im(warp(a,[(172,214,0,-5,9),(196,216,0,-5,9)]))
def ilka(): # she laughs
    a=load('ilka'); a=warp(a,[(172,276,-7,-7,12),(230,276,7,-7,13),(200,292,0,6,14),(150,240,0,-3,16),(255,240,0,-3,18)]); return im(mouth(a,[(163,269),(180,273.5),(200,275.5),(220,274),(238,269.5)],[(163,269),(180,284),(200,289),(220,284.5),(238,269.5)],n=11))
def drac(): return im(load('drac'))
if __name__=='__main__':
    L=[before(),before(0),asleep(),ilka()]; o=Image.new('RGB',(4*450,450),'#7d93ad')
    for i,q in enumerate(L): o.paste(q,(i*450,0),q)
    o.save('/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n12/p/pers.jpg',quality=92)

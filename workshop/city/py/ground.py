import numpy as np
from PIL import Image, ImageDraw, ImageFilter
T='osm/textures/cc0textures/'; n=512
def L(t,k=1):
    a=Image.open(T+f'{t}/{t}_Color.jpg').convert('RGB').resize((n//k,n//k),Image.LANCZOS); b=Image.open(T+f'{t}/{t}_Normal.jpg').convert('RGB').resize((n//k,n//k),Image.LANCZOS); f=lambda i:np.tile(np.asarray(i,np.float32)/255,(k,k,1)); return f(a),f(b)
def save(nm,a,b,s=1): 
    b=b.copy(); b[...,:2]=np.clip((b[...,:2]-.5)*s+.5,0,1); b[...,2]=0; Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(f'cells/{nm}.png'); Image.fromarray((b*255).astype('uint8')).save(f'cells/{nm}_x.png')
def grade(a,tint,g=1,sat=1): l=a.mean(2,keepdims=True); return np.clip((l+(a-l)*sat)**g*np.array(tint),0,1)
def tnoise(rs,c): 
    z=np.zeros((n,n)); 
    for k in range(4): q=rs.rand(c*2**k,c*2**k); q=np.pad(q,2,mode='wrap'); m=q.shape[0]; im=np.asarray(Image.fromarray((q*255).astype('uint8')).resize((n*m//(c*2**k),)*2,Image.BICUBIC),np.float32)/255; o=2*n//(c*2**k); z+=im[o:o+n,o:o+n]*.5**k
    return z/1.875
rs=np.random.RandomState(3)
def cracks(k,seed,w=2.2):
    r=np.random.RandomState(seed); im=Image.new('L',(n,n)); d=ImageDraw.Draw(im)
    def go(x,y,a,l,w):
        for i in range(l):
            a+=r.normal(0,.27); X,Y=x+np.cos(a)*11,y+np.sin(a)*11
            for ox in(-n,0,n):
                for oy in(-n,0,n): d.line([(x+ox,y+oy),(X+ox,Y+oy)],fill=255,width=max(1,int(round(w*r.uniform(.6,1.3)))))
            x,y=X,Y
            if r.rand()<.09 and l>12: go(x,y,a+r.choice([-1,1])*r.uniform(.6,1.4),l//2,w*.7)
    for i in range(k): go(r.rand()*n,r.rand()*n,r.rand()*6.3,26,w)
    return np.asarray(im.filter(ImageFilter.GaussianBlur(.7)),np.float32)/255
def groove(b,h,s): gy,gx=np.gradient(h); b=b.copy(); b[...,0]+=gx*s; b[...,1]-=gy*s; return b
a,b=L('Asphalt003'); gr,gn=L('Rocks022',4); sp=(gr.mean(2,keepdims=True)-.5)
for nm,sd in (('asphalt',1),('asphalt2',2)):
    c=cracks(1 if sd==1 else 3,sd); N=tnoise(rs,3)[...,None]; q=np.clip(a*.85+sp*.17,0,1)*(.72+.6*N); 
    if sd==2: # an old repair
        im=Image.new('L',(n,n)); ImageDraw.Draw(im).polygon([(110,140),(400,120),(420,370),(300,400),(130,380)],fill=255); m=np.asarray(im.filter(ImageFilter.GaussianBlur(1.5)),np.float32)[...,None]/255; q=q*(1-m)+(a*.55+sp*.08)*m; e=np.abs(np.gradient(m[...,0])[0])+np.abs(np.gradient(m[...,0])[1]); q*=1-np.clip(e*2.5,0,.6)[...,None]
    save(nm,q*(1-c[...,None]*.6)*[.98,.98,1.03],groove(b*.6+gn*.4,c,-.5),1.2)
a,b=L('Concrete034'); a=np.asarray(Image.open(T+'Concrete034/Concrete034_Color.jpg').convert('RGB').crop((0,0,1024,1024)).resize((n,n)),np.float32)/255; N=tnoise(rs,3)[...,None]; q=a.copy(); j=np.zeros((n,n)); s=n//4
for i in range(4):
    for k in range(4): q[i*s:i*s+s,k*s:k*s+s]=np.roll(a,(rs.randint(n),rs.randint(n)),(0,1))[i*s:i*s+s,k*s:k*s+s]*rs.uniform(.82,1.05)
    for o in(-1,0,1,2): j[(i*s+o)%n,:]=1; j[:,(i*s+o)%n]=1
j=np.asarray(Image.fromarray((j*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8)),np.float32)/255; c=cracks(2,9,1.6); g=np.maximum(j,c); save('walk',(q+sp*.1)*(.62+.6*N)*(1-g[...,None]*.75)*[.98,.95,.9],groove(np.full_like(a,.5),g,-.6),1)
a,b=L('Ground003'); save('grass',grade(a,(1.0,.92,.72),1.25,.55),b,1)
a,b=L('PavingStones033'); save('cobble',grade(a,(1,.97,.95),1.1,.7),b,1)
a,b=L('Rocks022',2); save('roof',grade(a,(.62,.62,.66),1.3,.25)*(.6+.7*tnoise(rs,3)[...,None]),b,1)
a,b=L('Ground042'); save('dirt',grade(a,(1.25,1.15,1.05),1,.8),b,1)
a,b=L('Bricks008'); save('stone',grade(a,(.98,.95,1),1,.7),b,1)
a,b=L('Wood026'); q=grade(a,(1,.95,.88),.8,.45); g=np.zeros((n,n))
for i in range(6): y0,y1=i*n//6,(i+1)*n//6; q[y0:y1]=np.roll(q,rs.randint(n),1)[y0:y1]*rs.uniform(.7,1.1); g[y0:y0+4]=1
save('wood',q*(1-g[...,None]*.85),groove(b,g,-.4),1)

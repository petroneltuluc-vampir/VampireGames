import sys,numpy as np
from PIL import Image,ImageFilter,ImageDraw
F=sys.argv[1]; R='/home/user/wizard-repo/'; rs=np.random.RandomState(5)
m=np.asarray(Image.open(sys.argv[2]).convert('RGB').resize((1913,1911),3)).astype(float)/255; g=m.mean(2); on=g>.12; ys,xs=np.nonzero(on); 
# the disc: robust edges
cx=(np.percentile(xs,.01)+np.percentile(xs,99.99))/2; cy=(np.percentile(ys,.01)+np.percentile(ys,99.99))/2; r=((np.percentile(xs,99.99)-np.percentile(xs,.01))+(np.percentile(ys,99.99)-np.percentile(ys,.01)))/4; print('moon',cx,cy,r)
n=1200; q=r*.996/.4883; M=Image.fromarray((g*255).astype(np.uint8)).resize((n,n),3,box=(cx-q/2,cy-q/2,cx+q/2,cy+q/2)) if cx-q/2>=0 else None
G=np.asarray(M).astype(float)/255; bl=np.asarray(M.filter(ImageFilter.GaussianBlur(3))).astype(float)/255; b2=np.asarray(M.filter(ImageFilter.GaussianBlur(60))).astype(float)/255
y,x=np.mgrid[0:n,0:n]/n*2-1; rr=np.hypot(x,y)/(.4883*2); L=np.clip((G+(G-bl)*1.1-b2)*1.5+.52+(b2-.5)*.35,0,1); L=L*L*(3-2*L)
stops=[0,.25,.5,.75,1]; pal=np.array([[.13,.015,.022],[.40,.055,.045],[.72,.17,.095],[.95,.40,.22],[1,.74,.52]]); C=np.stack([np.interp(L,stops,pal[:,i]) for i in range(3)],2)
sh=np.clip(.52+.62*(1-np.clip((x*.55+y*.75)*.5+.5+ .1,0,1)**1.4),0,1.1)*(1-.45*np.clip(rr,0,1)**5); C*=sh[...,None]; C[...,0]=np.clip(C[...,0]+.035,0,1); A=np.clip((1.0-rr)*n*.4883+.5,0,1); C=np.clip(C,0,1)
moon=Image.fromarray(np.dstack([C*255,A*255]).astype(np.uint8)); t=Image.new('RGB',(n,n),(90,14,12)); t.paste(moon,(0,0),moon.getchannel('A')); t.resize((768,768),Image.LANCZOS).save(R+'vampire-moon.webp',quality=80,method=6)
W,H=1600,1000; Y,X=np.mgrid[0:H,0:W].astype(float)
def fb(sx,sy,o=6,seed=1):
    r=np.random.RandomState(seed); a=np.zeros((H,W))
    for i in range(o): k=2**i; im=Image.fromarray((r.rand(max(2,int(sy*k)),max(2,int(sx*k)))*255).astype(np.uint8)).resize((W,H),3); a+=np.asarray(im)/255*.55**i
    a-=a.min(); return a/a.max()
v=Y/H; sky=np.stack([.055+.30*v**1.5,.012+.045*v**1.6,.035+.055*v],2); mx,my,mr=885,395,415; d=np.hypot(X-mx,Y-my)/mr; sky+=np.array([.62,.13,.075])*np.exp(-np.maximum(d-1,0)*2.1)[...,None]*.62
st=np.zeros((H,W)); 
for i in range(260): a,b=rs.randint(0,H*7//10),rs.randint(0,W); st[a,b]=rs.uniform(.2,.9)
sky+=np.asarray(Image.fromarray((st*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7))).astype(float)[...,None]/255*1.6*(d>1.02)[...,None]
im=Image.fromarray((np.clip(sky,0,1)*255).astype(np.uint8)); s=int(mr/.4883/1); mo=moon.resize((s,s),Image.LANCZOS); im.paste(mo,(mx-s//2,my-s//2),mo.getchannel('A')); a=np.asarray(im).astype(float)/255
c=fb(3,9,7,4); c2=fb(4,14,7,9); lit=np.exp(-np.maximum(d-.9,0)*1.6)[...,None]
for k,(cl,lo,hi,op) in enumerate(((c,.60,.92,.62),(c2,.60,.9,.5))): al=(np.clip((cl-lo)/(hi-lo),0,1)**1.2*op*(.35+.65*np.clip((v-.25)/.5,0,1)))[...,None]; a=a*(1-al)+(np.array([.10,.018,.035])+lit*np.array([.50,.10,.075])*np.clip(1.5-cl,.2,1)[...,None])*al
im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).resize((W*2,H*2),3); D=ImageDraw.Draw(im)
def bat(x,y,s,rot,f): # wings
    P=[(0,-.10),(.05,-.24),(.09,-.12),(.30,-.20*f),(.62,-.46*f),(1,-.20*f),(.86,-.02),(.80,.20),(.62,.06),(.48,.26),(.32,.10),(.16,.30),(.0,.36)]; P=P+[(-a_,b_) for a_,b_ in P[::-1]]; c_,s_=np.cos(rot),np.sin(rot); D.polygon([(2*(x+s*(a_*c_-b_*s_)),2*(y+s*(a_*s_+b_*c_))) for a_,b_ in P],fill=(16,4,9))
for b in((560,190,46,-.2,1),(470,300,30,.15,.5),(1235,150,40,.25,1.1),(1330,265,26,-.1,.6),(1120,95,20,.1,.9),(395,140,20,-.3,.8),(1440,120,17,.2,1),(255,260,24,.2,1)): bat(*b)
for dep,(col,h0,h1,s2) in enumerate((((38,9,17),250,430,3),((15,5,10),130,300,8))): # roofs
    r2=np.random.RandomState(s2); x=-20
    while x<W:
        w=r2.randint(70,170); h=r2.randint(h0,h1); D.rectangle([x*2,(H-h)*2,(x+w)*2,H*2],fill=col)
        if r2.rand()<.45: tx=x+w*r2.uniform(.2,.6); D.rectangle([tx*2,(H-h-34)*2,(tx+26)*2,(H-h-10)*2],fill=col); D.polygon([((tx-2)*2,(H-h-34)*2),((tx+13)*2,(H-h-50)*2),((tx+28)*2,(H-h-34)*2)],fill=col); [D.line([(tx+q)*2,(H-h-10)*2,(tx+q)*2,(H-h)*2],fill=col,width=5) for q in(3,23)]
        elif r2.rand()<.5: tx=x+w*r2.uniform(.2,.8); D.line([tx*2,(H-h-60)*2,tx*2,(H-h)*2],fill=col,width=4); [D.line([(tx-q)*2,(H-h-60+q)*2,(tx+q)*2,(H-h-60+q)*2],fill=col,width=3) for q in(8,14)]
        for yy in range(H-h+16,H,26):
            for xx in range(x+10,x+w-14,20):
                if r2.rand()<.05: D.rectangle([xx*2,yy*2,(xx+9)*2,(yy+14)*2],fill=(200,96,40) if dep else (120,42,30))
        x+=w+r2.randint(-8,14)
im=im.resize((W,H),Image.LANCZOS); a=np.asarray(im.filter(ImageFilter.GaussianBlur(1.1))).astype(float)/255; fog=np.clip((v-.62)/.5,0,1)[...,None]*.42; a=a*(1-fog)+np.array([.30,.05,.06])*fog
im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).convert('RGBA'); p=Image.open(F).convert('RGBA'); s=1400; p=p.resize((s,s),Image.LANCZOS); hx=.485; im.alpha_composite(p.crop((0,95,s,95+H)) if s-95>=H else p,(int(W/2-hx*s),0))
b=np.asarray(im.convert('RGB')).astype(float)/255; gl=np.asarray(Image.fromarray((np.clip((b-.62)/.38,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(26))).astype(float)/255; b=1-(1-b)*(1-gl*.22); vg=1-.42*np.clip(np.hypot((X-W/2)/(W*.62),(Y-H*.45)/(H*.8)),0,1.3)[...,None]**2.4; b=np.clip((b*1.13)*vg+rs.normal(0,.008,(H,W,1)),0,1)
o=Image.fromarray((b*255).astype(np.uint8)); o.save('hero.png'); o.save(R+'vampire-hero.webp',quality=84,method=6)
q=o.crop((800-330,85,800+330,745)); [q.resize((z,z),Image.LANCZOS).save(R+f'icon-vampire-{z}.png',optimize=True) for z in(192,512)]

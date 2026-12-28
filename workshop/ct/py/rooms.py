# the rooms behind the windows: furnished boxes, seen from the middle of the window.   rooms.py name...   -> ct/rooms/<name>.npy (linear, 0..1)
import rend; from rend import *; import cv2
RO=S+'ct/rooms/'; os.makedirs(RO,exist_ok=True); rng=np.random.default_rng(7)
def pat(kind,a,b,seed=1): # wallpaper, one metre, 512 px
    n=512; y,x=np.mgrid[0:n,0:n]/n; A=np.array(hexl(a)); C=np.array(hexl(b)); m=np.zeros((n,n))
    if kind=='stripe': m=((x*8)%1<.5)*1.+(np.abs((x*8)%1-.75)<.05)*.7
    elif kind=='damask':
        u=(x*4)%1-.5; v=(y*3+((x*4)//1%2)*.5)%1-.5; r=np.hypot(u*1.35,v); t=np.arctan2(v,u*1.35); m=(r<.30+.10*np.cos(6*t))*1.-(r<.17+.07*np.cos(6*t+PI))*1.+(r<.07)*1.; m=np.clip(m,0,1)+((np.abs(u)<.03)&(np.abs(v)>.38))*1.
    elif kind=='flower':
        r=np.random.default_rng(seed)
        for _ in range(46):
            cx,cy=r.random(2); s=.022+r.random()*.03; dx=(x-cx+.5)%1-.5; dy=(y-cy+.5)%1-.5; q=np.hypot(dx,dy); t=np.arctan2(dy,dx); m=np.maximum(m,(q<s*(1+.35*np.cos(5*t+cx*9)))*(.55+.45*(q>s*.4)))
    elif kind=='tile': f=8; e=.045; m=(((x*f)%1<e)|((y*f)%1<e))*1.
    elif kind=='check': m=((np.floor(x*4)+np.floor(y*4))%2)
    elif kind=='star':
        for i in range(5):
            for j in range(5): dx=x-(i+.5+.5*(j%2))/5%1; dy=y-(j+.5)/5; q=np.hypot(dx,dy); t=np.arctan2(dy,dx); m=np.maximum(m,(q<.028*(1+.45*np.cos(5*t))))
    k=cv2.GaussianBlur(np.random.default_rng(seed).random((n,n)).astype(np.float32),(0,0),14); k=(k-k.min())/(k.max()-k.min()); im=A*(1-m[...,None])+C*m[...,None]; return im*(.72+.45*k[...,None])
def m_pat(name,args,size=1.,rough=.8):
    g=G(name); a=np.clip(pat(*args),0,1); im=bpy.data.images.get(name) or None
    if im is None: h,w=a.shape[:2]; im=bpy.data.images.new(name,w,h,alpha=False,float_buffer=True,is_data=True); im.pixels.foreach_set(np.concatenate([a.astype(np.float32),np.ones((h,w,1),np.float32)],-1)[::-1].ravel()); im.update(); im.pack()
    t=g.n('ShaderNodeTexImage',{'image':im,'projection':'BOX','projection_blend':0.},Vector=g.vscale(g.pos(),(1/size,)*3)).outputs[0]; n=g.noise(g.pos(),2.6,6.,.62); c=g.mix(g.mul(g.ss(.5,.78,n),.55),t,g.mix(1.,t,(.42,.33,.24),'MULTIPLY')); return g.out(g.pbr(base=c,rough=rough))
def m_col(name,rough=.6,metal=0.,mott=.35,sc=14.): g=G(name); c=g.attr('Col'); n=g.noise(g.pos(),sc,5.,.6); return g.out(g.pbr(base=g.mix(g.mul(n,mott),c,g.mix(1.,c,(.35,.32,.30),'MULTIPLY')),rough=rough,metal=metal))
def m_pw(name='pw'): # polished wood, tinted
    g=G(name); c=g.attr('Col'); im=g.n('ShaderNodeTexImage',{'image':img('W26',file=PHOTO+'Wood026/Wood026_Color.jpg',data=False),'projection':'BOX','projection_blend':.1},Vector=g.vscale(g.pos(),(.9,.9,.9))).outputs[0]; q=g.mix(1.,c,g.hsv(im,v=2.6,sat=.5),'MULTIPLY'); return g.out(g.pbr(base=q,rough=.42))
def m_boards(name='boards'): # floor
    g=G(name); p=g.n('ShaderNodeSeparateXYZ',Vector=g.pos()); im=g.n('ShaderNodeTexImage',{'image':img('W26',file=PHOTO+'Wood026/Wood026_Color.jpg',data=False)},Vector=g.vscale(g.pos(),(.8,.8,1.))).outputs[0]; f=g.m('FRACT',g.mul(p.outputs['X'],7.)); l=g.ss(.05,.0,f); n=g.noise(g.pos(),2.,5.,.6); c=g.mix(l,g.hsv(im,v=.85,sat=.8),(.02,.013,.01)); return g.out(g.pbr(base=g.mix(g.mul(n,.6),c,g.mix(1.,c,(.35,.3,.26),'MULTIPLY')),rough=.5))
def m_glow(name,col,e): g=G(name); return g.out(g.n('ShaderNodeEmission',Color=(*col,1),Strength=e).outputs[0])
def m_vidro(name='vidro'): g=G(name); c=g.attr('Col'); return g.out(g.pbr(base=c,rough=.12))
rend.EXTRA.update({'cloth':lambda:m_col('cloth',.95,sc=30.),'paint2':lambda:m_col('paint2',.35),'metal2':lambda:m_col('metal2',.3,.85),'pw':m_pw,'boards':m_boards,'vidro':m_vidro,'bulb':lambda:m_glow('bulb',(1.,.80,.52),22.),'shade':lambda:m_glow('shade',(1.,.60,.28),4.2),'white2':lambda:m_col('white2',.7,mott=.25,sc=3.)})
LIG=[]
def lamp_at(x,y,z,p=60.,r=.07): LIG.append((x,y,z,p,r))
def book_row(k,x0,x1,y,z0,dep,hmax,along='x',lean=True):
    C=['#7a2a26','#2f4f63','#3f5a3a','#8a6a34','#4a3048','#b8a888','#23262c','#6a3a22','#8a8578','#1f3a52']; x=x0
    while x<x1-.02:
        w=rng.uniform(.022,.055); h=hmax*rng.uniform(.66,.97)
        if rng.random()<.06: x+=rng.uniform(.04,.14); continue
        if x+w>x1: break
        c=C[rng.integers(len(C))]
        if along=='x': k.box(x,x+w*.92,y,y+h,z0,z0+dep*rng.uniform(.75,1.),'cloth',col=c)
        else: d=dep*rng.uniform(.75,1.); k.box(z0,z0+d,y,y+h,-x-w*.92,-x,'cloth',col=c) if along=='l' else k.box(z0-d,z0,y,y+h,-x-w*.92,-x,'cloth',col=c)
        x+=w
def shelf(k,x0,x1,y0,ys,z,dep,col='#6a4326',back=True,fill=None):
    "shelves on the back wall"
    if back: k.box(x0,x1,y0,ys[-1],z,z+.02,'pw',col=col)
    for x in(x0,x1-.035): k.box(x,x+.035,y0,ys[-1]+.035,z,z+dep,'pw',col=col)
    for i,y in enumerate(ys):
        k.box(x0,x1,y,y+.03,z,z+dep,'pw',col=col)
        if fill and i<len(ys)-1: fill(x0+.05,x1-.05,y+.03,z+.03,dep-.06,ys[i+1]-y-.05)
def side_shelf(k,left,z0,z1,y0,ys,dep,col='#6a4326',fill=None):
    a,b=(0,dep) if left else (3-dep,3)
    for z in(z0,z1-.035): k.box(a,b,y0,ys[-1]+.035,z,z+.035,'pw',col=col)
    for i,y in enumerate(ys):
        k.box(a,b,y,y+.03,z0,z1,'pw',col=col)
        if fill and i<len(ys)-1: fill(y+.03,ys[i+1]-y-.05)
def bottle(k,x,y,z,h,r,c): k.lathe([(0,y),(r,y),(r,y+h*.58),(r*.38,y+h*.74),(r*.34,y+h),(0,y+h)],x,z,'vidro',n=10,col=c)
def jar(k,x,y,z,h,r,c): k.lathe([(0,y),(r,y),(r,y+h*.78),(r*.8,y+h*.84),(r*.86,y+h*.86),(r*.86,y+h),(0,y+h)],x,z,'paint2',n=12,col=c)
def bottles(k,cols,hh=(.16,.26),jarp=.4,gap=.012):
    def f(x0,x1,y,z,dep,hmax):
        x=x0
        while x<x1-.05:
            r=rng.uniform(.028,.055); h=min(hmax,rng.uniform(*hh)); c=cols[rng.integers(len(cols))]
            if rng.random()<.14: x+=.09; continue
            (jar if rng.random()<jarp else bottle)(k,x+r,y,z+dep*.5,h,r,c); x+=2*r+gap
    return f
def chair(k,x,z,ry=0.,col='#5a3a24',sx=1.):
    n=len(k.P)
    for a in(-.19,.19):
        for b in(-.19,.19): k.box(a-.018,a+.018,0,.45 if b>0 else .95,b-.018,b+.018,'pw',col=col)
    k.box(-.22,.22,.43,.47,-.21,.21,'pw',col=col)
    for y in(.62,.76,.90): k.box(-.19,.19,y,y+.05,-.20,-.175,'pw',col=col)
    k.spin(n,np.zeros(3),ry=ry)
    for p in k.P[n:]: p['V']=p['V']+[x,0,z]
def table(k,x,z,w,d,h=.75,col='#6a4326',cloth=None):
    k.box(x-w/2,x+w/2,h-.04,h,z-d/2,z+d/2,'pw',col=col)
    for a in(-1,1):
        for b in(-1,1): k.box(x+a*(w/2-.05)-.025,x+a*(w/2-.05)+.025,0,h-.04,z+b*(d/2-.05)-.025,z+b*(d/2-.05)+.025,'pw',col=col)
    if cloth: k.box(x-w/2-.02,x+w/2+.02,h-.22,h+.012,z-d/2-.02,z+d/2+.02,'cloth',col=cloth)
def pic(k,x,y,w,h,z,c1,c2,frame='#8a6a2c'):
    k.box(x-w/2-.05,x+w/2+.05,y-h/2-.05,y+h/2+.05,z,z+.03,'metal2',col=frame); k.box(x-w/2,x+w/2,y-h/2,y+h/2,z+.03,z+.036,'paint2',col=c1); k.box(x-w/2,x+w/2,y-h/2,y-h*.08,z+.036,z+.038,'paint2',col=c2); k.ball((x+w*.14,y+h*.14,z+.036),(w*.11,w*.11,.004),'paint2',col='#c8b07a')
def plant(k,x,y,z,s=1.,dead=False,pot='#8a4a30',n=16):
    k.lathe([(0,y),(.09*s,y),(.13*s,y+.20*s),(.14*s,y+.20*s),(.14*s,y+.23*s),(0,y+.21*s)],x,z,'paint2',n=14,col=pot); C=['#2f4a24','#3f5f2c','#25401f'] if not dead else ['#6a5a34','#584426','#7a6a3c']
    for i in range(n):
        a=rng.uniform(0,2*PI); r=rng.uniform(.10,.30)*s; h=rng.uniform(.15,.55)*s; p=[(x,y+.2*s,z),(x+math.sin(a)*r*.5,y+.2*s+h*.8,z+math.cos(a)*r*.5),(x+math.sin(a)*r,y+.2*s+h*(.6 if dead else .95),z+math.cos(a)*r)]; k.tube(p,[.004*s,.03*s,.004*s],'cloth',n=4,col=C[rng.integers(3)])
def carpet(k,x0,x1,z0,z1,a,b): k.box(x0,x1,0,.012,z0,z1,'cloth',col=a); k.box(x0+.08,x1-.08,.012,.016,z0+.08,z1-.08,'cloth',col=b); k.box(x0+.16,x1-.16,.016,.020,z0+.16,z1-.16,'cloth',col=a)
def hang(k,x,z,y=2.05,kind=0,H=3.,p=90.):
    k.tube([(x,y+.2,z),(x,H,z)],.008,'metal2',n=5,col='#2a2622')
    if kind==0: k.lathe([(.20,y),(.17,y+.10),(.06,y+.22),(.02,y+.24)],x,z,'shade',n=18); k.ball((x,y+.03,z),.05,'bulb')
    elif kind==1: k.lathe([(.24,y+.02),(.10,y+.16),(.03,y+.24)],x,z,'metal2',n=18,col='#2f4a3c'); k.ball((x,y+.06,z),.055,'bulb')
    else:
        k.lathe([(0,y-.05),(.05,y),(.03,y+.10),(.05,y+.18),(.01,y+.26)],x,z,'metal2',n=12,col='#9a7430')
        for i in range(6): a=2*PI*i/6; X,Z=x+math.sin(a)*.30,z+math.cos(a)*.30; k.tube([(x,y+.05,z),(x+math.sin(a)*.18,y-.04,z+math.cos(a)*.18),(X,y+.04,Z)],.010,'metal2',n=5,col='#9a7430'); k.tube([(X,y+.04,Z),(X,y+.13,Z)],.012,'white2',n=6,col='#e8e0c8'); k.ball((X,y+.16,Z),(.016,.032,.016),'bulb')
    lamp_at(x,y-.10,z,p)
def tlamp(k,x,y,z,s=1.,p=34.): k.lathe([(0,y),(.07*s,y),(.02*s,y+.05*s),(.03*s,y+.14*s),(.012*s,y+.24*s)],x,z,'metal2',n=12,col='#8a6428'); k.lathe([(.15*s,y+.20*s),(.08*s,y+.40*s)],x,z,'shade',n=18); lamp_at(x,y+.30*s,z+.02,p,.06)
def shell(k,wall,floor='boards',ceil='#cfc6b2',H=3.,D=3.4,dado=None,skirt='#d8cfba'):
    k.add(wall,[[0,0,-D],[3,0,-D],[3,H,-D],[0,H,-D]],[[0,1,2,3]]); k.add(wall,[[0,0,0],[0,0,-D],[0,H,-D],[0,H,0]],[[0,1,2,3]]); k.add(wall,[[3,0,-D],[3,0,0],[3,H,0],[3,H,-D]],[[0,1,2,3]]); k.add(floor,[[0,0,0],[3,0,0],[3,0,-D],[0,0,-D]],[[0,1,2,3]],col='#8a8274'); k.add('white2',[[0,H,-D],[3,H,-D],[3,H,0],[0,H,0]],[[0,1,2,3]],col=ceil)
    for a in((0,3,-D,-D+.025),): k.box(a[0],a[1],0,.13,a[2],a[3],'paint2',col=skirt); k.box(a[0],a[1],H-.12,H,a[2],a[3]+.06,'white2',col=ceil)
    k.box(0,.025,0,.13,-D,0,'paint2',col=skirt); k.box(2.975,3,0,.13,-D,0,'paint2',col=skirt)
    if dado: k.box(0,3,.0,.95,-D,-D+.015,'pw',col=dado); k.box(0,3,.93,.99,-D,-D+.04,'pw',col=dado); k.box(0,.015,0,.95,-D,0,'pw',col=dado); k.box(2.985,3,0,.95,-D,0,'pw',col=dado)
def door_in(k,x,D=3.4,col='#8a7a5c',w=.85): k.box(x-w/2-.08,x+w/2+.08,0,2.16,-D,-D+.04,'paint2',col='#cfc3a4'); k.box(x-w/2,x+w/2,0,2.05,-D+.04,-D+.05,'paint2',col=col); [k.box(x-w/2+.10,x+w/2-.10,a,b,-D+.05,-D+.062,'paint2',col=col) for a,b in((.15,.85),(1.0,1.9))]; k.ball((x+w/2-.08,1.0,-D+.09),.03,'metal2',col='#a8842c')
def sofa(k,x,z,w=1.5,col='#7a2622'):
    k.box(x-w/2,x+w/2,.12,.44,z,z+.75,'cloth',col=col); k.box(x-w/2,x+w/2,.44,.92,z,z+.20,'cloth',col=col); [k.box(a,b,.12,.64,z,z+.75,'cloth',col=col) for a,b in((x-w/2-.14,x-w/2),(x+w/2,x+w/2+.14))]; [k.ball((x+s*w*.25,.47,z+.48),(w*.24,.07,.27),'cloth',col=col) for s in(-1,1)]; k.ball((x-w*.32,.62,z+.32),(.18,.17,.08),'cloth',col='#b08a3c')
# ---- the rooms
def r0(k): shell(k,'wp_green',dado='#4a2f1c'); sofa(k,1.45,-3.3,1.45); pic(k,1.45,1.75,.85,.55,-3.385,'#3a4a5a','#4a4426'); carpet(k,.4,2.6,-3.0,-1.2,'#5a1f20','#8a6a34'); k.tube([(2.55,0,-2.9),(2.55,1.45,-2.9)],.014,'metal2',col='#8a6428'); k.lathe([(0,0),(.14,0),(.02,.04)],2.55,-2.9,'metal2',n=14,col='#8a6428'); k.lathe([(.22,1.40),(.12,1.70)],2.55,-2.9,'shade',n=20); lamp_at(2.55,1.55,-2.85,75); table(k,.55,-1.9,.55,.5,.5); plant(k,.3,0,-3.1,1.3,True)
def r1(k): shell(k,'wp_blue'); k.box(.75,2.05,.10,.42,-3.35,-1.45,'pw',col='#5a3a22'); k.box(.70,2.10,0,1.25,-3.38,-3.30,'pw',col='#5a3a22'); k.box(.78,2.02,.42,.58,-3.28,-1.48,'cloth',col='#c8c0ae'); k.box(.74,2.06,.30,.62,-2.75,-1.42,'cloth',col='#6a2f3a'); [k.ball((x,.66,-3.08),(.27,.10,.17),'cloth',col='#d8d2c2') for x in(1.1,1.72)]; k.box(2.25,2.65,0,.55,-3.35,-2.95,'pw',col='#5a3a22'); tlamp(k,2.45,.55,-3.12,.95,60); k.box(.02,.55,0,2.15,-2.9,-1.9,'pw',col='#4a2f1c'); k.box(.55,.565,.1,2.05,-2.86,-2.42,'pw',col='#6a4326'); k.box(.55,.565,.1,2.05,-2.38,-1.94,'pw',col='#6a4326'); pic(k,1.4,1.95,.5,.65,-3.385,'#5a4a3a','#2f3a30')
def r2(k):
    shell(k,'wp_tile','check1'); k.box(.0,2.1,0,.86,-3.38,-2.80,'paint2',col='#4f6f66'); k.box(0,2.12,.86,.91,-3.38,-2.76,'pw',col='#8a5a34'); [k.box(.04+i*.52,.50+i*.52,.10,.80,-2.80,-2.785,'paint2',col='#5f8278') for i in range(4)]; k.box(0,1.45,1.55,2.25,-3.38,-3.05,'paint2',col='#4f6f66'); [k.box(.03+i*.48,.45+i*.48,1.59,2.21,-3.05,-3.035,'paint2',col='#5f8278') for i in range(3)]
    k.box(2.2,2.85,0,.90,-3.38,-2.75,'paint2',col='#d8d4c6'); k.box(2.28,2.77,.18,.62,-2.75,-2.735,'paint2',col='#23232a'); k.lathe([(0,.90),(.13,.90),(.14,1.08),(.12,1.10),(0,1.11)],2.40,-3.05,'metal2',n=16,col='#a04a2a'); k.lathe([(0,.90),(.10,.90),(.10,1.02)],2.70,-3.15,'metal2',n=16,col='#8a8a8a'); k.lathe([(.05,2.2),(.30,1.75),(.30,1.7)],2.52,-3.1,'metal2',n=4,col='#7a5a34'); table(k,1.35,-1.55,1.0,.65,cloth='#b04a3a'); chair(k,.75,-1.2,.9); chair(k,2.0,-1.7,-1.4); hang(k,1.35,-1.75,1.95,1,p=95); [jar(k,.25+i*.16,.91,-3.2,.2,.055,c) for i,c in enumerate(('#b8a888','#a05a34','#c8c0a8'))]; [k.lathe([(0,2.25),(.10,2.26)],.3+i*.32,-3.2,'paint2',n=12,col='#c8c4b8') for i in range(3)]
def r3(k): shell(k,'wp_red',ceil='#8a7a64',dado='#3a2416'); f=lambda x0,x1,y,z,d,h: book_row(k,x0,x1,y,z,d,h); shelf(k,.05,1.42,0,[.08,.45,.80,1.15,1.50,1.85,2.20,2.55],-3.38,.30,'#4a2c18',fill=f); shelf(k,1.58,2.95,0,[.08,.45,.80,1.15,1.50,1.85,2.20,2.55],-3.38,.30,'#4a2c18',fill=f); n=len(k.P); k.box(-.36,.36,.10,.45,-.34,.36,'cloth',col='#3f5a3a'); k.box(-.36,.36,.45,1.12,-.36,-.20,'cloth',col='#3f5a3a'); [k.box(a,b,.10,.66,-.34,.38,'cloth',col='#3f5a3a') for a,b in((-.48,-.36),(.36,.48))]; k.spin(n,np.zeros(3),ry=.45); [p.__setitem__('V',p['V']+[.75,0,-1.9]) for p in k.P[n:]]; table(k,2.2,-2.1,.6,.5,.62,'#4a2c18'); tlamp(k,2.2,.62,-2.1,1.15,80); carpet(k,.35,2.65,-2.7,-1.0,'#3a2434','#8a6a3c')
def r4(k):
    shell(k,'wp_ochre'); table(k,1.5,-2.1,1.5,.85,cloth='#c8c0ae'); [chair(k,x,z,a) for x,z,a in((.95,-2.85,0),(1.55,-2.85,0),(2.1,-2.85,0),(.55,-2.0,1.57),(2.55,-2.2,-1.4))]; k.box(.7,2.3,0,1.0,-3.38,-3.02,'pw',col='#4a2c18'); k.box(.8,2.2,1.0,2.15,-3.38,-3.18,'pw',col='#4a2c18')
    for y in(1.12,1.45,1.78): k.box(.84,2.16,y,y+.02,-3.36,-3.10,'pw',col='#6a4326'); [k.ball((.98+i*.21,y+.13,-3.12),(.085,.085,.012),'paint2',col=('#c8c8c0','#6a8aa8')[i%2]) for i in range(6)]
    hang(k,1.5,-2.1,1.85,2,p=130); [bottle(k,x,.762,-2.1,.3,.04,c) for x,c in((1.3,'#1f3a24'),(1.75,'#5a1f20'))]; k.lathe([(0,.76),(.10,.765),(.15,.82)],1.5,-2.05,'paint2',n=16,col='#8a8f94')
def r5(k): # stairs
    shell(k,'wp_grey',dado='#5a4a3a')
    for i in range(11): k.box(.95+i*.19,3.0,0,.18*(i+1),-3.38,-2.45,'pw',col='#6a4a30' if i%2 else '#5f4229'); k.tube([(1.05+i*.19,.18*(i+1),-2.5),(1.05+i*.19,.18*(i+1)+.85,-2.5)],.016,'paint2',n=6,col='#d8cfba')
    k.tube([(.98,1.05,-2.5),(3.,2.98,-2.5)],.032,'pw',n=8,col='#4a2c18'); k.lathe([(.05,0),(.05,1.0),(.03,1.05),(.07,1.12),(.05,1.2),(0,1.22)],.90,-2.5,'pw',n=12,col='#4a2c18'); door_in(k,.48,col='#6a4a34'); carpet(k,.3,2.2,-2.2,-.9,'#2f3a4a','#8a5a34'); hang(k,1.2,-1.8,2.15,0,p=85); pic(k,1.75,2.15,.4,.5,-3.385,'#4a3a30','#6a5a3a'); k.box(.05,.40,0,.85,-1.7,-1.2,'pw',col='#4a2c18'); jar(k,.22,.85,-1.45,.35,.09,'#2f5a5a')
def r6(k):
    shell(k,'wp_office',dado='#5a5a4a'); table(k,1.35,-2.2,1.5,.75,.76,'#4a2c18'); k.box(1.75,2.08,.08,.72,-2.5,-1.9,'pw',col='#4a2c18'); [k.box(.05+i*.5,.51+i*.5,0,1.35,-3.38,-2.85,'metal2',col='#5a6a5e') for i in range(2)]; [k.box(.10+i*.5,.46+i*.5,.08+j*.32,.36+j*.32,-2.85,-2.835,'metal2',col='#6a7a6e') for i in range(2) for j in range(4)]
    k.box(1.3,2.75,1.25,2.35,-3.39,-3.37,'cloth',col='#c8b88a'); [k.box(1.4+rng.random()*1.0,1.55+rng.random()*1.1,1.35+rng.random()*.5,1.7+rng.random()*.5,-3.37,-3.368,'cloth',col=c) for c in('#7a9a6a','#a8784a','#6a8aa0','#b8a060')]; k.box(1.05,1.45,.76,.88,-2.35,-2.05,'metal2',col='#23262c'); k.box(1.1,1.4,.88,1.0,-2.36,-2.33,'cloth',col='#e0dcd0'); [k.box(.70+rng.random()*.1,.95,.76+i*.012,.772+i*.012,-2.4,-2.1,'cloth',col='#d8d2c0') for i in range(5)]; k.lathe([(0,.76),(.08,.76),(.012,.80),(.012,1.05)],1.8,-2.3,'metal2',n=12,col='#8a6428'); k.box(1.66,1.94,1.05,1.13,-2.37,-2.21,'shade'); lamp_at(1.8,1.02,-2.2,60); chair(k,1.3,-2.85,.2); hang(k,.8,-1.5,2.2,1,p=50)
def r7(k): shell(k,'wp_violet',dado='#3a2434'); k.box(.75,2.25,0,1.28,-3.38,-2.82,'pw',col='#1d1512'); k.box(.75,2.25,.62,.74,-2.82,-2.55,'pw',col='#1d1512'); k.box(.80,2.20,.74,.755,-2.80,-2.58,'paint2',col='#e8e4d8'); [k.box(.83+i*.052,.855+i*.052,.755,.768,-2.80,-2.68,'paint2',col='#101012') for i in range(26) if i%7 not in(2,6)]; k.box(1.2,1.8,.42,.50,-2.25,-1.92,'cloth',col='#7a2622'); [k.box(a,a+.04,0,.42,b,b+.04,'pw',col='#1d1512') for a in(1.22,1.74) for b in(-2.22,-1.98)]; [(k.lathe([(0,1.28),(.06,1.28),(.015,1.32),(.02,1.48)],x,-3.1,'metal2',n=12,col='#9a7430'),k.tube([(x,1.48,-3.1),(x,1.64,-3.1)],.014,'white2',n=8,col='#e8e0c8'),k.ball((x,1.68,-3.1),(.014,.03,.014),'bulb')) for x in(.95,1.12,1.90,2.07)]; lamp_at(1.02,1.75,-2.95,30,.05); lamp_at(1.98,1.75,-2.95,30,.05); pic(k,1.5,2.05,.7,.85,-3.385,'#2a1f24','#5a2a24'); hang(k,1.5,-1.7,2.3,2,p=70); plant(k,2.65,0,-3.0,1.4); carpet(k,.5,2.5,-2.3,-.9,'#2f2438','#7a5a8a')
def r8(k): # wrecked
    shell(k,'wp_bare',ceil='#8f8678'); [(lambda n:(k.box(-.7,.7,-.03,.03,-.09,.09,'pw',col='#7a5a3a'),k.spin(n,np.zeros(3),rz=rng.uniform(-.9,.9),ry=rng.uniform(-1,1)),[p.__setitem__('V',p['V']+[rng.uniform(.6,2.4),rng.uniform(.1,.7),rng.uniform(-3.,-2.)]) for p in k.P[n:n+1]]))(len(k.P)) for _ in range(11)]
    [k.ball((rng.uniform(.2,2.8),.04,rng.uniform(-3.2,-1.6)),(rng.uniform(.08,.24),rng.uniform(.05,.14),rng.uniform(.08,.2)),'white2',n=6,col='#a89c88') for _ in range(26)]; [k.box(x,x+.04,0,2.9,-2.0-.35*0,-1.96,'pw',col='#8a6a44') for x in(.35,.78)]; [k.box(.35,.82,.35+i*.33,.39+i*.33,-2.0,-1.96,'pw',col='#8a6a44') for i in range(8)]; k.tube([(1.9,3.0,-2.2),(1.93,2.45,-2.2)],.008,'metal2',n=5,col='#222222'); k.ball((1.93,2.40,-2.2),.05,'bulb'); lamp_at(1.93,2.30,-2.2,75); door_in(k,2.35,col='#5a5a4a')
def r9(k): shell(k,'wp_star',ceil='#c8c2b0'); k.box(.35,1.75,.12,.38,-3.35,-2.55,'pw',col='#c8b890'); k.box(.35,.41,0,.85,-3.35,-2.55,'pw',col='#c8b890'); k.box(1.69,1.75,0,.65,-3.35,-2.55,'pw',col='#c8b890'); k.box(.41,1.69,.38,.52,-3.33,-2.57,'cloth',col='#7a9ab0'); k.ball((.62,.60,-2.95),(.18,.09,.25),'cloth',col='#e0dccc'); shelf(k,2.0,2.85,0,[.10,.48,.86,1.24],-3.38,.32,'#a88a5a',fill=lambda x0,x1,y,z,d,h:[k.box(x,x+.13,y,y+rng.uniform(.10,.22),z+.05,z+.2,'paint2',col=c) for x,c in zip((x0,x0+.2,x0+.42,x0+.6),('#b04a3a','#3a6a9a','#c8a03c','#5a8a4a'))]); [k.ball((1.2+a,.56+b,-2.95),r,'cloth',col='#8a5a30') for a,b,r in((0,.10,.11),(0,.27,.085),(-.06,.34,.03),(.06,.34,.03),(-.10,.12,.045),(.10,.12,.045))]; k.ball((2.42,1.50,-3.2),.12,'shade'); lamp_at(2.42,1.5,-2.95,45); pic(k,1.05,1.75,.55,.4,-3.385,'#9ab4c4','#6a8a4a','#c8b890'); carpet(k,.6,2.4,-2.3,-1.1,'#a85a4a','#d8c89a'); hang(k,1.5,-1.7,2.2,0,p=60)
def r10(k): # painter
    shell(k,'wp_bare2')
    for x,z,a,c1,c2 in((.7,-2.5,.3,'#a85a3a','#3a2a3a'),(2.1,-2.75,-.25,'#4a6a8a','#6a5a34')):
        n=len(k.P); [k.tube([(s*.38,0,.1 if s else -.5),(0,1.85,-.12)],.018,'pw',n=6,col='#8a6a44') for s in(-1,1,0)]; k.box(-.40,.40,.62,.66,-.02,.07,'pw',col='#8a6a44'); k.box(-.36,.36,.66,1.55,-.03,.0,'cloth',col='#d8d2c0'); k.box(-.33,.33,.69,1.52,0,.004,'paint2',col=c1); k.box(-.33,.33,.69,1.0,.004,.007,'paint2',col=c2); k.ball((.1,1.25,.005),(.12,.12,.004),'paint2',col='#d8b04a'); k.spin(n,np.zeros(3),ry=a); [p.__setitem__('V',p['V']+[x,0,z]) for p in k.P[n:]]
    [k.box(1.15+i*.07,1.75+i*.05,0,.75+i*.05,-3.36+i*.03,-3.33+i*.03,'cloth',col=c) for i,c in enumerate(('#5a3a30','#6a7a5a','#a8843c'))]; table(k,1.45,-1.6,.7,.45,.6); [jar(k,1.2+i*.12,.6,-1.6,.14,.04,c) for i,c in enumerate(('#b04a3a','#3a6a9a','#c8a03c','#e0dccc','#3a5a3a'))]; hang(k,1.5,-2.0,2.2,1,p=120); plant(k,2.75,0,-3.1,1.2,True)
def r11(k): shell(k,'wp_bath','check2',ceil='#c0c4bc'); k.sweep([(.12,-3.3),(.12,-2.62),(.62,-2.50),(.62,-2.56),(.20,-2.70),(.20,-3.22),(.62,-3.32),(.62,-3.38)],.35,1.95,'paint2',col='#d8d6cc'); k.box(.35,.42,.12,.62,-3.38,-2.52,'paint2',col='#d8d6cc'); k.box(1.88,1.95,.12,.62,-3.38,-2.52,'paint2',col='#d8d6cc'); k.tube([(.62,.62,-3.32),(.62,.95,-3.30),(.62,.98,-3.15),(.62,.88,-3.10)],.018,'metal2',n=8,col='#b0b0b0'); k.lathe([(.09,0),(.06,.35),(.07,.72)],2.5,-3.12,'paint2',n=14,col='#d8d6cc'); k.lathe([(0,.72),(.20,.74),(.27,.86),(.25,.86),(.10,.78)],2.5,-3.08,'paint2',n=20,col='#d8d6cc'); pic(k,2.5,1.62,.5,.65,-3.385,'#6a7a80','#5a6a72','#b0a890'); k.box(.55,1.35,1.45,2.0,-3.38,-3.36,'cloth',col='#b86a5a'); k.ball((2.5,2.12,-3.28),.085,'bulb'); lamp_at(2.5,2.05,-3.1,55); hang(k,1.2,-1.8,2.3,0,p=55); k.box(2.05,2.15,.0,.38,-2.0,-1.8,'pw',col='#a88a5a')
# ---- the shops: 4 m deep
def s_bakery(k):
    shell(k,'wp_bake','check3',H=3.3,D=4.); loaf=lambda x,y,z,s=1.,c='#a8682c': k.ball((x,y+.05*s,z),(.13*s,.062*s,.075*s),'cloth',n=12,col=c); C=['#a8682c','#8a4f20','#c08444','#9a5a26']
    def fill(x0,x1,y,z,d,h):
        x=x0+.10
        while x<x1-.1:
            if rng.random()<.72: loaf(x,y,z+d*.45,rng.uniform(.85,1.15),C[rng.integers(4)])
            x+=.29
    shelf(k,.15,2.85,.95,[1.0,1.36,1.72,2.08,2.44],-3.98,.36,'#8a5a30',fill=fill); k.box(.15,2.85,0,.95,-3.98,-3.55,'pw',col='#7a4a28'); k.box(.3,2.7,0,.95,-2.75,-2.25,'pw',col='#7a4a28'); [k.box(.36+i*.6,.88+i*.6,.12,.80,-2.25,-2.235,'pw',col='#9a6a3c') for i in range(4)]; k.box(.25,2.75,.95,1.0,-2.80,-2.18,'white2',col='#c8c0ae'); [k.lathe([(0,1.0),(.17,1.0),(.22,1.10),(.21,1.10),(.15,1.03)],x,-2.45,'cloth',n=14,col='#8a6234') for x in(.62,1.3)]; [loaf(.62+rng.uniform(-.09,.09),1.03+i*.025,-2.45+rng.uniform(-.08,.08),.75,C[i%4]) for i in range(6)]; [loaf(1.3+rng.uniform(-.09,.09),1.03+i*.025,-2.45+rng.uniform(-.08,.08),.7,C[i%4]) for i in range(5)]; k.box(1.95,2.42,1.0,1.36,-2.65,-2.32,'metal2',col='#8a6428'); k.box(1.98,2.39,1.12,1.33,-2.32,-2.315,'paint2',col='#d8d2c0'); hang(k,.85,-2.3,2.2,0,3.3,85); hang(k,2.15,-2.3,2.2,0,3.3,85); pic(k,1.5,2.85,1.2,.42,-3.985,'#c8a868','#8a4a24'); n=len(k.P); k.lathe([(0,0),(.16,0),(.2,.42),(.19,.42)],.45,-1.2,'cloth',n=16,col='#8a6234'); [k.tube([(.45+rng.uniform(-.06,.06),.2,-1.2),(.45+rng.uniform(-.2,.2),.95,-1.2+rng.uniform(-.1,.1))],.035,'cloth',n=7,col=C[i%4]) for i in range(6)]
def s_books(k):
    shell(k,'wp_red','boards',ceil='#a89878',H=3.3,D=4.); ys=[.1,.46,.82,1.18,1.54,1.90,2.26,2.62]; f=lambda x0,x1,y,z,d,h: book_row(k,x0,x1,y,z,d,h); shelf(k,.32,1.50,0,ys,-3.98,.30,'#5a3820',fill=f); shelf(k,1.50,2.68,0,ys,-3.98,.30,'#5a3820',fill=f)
    side_shelf(k,True,-3.7,-1.2,0,ys,.30,'#5a3820',lambda y,h: book_row(k,1.24,3.66,y,.02,.24,h,'l')); side_shelf(k,False,-3.7,-1.2,0,ys,.30,'#5a3820',lambda y,h: book_row(k,1.24,3.66,y,2.98,.24,h,'r')); table(k,1.5,-2.0,1.1,.7,.72,'#5a3820'); C=['#7a2a26','#2f4f63','#3f5a3a','#8a6a34','#b8a888']
    for sx,m in((1.15,7),(1.5,4),(1.85,9)):
        y=.72
        for i in range(m): h=rng.uniform(.025,.05); a=rng.uniform(-.03,.03); k.box(sx-.12+a,sx+.12+a,y,y+h,-2.1,-1.80,'cloth',col=C[rng.integers(5)]); y+=h
    hang(k,1.5,-2.2,2.25,0,3.3,95); hang(k,1.5,-3.3,2.45,1,3.3,60); [k.tube([(2.45+dx,0,-3.0),(2.50+dx,2.7,-3.62)],.018,'pw',n=6,col='#8a6a44') for dx in(-.2,.2)]; [k.tube([(2.25+i*.004,.3+i*.32,-3.07-i*.073),(2.66+i*.004,.3+i*.32,-3.07-i*.073)],.014,'pw',n=5,col='#8a6a44') for i in range(8)]
def s_pharm(k):
    shell(k,'wp_pharm','check1',H=3.3,D=4.); cols=['#7a3f1c','#2f5a4a','#c8c0a8','#3a5a7a','#8a5a24','#d8d4c4']; shelf(k,.12,2.88,1.05,[1.10,1.42,1.74,2.06,2.38,2.70],-3.98,.28,'#6a4a2c',fill=bottles(k,cols)); k.box(.12,2.88,0,1.08,-3.98,-3.60,'pw',col='#6a4a2c'); [(k.box(.16+i*.273,.40+i*.273,.08+j*.24,.29+j*.24,-3.60,-3.585,'pw',col='#8a6438'),k.ball((.28+i*.273,.185+j*.24,-3.575),.016,'metal2',col='#a8842c')) for i in range(10) for j in range(4)]
    k.box(.9,2.85,0,.98,-2.75,-2.25,'pw',col='#6a4a2c'); k.box(.84,2.9,.98,1.03,-2.82,-2.18,'white2',col='#b8b4a8'); [k.box(.96+i*.47,1.38+i*.47,.12,.86,-2.25,-2.235,'pw',col='#8a6438') for i in range(4)]; k.tube([(1.5,1.03,-2.5),(1.5,1.42,-2.5)],.012,'metal2',n=8,col='#a8842c'); k.tube([(1.28,1.36,-2.5),(1.72,1.42,-2.5)],.008,'metal2',n=6,col='#a8842c'); [k.lathe([(0,y),(.08,y+.01),(.10,y+.03)],x,-2.5,'metal2',n=14,col='#a8842c') for x,y in((1.28,1.14),(1.72,1.20))]; [jar(k,2.05+i*.2,1.03,-2.5,.26,.075,c) for i,c in enumerate(('#d8d4c4','#3a5a7a','#d8d4c4'))]; hang(k,1.0,-2.3,2.3,1,3.3,90); hang(k,2.2,-2.3,2.3,1,3.3,90); k.lathe([(0,2.82),(.10,2.83),(.13,2.98),(.03,3.08)],1.5,-3.8,'vidro',n=16,col='#2f7a4a')
def s_flow(k):
    shell(k,'wp_flow','check2',ceil='#b8c0a8',H=3.3,D=4.)
    for j,(y,z) in enumerate(((.85,-3.7),(.55,-3.3),(.25,-2.9))):
        k.box(.15,2.85,0,y,z-.2,z+.2,'pw',col='#5f7a5a'); 
        for i in range(8): plant(k,.35+i*.33+rng.uniform(-.04,.04),y,z,rng.uniform(.62,.9),rng.random()<.45,['#8a4a30','#a8683c','#5a6a72','#7a3f34'][rng.integers(4)],12)
    F=['#b03a4a','#d8a03c','#c8c0d8','#8a4a8a','#c86a3a']
    for x,z in((.45,-1.9),(.95,-2.2),(2.1,-2.2),(2.6,-1.9)):
        k.lathe([(0,0),(.13,0),(.17,.36),(.16,.36),(.12,.06)],x,z,'metal2',n=16,col='#8a9090'); c=F[rng.integers(5)]
        for i in range(11): a=rng.uniform(0,2*PI); r=rng.uniform(.04,.20); h=rng.uniform(.6,.86); p=(x+math.sin(a)*r,h,z+math.cos(a)*r); k.tube([(x,.2,z),p],.006,'cloth',n=4,col='#3f5a2c'); k.ball(p,rng.uniform(.026,.042),'cloth',n=8,col=c)
    [(k.tube([(x,2.55,-2.6),(x,3.3,-2.6)],.006,'metal2',n=4,col='#444444'),plant(k,x,2.35,-2.6,.95,i==1)) for i,x in enumerate((.5,1.5,2.5))]; k.box(.05,.75,1.75,2.4,-3.99,-3.96,'cloth',col='#23302a'); hang(k,1.0,-2.0,2.25,1,3.3,80); hang(k,2.0,-3.0,2.5,1,3.3,90)
def s_cafe(k):
    shell(k,'wp_cafe','check3',ceil='#a89878',H=3.3,D=4.,dado='#4a2c18'); shelf(k,.3,1.85,1.45,[1.5,1.85,2.2,2.55],-3.98,.25,'#4a2c18',fill=bottles(k,['#1f3a24','#5a2a14','#8a5a24','#c8c0a8','#3a1f24'],(.22,.30),.15)); k.box(.15,2.1,0,1.02,-3.2,-2.75,'pw',col='#5a3820'); k.box(.10,2.15,1.02,1.07,-3.25,-2.68,'white2',col='#8a8478'); [k.box(.22+i*.47,.63+i*.47,.15,.88,-2.75,-2.735,'pw',col='#7a5030') for i in range(4)]
    k.box(.35,.95,1.07,1.50,-3.15,-2.80,'metal2',col='#b8683a'); k.lathe([(.02,1.50),(.12,1.52),(.14,1.66),(.02,1.80)],.65,-2.98,'metal2',n=16,col='#b8683a'); k.box(.40,.90,1.20,1.24,-2.80,-2.70,'metal2',col='#c8c0b0'); [k.lathe([(0,1.07),(.035,1.07),(.045,1.14),(.04,1.14)],1.15+i*.12,-2.9,'white2',n=10,col='#d8d4c8') for i in range(6)]; k.box(2.25,2.85,1.35,2.25,-3.985,-3.96,'cloth',col='#1d211f'); k.box(2.20,2.90,1.30,2.30,-3.99,-3.97,'pw',col='#6a4326'); [k.box(2.32,2.32+rng.uniform(.2,.45),2.08-i*.12,2.10-i*.12,-3.96,-3.955,'cloth',col='#c8c8c0') for i in range(6)]
    for x,z in((.75,-1.55),(2.25,-1.75)):
        k.lathe([(0,0),(.22,0),(.03,.05),(.03,.70),(.10,.74)],x,z,'metal2',n=14,col='#2a2a2e'); k.lathe([(0,.74),(.36,.74),(.36,.77),(0,.77)],x,z,'white2',n=24,col='#c8c0b0'); chair(k,x-.5,z-.1,1.4,'#3a2416'); chair(k,x+.48,z-.25,-1.2,'#3a2416'); k.lathe([(0,.77),(.04,.77),(.05,.84),(.045,.84)],x-.08,z,'white2',n=10,col='#d8d4c8'); bottle(k,x+.1,.77,z-.08,.26,.035,'#1f3a24'); k.ball((x+.1,1.06,z-.08),(.014,.03,.014),'bulb')
    hang(k,.75,-1.7,2.1,0,3.3,80); hang(k,2.25,-1.9,2.1,0,3.3,80); hang(k,1.1,-2.95,2.3,1,3.3,60)
WP={'wp_green':('damask','#3f5240','#55694f'),'wp_blue':('stripe','#5a6a7c','#7f8c98'),'wp_tile':('tile','#c8c4b0','#8a8674'),'wp_red':('damask','#5a2826','#6f3a32'),'wp_ochre':('flower','#a8874e','#7a4a30'),'wp_grey':('stripe','#8a8676','#9f9a88'),'wp_office':('stripe','#7c866e','#74806a'),'wp_violet':('damask','#54405e','#6a5674'),'wp_bare':('flower','#8f7e6a','#75695a'),'wp_star':('star','#b8a468','#e8dcae'),'wp_bare2':('stripe','#a39a86','#a89f8b'),'wp_bath':('tile','#a8c0b0','#d8dcd0'),'wp_bake':('flower','#b89a64','#8a5a34'),'wp_pharm':('stripe','#8f9a86','#a2ac96'),'wp_flow':('stripe','#93a286','#a6b298'),'wp_cafe':('damask','#6a4430','#7f553c'),'check1':('check','#2a2a2c','#b0aa9c'),'check2':('check','#4a5a54','#b4b8aa'),'check3':('check','#5a2f24','#bba888')}
for q in WP: rend.EXTRA[q]=(lambda q=q:m_pat(q,WP[q],1.,.35 if q.startswith('check') or 'tile' in q or 'bath' in q else .85))
ROOMS={'room%d'%i:(globals()['r%d'%i],3.,3.,0.,7.,256) for i in range(12)}
for q,f in(('shop',s_bakery),('shopB',s_books),('shopC',s_pharm),('shopD',s_flow),('shoplit',s_cafe)): ROOMS['shop_'+q]=(f,3.,3.1,.1,5.,512)
def render(n):
    t=time.time(); f,W,H,y0,KK,px=ROOMS[n]; LIG.clear(); k=K(True); f(k); w=px*2 if px<400 else px; h=int(round(w*H/W)); s=reset(w,h,int(os.environ.get('SPP',90))); s.cycles.use_denoising=True; s.cycles.max_bounces=5; s.cycles.diffuse_bounces=4; s.cycles.glossy_bounces=2; s.cycles.sample_clamp_indirect=4.; MATS.clear(); put(k); world((0,0,0),(0,0,0),(0,0,0),0.)
    for x,y,z,p,r in LIG: l=bpy.data.lights.new('l','POINT'); l.energy=p; l.shadow_soft_size=r; l.color=(1.,.86,.66); o=bpy.data.objects.new('l',l); o.location=(x,-z,y); bpy.context.collection.objects.link(o)
    l=bpy.data.lights.new('fill','AREA'); l.energy=14.; l.size=2.6; l.color=(.75,.82,1.); o=bpy.data.objects.new('fill',l); bpy.context.collection.objects.link(o); look_at(o,(1.5,1.6,.25),(1.5,1.5,-3.)); o.visible_camera=False
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); c.sensor_fit='HORIZONTAL'; c.lens=c.sensor_width/2/(W/2/KK); look_at(o,(W/2,y0+H/2,KK),(W/2,y0+H/2,0.)); s.camera=o; c.clip_start=.1; c.clip_end=40
    im=s.render.image_settings; im.file_format='OPEN_EXR'; im.color_mode='RGB'; im.color_depth='16'; s.render.film_transparent=False; s.render.filepath=RO+n+'.exr'; bpy.ops.render.render(write_still=True)
    import OpenEXR
    F=OpenEXR.File(RO+n+'.exr').channels(); a=[v.pixels for q,v in F.items() if v.pixels.ndim==3][0] if any(v.pixels.ndim==3 for v in F.values()) else np.stack([F[q].pixels for q in 'RGB'],-1); a=a[...,:3].astype(np.float32); os.remove(RO+n+'.exr'); lum=a.mean(-1); a=a*(.42/np.percentile(lum,88)); a=a/(1+np.maximum(a-.75,0)*.8); np.save(RO+n+'.npy',cv2.resize(np.clip(a,0,1),(px,px),interpolation=cv2.INTER_AREA).astype(np.float16)); print('ROOM',n,'%.1fs'%(time.time()-t),flush=True)
if __name__=='__main__':
    for n in sys.argv[1:]: render(n)

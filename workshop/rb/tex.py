import numpy as np, sys, os
from PIL import Image, ImageFilter
B='repo/Assets/Avatars/'
P={'me':('Professions/Business_Male_01','m005'),'vampM':('Professions/Business_Male_03','m020'),'vampF':('Professions/Business_Female_02','f015'),'hum0':('Adults/Male_Adult_06','m011'),'hum1':('Adults/Female_Adult_07','f007'),'hum2':('Adults/Male_Adult_12','m007'),'hum3':('Adults/Female_Adult_01','f001'),'zom0':('Professions/Medical_Male_03','m153'),'zom1':('Professions/Business_Male_07','m018'),'zom2':('Adults/Female_Adult_14','f017'),'zom3':('Adults/Male_Adult_16','m019')}
os.makedirs('out',exist_ok=True)
def noise(rs,n,cells):
    a=np.zeros((n,n),np.float32); amp=1;t=0
    for k in range(5):
        c=cells*2**k
        if c>n: break
        a+=amp*np.asarray(Image.fromarray((rs.rand(c,c)*255).astype('uint8')).resize((n,n),Image.BICUBIC),np.float32)/255; t+=amp; amp*=.55
    a/=t; return np.clip((a-.5)*2.2+.5,0,1)
def load(f,n): return np.asarray(Image.open(f).convert('RGB').resize((n,n),Image.LANCZOS),np.float32)/255
lum=lambda a:(a*[.3,.55,.15]).sum(2,keepdims=True)
def skin(a): # how much a pixel looks like skin
    r,g,b=a[...,0],a[...,1],a[...,2]; m=np.clip((r-b-.10)*9,0,1)*np.clip((r-.33)*7,0,1)*np.clip((r-g-.03)*18,0,1)*np.clip((.42-(r-g))*9,0,1); im=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(2)); return np.asarray(im,np.float32)[...,None]/255
def spot(n,cx,cy,rx,ry,soft=.5):
    y,x=np.mgrid[0:n,0:n]/n; d=np.hypot((x-cx)/rx,(y-cy)/ry); return np.clip((1+soft-d)/soft/1,0,1)[...,None].clip(0,1)
mix=lambda a,b,m:a*(1-m)+np.asarray(b,np.float32)*m
for i,(k,(d,c)) in enumerate(P.items()):
    if len(sys.argv)>1 and k not in sys.argv[1:]: continue
    rs=np.random.RandomState(40+i); T=B+d+'/Textures/'+c; n=1024; body=load(T+'_body_color.tga',n); head=load(T+'_head_color.tga',n); op=None
    if os.path.exists(T+'_opacity_color.tga'):
        o=Image.open(T+'_opacity_color.tga').convert('RGBA').resize((n,n),Image.LANCZOS); o=np.asarray(o,np.float32)/255; op=o
    face=spot(n,.5,.30,.22,.2,.5); fem=c[0]=='f'; ex=.43 if fem else .435; ey=.283; my=.403
    hair=(1-skin(head))*(1-spot(n,.5,.33,.17,.13,.4))
    yy,xx=np.mgrid[0:n,0:n][...,None]/n; sb=skin(body)
    top=~((yy>.59)&(xx<.36)) # below: mouth, eye, spare hair
    if k=='me' or k.startswith('vamp'):
        def pale(a,ms): l=lum(a); p=l**.85*np.array([1.03,.955,.945]); p=mix(p*1.12+.03,a,.16); return mix(a,p,ms)
        head=np.where(top,pale(head,np.maximum(skin(head),spot(n,.5,.31,.15,.13,.5))),head); body=pale(body,sb)
        for sx in (-1,1): head=mix(head,head*[.62,.38,.42],spot(n,.5+sx*(.5-ex),ey-.002,.036,.02,1.1)*.8)
        lip=spot(n,.5,my,.045,.014,.5); head=mix(head,lum(head)*[1.05,.2,.24]+[.06,0,0],lip*(.22 if not fem else .75))
        for sx in (-1,1): head=mix(head,head*[.72,.66,.72],spot(n,.5+sx*.125,.40,.03,.06,1.2)*.5) # hollow cheeks
        if k=='me':
            head=mix(head,head*.42,np.clip(hair*top,0,1)); op[...,:3]*=.42
            # slim red stubble-free face, crimson lining for the tie is kept
        if k=='vampM': body=mix(body,body*[.95,.72,.82],1-sb)
        if k=='vampF': body=np.clip(mix(body,lum(body)*[1.9,.25,.4],(1-sb)*.55),0,1)
        iris=[1.0,.05,.03]
    if k.startswith('hum'): head=mix(head,head*[1.03,.99,.96],top)
    if k.startswith('zom'):
        n1=noise(rs,n,5)[...,None]; n2=noise(rs,n,12)[...,None]; n3=noise(rs,n,28)[...,None]
        tint=[[.80,.83,.70],[.74,.78,.76],[.83,.82,.70],[.77,.80,.72]][int(k[-1])]
        def rot(a,ms):
            l=lum(a); l=np.clip(l/max(.05,float((l*ms).sum()/(ms.sum()+1)))*.60,0,1.1); s=l**1.1*np.array(tint)*1.16; s=mix(s,s*[.72,.52,.62],np.clip((n1-.58)*4,0,1)*.6); s=mix(s,s*[.45,.42,.36],np.clip((n2-.68)*5,0,1)*.6)
            v=np.clip(1-np.abs(n3-.5)*26,0,1); s=mix(s,s*[.5,.55,.68],v*.45); wound=np.clip((n2*.5+n1*.5-.80)*16,0,1); s=mix(s,[.2,.03,.03],wound*.9); return mix(a,s,ms)
        head=np.where(top,rot(head,np.maximum(skin(head),spot(n,.5,.33,.17,.15,.4))),head); body=rot(body,sb)
        head=mix(head,head*.55,hair*top)
        for sx in (-1,1): head=mix(head,head*[.36,.27,.28],spot(n,.5+sx*(.5-ex),ey,.036,.024,.9)*.9); head=mix(head,head*[.5,.48,.45],spot(n,.5+sx*.12,.40,.032,.07,1.0)*.75)
        drip=np.clip((noise(rs,n,9)[...,None]-.40)*7,0,1); head=mix(head,[.17,.018,.02],spot(n,.5,my+.03,.055,.055,.9)*drip*.75)
        cl=1-sb; body=mix(body,lum(body)*[.92,.86,.74],cl*.5); body=mix(body,body*[.42,.36,.29],cl*np.clip((n1-.42)*3,0,1)*.85); body=mix(body,[.16,.022,.022],cl*np.clip((n2*.6+n1*.4-.76)*14,0,1)*.8); body=mix(body,body*.35,cl*np.clip((n3*.6+n2*.4-.72)*9,0,1)*.6); body*=.86
        if op is not None: op[...,:3]*=[.55,.52,.46]
        iris=None
    # the eyes: iris at (.262,.932)
    y,x=np.mgrid[0:n,0:n]/n; de=np.hypot(x-.262,y-.932)[...,None]
    if k=='me' or k.startswith('vamp'): head=mix(head,lum(head)*np.array(iris)*1.5+np.array(iris)*.6,np.clip((.0215-de)*400,0,1)*np.clip((de-.0065)*500,0,1)); head=mix(head,head*[1,.8,.78],np.clip((.09-de)*40,0,1)*np.clip((de-.021)*200,0,1))
    if k.startswith('zom'): head=mix(head,[.80,.76,.60],np.clip((.075-de)*60,0,1)*.7); head=mix(head,[.80,.84,.74],np.clip((.021-de)*300,0,1)*.8); head=mix(head,[.25,.25,.2],np.clip((.006-de)*400,0,1))
    im=Image.new('RGBA',(1536,1024),(0,0,0,255)); f=lambda a:Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))
    im.paste(f(body).resize((768,1024),Image.LANCZOS),(0,0)); im.paste(f(head).resize((768,704),Image.LANCZOS),(768,0))
    if op is not None: im.paste(f(op).resize((768,320),Image.LANCZOS),(768,704))
    im.save(f'out/{k}.webp',quality=80,alpha_quality=80,method=5)
    im.convert('RGB').resize((768,512)).save(f'out/{k}.png')

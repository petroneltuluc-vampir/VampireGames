# portraits and small faces from the new pictures:  pack2.py [dry]
import sys,os
from PIL import Image
B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/'; O='/home/user/wizard-repo/racing/'; dry='dry' in sys.argv
IDS='vlad nocta krix vespira volt nyx ssar zsira gogmog idada falx marea rigel vega'.split(); PRE={'vlad':'_vlad','nocta':'_nocta','krix':'_krix','vespira':'_vespira','volt':'_volt','nyx':'_nyx','ssar':'_ssar','zsira':'_zsira','gogmog':'_gogmog','idada':'_idada','falx':'_falx','marea':'_marea','rigel':'_rigel','vega':'_vega'}
# left edge, upper edge, right edge of the square face picture, as parts of width, height, width
BOX={'vlad':(.18,.05,.82),'nocta':(.19,.08,.81),'krix':(.16,.12,.84),'vespira':(.18,.14,.84),'volt':(.19,.10,.81),'nyx':(.21,.10,.83),'ssar':(.10,.08,.76),'zsira':(.22,.12,.86),'gogmog':(.02,.02,.98),'idada':(.0,.06,.96),'falx':(.16,.180,.80),'marea':(.18,.180,.82),'rigel':(.19,.17,.81),'vega':(.19,.17,.81)}
F=Image.new('RGBA',(160*len(IDS),160)); sz={}
import numpy as np
from scipy.ndimage import gaussian_filter1d
def fade(im,width=150):
    "where the edge of the picture cuts through the body, it fades out softly: the longer the cut, the wider the fade"
    a=np.asarray(im).astype(float); H,W=a.shape[:2]; X=np.arange(W)[None]; al=a[...,3].copy()
    for e,d in((al[:,:3].mean(1),X),(al[:,-3:].mean(1),W-1-X)):
        s=gaussian_filter1d((e>30).astype(float),34,mode='nearest'); s=np.maximum(s,0)**.8; t=np.clip(d/np.maximum(s[:,None]*width,1),0,1); m=t*t*(3-2*t); m=np.where(s[:,None]<.02,1,m); a[...,3]*=m
    return Image.fromarray(a.round().clip(0,255).astype(np.uint8))
for i,n in enumerate(IDS):
    p=B+'final/'+n+'.png'; q_=B+'final.draft/'+n+'.png'; p=q_ if os.environ.get('DRAFT') and os.path.exists(q_) else p
    if not os.path.exists(p):
        print('missing',n); p=B+PRE[n]+'.png'
        if not dry: sys.exit('all final pictures are needed')
        if not os.path.exists(p): continue
    im=Image.open(p).convert('RGBA'); x0,y0,x1=BOX[n]; w=(x1-x0)*im.width; f=im.crop((int(x0*im.width),int(y0*im.height),int(x0*im.width+w),int(y0*im.height+w))).resize((160,160),Image.LANCZOS); F.paste(f,(i*160,0))
    if not dry: assert im.size==(960,1200),im.size; g=fade(im)
    if not dry:
        if n=='vespira': q=np.asarray(g).copy(); l=q[...,3].astype(int); q[...,3]=np.where((l>60)&(l<248),(l+4)//8*8,l); g=Image.fromarray(q)
        g.save(O+n+'.webp',quality=84 if n=='vespira' else 88,method=6,alpha_quality=90); sz[n]=os.path.getsize(O+n+'.webp')//1024
if dry: b=Image.new('RGBA',(160*7,320),(58,40,62,255)); b.alpha_composite(F.crop((0,0,1120,160)),(0,0)); b.alpha_composite(F.crop((1120,0,2240,160)),(0,160)); b=b.resize((1680,480)); b.convert('RGB').save('facesdry.png')
else: F.save(O+'faces.webp',quality=86,method=6); print(sz,'faces',os.path.getsize(O+'faces.webp')//1024,'KB')

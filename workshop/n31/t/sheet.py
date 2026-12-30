# all 14 maps from above with names: left the race, right capture the flag
import json, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
S='/tmp/claude-0/s/419743353919/scratchpad/n31/'; R={**json.load(open(S+'a.json')),**json.load(open(S+'b.json'))}
f=lambda s,b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
W=[('canyon','Canyon Run'),('dust','Ship graveyard'),('forest','Alien forest'),('desert','Alien desert'),('mushroom','NAME'),('megalith','Forgotten Megaliths'),('darkmega','Dark Megaliths')]
import re; h=open('/home/user/vampiregames/flight.html').read(); W=[(k,re.search(r'data-t="%s"[^>]*>([^<]*)<'%k,h).group(1)) for k,_ in W]
Q,G,B,M,T=720,12,56,36,96; w=2*M+4*Q+2*G+B; H=2*M+4*(Q+T)+3*28; out=Image.new('RGB',(w,H),(14,16,24)); d=ImageDraw.Draw(out)
def tag(x,y,t,c,s=30):
    F=f(s); l=d.textlength(t,font=F); d.rounded_rectangle((x,y,x+l+28,y+s+22),12,fill=(10,12,20)); d.text((x+14,y+8),t,font=F,fill=c)
for n,(k,name) in enumerate(W):
    x0=M+(n%2)*(2*Q+G+B); y0=M+(n//2)*(Q+T+28); d.text((x0,y0+18),name,font=f(50),fill=(240,242,250)); y=y0+T-4; half=480 if k=='canyon' else 440
    for m,mode in enumerate(('race','flag')):
        im=Image.open(f'{S}out/top-{k}-{mode}.jpg').convert('RGB'); s=im.size[0]; c=int(s*(480-half)/960); im=im.crop((c,c,s-c,s-c)).resize((Q,Q),Image.LANCZOS)
        a=np.asarray(im).astype(float)
        if k=='canyon': q=(a.sum(2)<40)[...,None]; a=np.where(q,np.array([58,38,30.]),a)
        if k=='darkmega': a=255*(a/255)**.62
        im=Image.fromarray(a.clip(0,255).astype('uint8')); x=x0+m*(Q+G); out.paste(im,(x,y)); P=lambda u,v:(x+(u/half+1)*Q/2,y+(v/half+1)*Q/2)
        if mode=='flag':
            for fx,col in ((-265,(255,150,40)),(265,(60,150,255))): q=P(fx,0); d.ellipse((q[0]-15,q[1]-15,q[0]+15,q[1]+15),fill=col,outline=(255,255,255),width=4)
        else:
            L=R[k+'-race']['W']; a0,a1=L[7],L[9]; q=P(*L[7]); an=math.atan2(a1[1]-a0[1],a1[0]-a0[0]); d.polygon([(q[0]+math.cos(an+g)*r,q[1]+math.sin(an+g)*r) for g,r in ((0,30),(2.4,22),(3.1416,8),(-2.4,22))],fill=(255,255,255),outline=(20,20,30))
        tag(x+14,y+14,'Race' if mode=='race' else 'Capture the flag',(255,255,255))
x0=M+2*Q+G+B; y0=M+3*(Q+T+28)+T; F=f(38,False); y=y0+40
for s,c in (('White arrow: start of the race',(255,255,255)),('Orange and blue points: the two flags',(255,190,110)),('Both maps of a world have the same scale.',(200,206,220))):
    d.text((x0+20,y),s,font=F,fill=c); y+=74
out.save(S+'out/maps.png'); out.resize((w//2,H//2),Image.LANCZOS).save(S+'out/maps-small.jpg',quality=88); print(out.size,W)

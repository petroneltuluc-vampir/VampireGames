# the picture for the user: left and right the same flight in the old and the new version, below the place from above with both ways
import json, math, sys
from PIL import Image, ImageDraw, ImageFont
D='/tmp/claude-0/s/419743353919/scratchpad/n30/send/'
A=Image.open(D+'old.png').convert('RGB'); B=Image.open(D+'new.png').convert('RGB'); N=json.load(open(D+'new.json')); O=json.load(open(D+'old.json')); M=N['M']
W,H=A.size; print(W,H)
f=lambda s,b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
gap=24; w2=W*2+gap; mapH=1060; out=Image.new('RGB',(w2,H+mapH+gap),(14,16,24)); out.paste(A,(0,0)); out.paste(B,(W+gap,0)); d=ImageDraw.Draw(out)
def tag(x,y,t,c):
    F=f(46); l=d.textlength(t,font=F); d.rounded_rectangle((x,y,x+l+44,y+74),18,fill=(10,12,20)); d.text((x+22,y+9),t,font=F,fill=c)
RED=(255,96,84); GREEN=(96,232,140)
tag(W//2-190,H-110,'BEFORE: stuck',RED); tag(W+gap+W//2-150,H-110,'NOW: free',GREEN)
# map: x 215..345, z -70..70 ; shown turned so that the flag is on the left and the wall on the right
G=M['G']; x0,x1,z0,z1=236,322,-34,34; s=min((w2)/(x1-x0),mapH/(z1-z0)); ox=(w2-(x1-x0)*s)/2; oy=H+gap+(mapH-(z1-z0)*s)/2
S2=2; im=Image.new('RGB',(w2*S2//2,mapH*S2//2)); px=im.load(); k=2/S2
def free(x,z):
    x-=150; z+=70; i=int(x); j=int(z); 
    if i<0 or j<0 or i>=230 or j>=140: return -5
    a,b=x-i,z-j; return (G[j][i]*(1-a)+G[j][i+1]*a)*(1-b)+(G[j+1][i]*(1-a)+G[j+1][i+1]*a)*b
for v in range(im.size[1]):
    for u in range(im.size[0]):
        X=(u*k-ox)/s+x0; Z=z1-(v*k-(oy-H-gap))/s; q=free(X,Z)
        if q<0: t=max(0,min(1,-q/6)); c=(int(150-70*t),int(92-46*t),int(70-34*t))
        else: t=min(1,q/3); c=(int(70+30*t),int(52+22*t),int(52+18*t))
        px[u,v]=c
out.paste(im.resize((w2,mapH),Image.BICUBIC),(0,H+gap)); P=lambda x,z:(ox+(x-x0)*s,oy+(z1-z)*s)
def disc(x,z,r,c,o=None,wd=0): a=P(x,z); d.ellipse((a[0]-r*s,a[1]-r*s,a[0]+r*s,a[1]+r*s),fill=c,outline=o,width=wd)
for t in M['T']:
    if x0-6<t[0]<x1+6 and z0-6<t[1]<z1+6: disc(t[0],t[1],t[2],(176,110,84),(224,160,124),5)
disc(265,0,2.4,(70,150,255),(220,236,255),5); F=f(40); a=P(265,0); d.text((a[0],a[1]-86),'Blue flag',font=F,fill=(190,216,255),anchor='mm')
def way(R,c,wd):
    L=[P(303,4)]+[P(q[0],q[1]) for q in R]; d.line(L,fill=c,width=wd,joint='curve'); return L
L=way(N['W'],GREEN,14); a,b=L[-9],L[-1]; an=math.atan2(b[1]-a[1],b[0]-a[0]); d.polygon([(b[0]+math.cos(an)*44,b[1]+math.sin(an)*44)]+[(b[0]+math.cos(an+g)*30,b[1]+math.sin(an+g)*30) for g in (2.2,-2.2)],fill=GREEN)
L=way(O['W'],RED,14); b=L[-1]; 
for g in (.785,-.785): d.line((b[0]-math.cos(g)*30,b[1]-math.sin(g)*30,b[0]+math.cos(g)*30,b[1]+math.sin(g)*30),fill=RED,width=14)
a=P(303,4); d.ellipse((a[0]-15,a[1]-15,a[0]+15,a[1]+15),fill=(255,255,255)); d.text((a[0]-30,a[1]),'Start',font=F,fill=(255,255,255),anchor='rm')
a=P(301,-25); d.text((a[0]-150,a[1]+92),'Rock tower',font=f(36),fill=(255,214,190),anchor='mm'); a=P(317,8); d.text(a,'Rock wall',font=f(36),fill=(255,214,190),anchor='mm')
tag(28,H+gap+24,'The place behind the blue flag from above',(236,238,246))
out.save(D+'stuck-fixed.png'); out.resize((w2//2,out.size[1]//2),Image.LANCZOS).save(D+'stuck-fixed-small.jpg',quality=90); print(out.size)

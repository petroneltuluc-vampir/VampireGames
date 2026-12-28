import numpy as np
from PIL import Image,ImageDraw,ImageFilter
L=lambda p,n=1024:np.asarray(Image.open('gz/'+p).convert('RGB').resize((n,n),Image.LANCZOS),np.float32)/255
lum=lambda a:a@np.array([.3,.55,.15],np.float32); sat=lambda a:a.max(2)-a.min(2)
def poly(ps,s=660): im=Image.new('L',(1024,1024)); d=ImageDraw.Draw(im); [d.polygon([(x*1024/s,y*1024/s) for x,y in p],fill=255) for p in ps]; return np.asarray(im)>0
R=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
out=Image.new('RGBA',(2560,2048),(0,0,0,85))
def put(a,paint,glass,x,y):
    m=Image.fromarray((paint*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.7)); A=np.where(glass,170,np.where(np.asarray(m)>110,255,85)).astype('uint8'); im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).convert('RGBA'); im.putalpha(Image.fromarray(A)); out.paste(im,(x,y))
w=L('hatchback/materials/textures/hatchback.png'); b=L('hatchback_blue/materials/textures/hatchback.png'); p=np.abs(w-b).max(2)>.09
u=np.linspace(0,1,1024)[None,:]*np.ones((1024,1)); g=(~p)&(lum(w)>.12)&(u<.51)&(sat(w)<.12); g|=poly([R(490,440,600,490)],660)&(~p)&(sat(w)<.1)&(u>.74); a=w.copy(); a[g]*=.42; put(a,p,g,0,0)
a=L('pickup/materials/textures/pickup_diffuse.jpg'); l=lum(a); g=(poly([R(180,8,385,92),R(252,331,382,455)])&(l<.33))|(poly([R(388,331,450,410),R(545,331,598,440)])&(l<.45)); a=np.where(poly([R(160,560,200,588)])[...,None],np.array([.86,.86,.86]),a); l=lum(a); p=(l>.42)&(sat(a)<.12)&~g&~poly([R(35,198,660,330),R(600,470,650,540),R(425,540,660,660)]); put(a,p,g,1024,0)
a=L('ambulance/materials/textures/ambulance.png'); a[poly([R(182,442,248,510)])]=[.545]*3; a[poly([R(404,60,444,94)])]=[.42]*3; g=poly([[(177,75),(290,75),(284,182),(177,182)],[(445,493),(490,493),(545,552),(443,556)],R(416,114,463,168)]); a[g]*=.24; p=(lum(a)>.3)&(sat(a)<.1)&~g; a=np.clip(np.where(p[...,None],a*1.25,a),0,1); put(a,p,g,0,1024)
a=L('bus/materials/textures/bus.png'); g=poly([R(0,234,288,305),R(291,232,334,266),R(292,274,346,408),[(336,226),(420,212),(458,320),(352,332)],[(22,435),(80,450),(62,528),(4,514)],R(106,468,470,538)]); a[g]*=.4; p=(lum(a)>.24)&(sat(a)<.08)&~g&(u<.71); a=np.clip(np.where(p[...,None],a*1.45,a),0,1); put(a,p,g,1024,1024)
for k,f in enumerate(['hatchback/materials/textures/wheels3.png','suv/materials/textures/wheels_01.png','pickup/materials/textures/wheels2.jpg']):
    im=Image.open('gz/'+f).convert('RGB').resize((512,512),Image.LANCZOS); bl=im.filter(ImageFilter.GaussianBlur(6)); m=Image.new('L',(512,512)); d=ImageDraw.Draw(m); C=[(128,128),(384,124),(380,380)] if k==0 else [(127,128),(384,126),(385,380)]
    for x,y in C: d.ellipse((x-126,y-126,x+126,y+126),fill=255); d.ellipse((x-93,y-93,x+93,y+93),fill=0); d.ellipse((x-17,y-17,x+17,y+17),fill=255)
    im=Image.composite(bl,im,m.filter(ImageFilter.GaussianBlur(1.5))).convert('RGBA'); im.putalpha(85); out.paste(im,(2048,k*512))
out.save('cars.webp',quality=82,alpha_quality=100,method=5,exact=True); out.convert('RGB').resize((1280,1024)).save('cs1.png'); out.getchannel('A').resize((640,512)).save('cs2.png')
import os; print(os.path.getsize('cars.webp'))

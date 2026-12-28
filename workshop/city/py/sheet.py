import json,sys,os
from PIL import Image
K='dark dark2 broken lit board wall'.split(); N=[f'w{i}{k}' for i in range(4) for k in K]+'shop shopB shopC shopD shoplit shutter shutterB shutterC door glass glasslit glassbroken asphalt asphalt2 walk grass cobble roof dirt stone wood'.split()
def mend(im,k): # the corners where two bars met came out black
    n=im.size[0]; X=lambda x:int(round(x/3*n)); Y=lambda z:int(round((1-z/3.2)*n))
    def cp(x0,x1,z0,z1,dx): b=im.crop((X(x0+dx),Y(z1),X(x0+dx)+X(x1)-X(x0),Y(z0))); im.paste(b,(X(x0),Y(z1)))
    if k=='door': cp(.66,.9,2.74,2.96,.26); cp(2.1,2.34,2.74,2.96,-.26)
    elif k[0]=='w' and k[1:2].isdigit() and k[2:]!='wall':
        x0,x1,z0,z1=[(.86,2.14,.72,2.62),(.8,2.2,.62,2.6),(.92,2.08,.66,2.6),(.45,2.55,.75,2.55)][int(k[1])]; w=.062; e=.004
        for z in ((z0-e,z0+w),(z1-w,z1+e)): cp(x0-e,x0+w,*z,.07); cp(x1-w,x1+e,*z,-.07)
    return im
A=Image.new('RGB',(8*512,6*512)); B=Image.new('RGB',(8*256,6*256)); miss=[]
for i,k in enumerate(N):
    if not os.path.exists(f'cells/{k}_x.png'): miss.append(k); continue
    p=(i%8,i//8); A.paste(mend(Image.open(f'cells/{k}.png').convert('RGB').resize((512,512),Image.LANCZOS),k),(p[0]*512,p[1]*512)); B.paste(mend(Image.open(f'cells/{k}_x.png').convert('RGB').resize((256,256),Image.LANCZOS),k),(p[0]*256,p[1]*256))
A.save('atlas.webp',quality=76,method=5); B.save('aux.webp',quality=84,method=5); json.dump(N,open('cells.json','w')); A.resize((2048,1536)).save('atlas_s.png'); print('missing',miss,os.path.getsize('atlas.webp'),os.path.getsize('aux.webp'))

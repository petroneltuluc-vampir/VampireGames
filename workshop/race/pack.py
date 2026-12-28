import sys,os; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/race/chars')
from PIL import Image, ImageFilter, ImageEnhance
from pam import load
R='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/race/'; O='/home/user/wizard-repo/racing/'
IDS='vlad nocta krix vespira volt nyx ssar zsira gogmog idada ramor capra'.split(); CARS='bike insect egg surf trex cube bat squid saucer skull'.split()
F=Image.new('RGBA',(160*12,160)); BOX={'vlad':(.20,.03,.86),'nocta':(.14,.03,.80),'krix':(.10,.07,.86),'vespira':(.17,.20,.86),'volt':(.23,.08,.77),'nyx':(.17,.02,.80),'ssar':(.22,.12,.82),'zsira':(.13,.13,.91),'gogmog':(.02,.02,.98),'idada':(.02,.05,.98),'ramor':(.07,.04,.93),'capra':(.08,.06,.92)}
for i,n in enumerate(IDS):
    p=R+'chars/final/'+n+'.pam'
    if not os.path.exists(p): print('missing',n); continue
    im=load(p); im.save(O+n+'.webp',quality=88,method=6,alpha_quality=90); x0,y0,x1=BOX[n]; w=(x1-x0)*im.width; f=im.crop((int(x0*im.width),int(y0*im.height),int(x0*im.width+w),int(y0*im.height+w))).resize((160,160),Image.LANCZOS); F.paste(f,(i*160,0))
F.save(O+'faces.webp',quality=86,method=6)
C=Image.open(R+'view/cars.png').convert('RGBA')
for i,n in enumerate(CARS):
    im=C.crop((i%5*900,i//5*640,i%5*900+900,i//5*640+640)); b=im.getbbox(); im=im.crop(b); W=Image.new('RGBA',(800,563)); k=min(784/im.width,548/im.height,1.35); 
    if n in('egg','cube'): k*=.86
    im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS); W.paste(im,((800-im.width)//2,(563-im.height)//2)); W.save(O+'car-'+n+'.webp',quality=86,method=6)
b=Image.open(R+'view/bg.png').convert('RGB'); b=b.filter(ImageFilter.GaussianBlur(2.2)); b=ImageEnhance.Brightness(b).enhance(.72); b.save(O+'bg.webp',quality=78,method=6)
print(sum(os.path.getsize(O+f) for f in os.listdir(O))//1024,'KB',{f:os.path.getsize(O+f)//1024 for f in os.listdir(O)})

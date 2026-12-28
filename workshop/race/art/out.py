from PIL import Image, ImageDraw
import os
R='/home/user/wizard-repo/'
Image.open('hero.png').convert('RGB').save(R+'racing/hero.webp',quality=82,method=6); Image.open('cards-hero.png').convert('RGB').save(R+'cards-hero.webp',quality=84,method=6)
for n in('cards','flight'):
    im=Image.open(f'icon-{n}.png').convert('RGB')
    for s in(192,512): im.resize((s,s),Image.LANCZOS).save(R+f'icon-{n}-{s}.png',optimize=True)
for fl,ic in(('cards','cards'),('hungry','vampire'),('racing','flight')):
    im=Image.open(R+f'icon-{ic}-512.png').convert('RGB'); m=Image.new('L',(2048,2048)); ImageDraw.Draw(m).rounded_rectangle((60,60,1988,1988),440,fill=255); im=im.convert('RGBA'); im.putalpha(m.resize((512,512),Image.LANCZOS))
    for d,s in(('mdpi',48),('hdpi',72),('xhdpi',96),('xxhdpi',144),('xxxhdpi',192)):
        p=R+f'android/app/src/{fl}/res/mipmap-{d}/'; os.makedirs(p,exist_ok=True); im.resize((s,s),Image.LANCZOS).save(p+'ic_launcher.png')
W=Image.new('RGB',(1600,960)); W.paste(Image.open('hero.png').convert('RGB').resize((800,450)),(0,0)); W.paste(Image.open('cards-hero.png').convert('RGB').resize((800,450)),(800,0)); W.paste(Image.open('icon-cards.png').convert('RGB'),(0,450)); W.paste(Image.open('icon-flight.png').convert('RGB'),(520,450)); W.save('all.png')

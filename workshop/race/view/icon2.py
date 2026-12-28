from icon import *; import glob
R='/home/user/wizard-repo/'; m=make("ico1.png",1.35,-4,84); m.save('icon1024.png')
for n in (192,512): m.resize((n,n),Image.LANCZOS).save(R+f'icon-flight-{n}.png',optimize=True)
for f in glob.glob(R+'android/app/src/racing/res/mipmap-*/ic_launcher.png'):
    o=Image.open(f).convert('RGBA'); s=o.size; i=m.resize(s,Image.LANCZOS).convert('RGBA'); i.putalpha(o.getchannel('A')); i.save(f,optimize=True)
o=Image.new('RGB',(1000,512),'#334'); o.paste(m.resize((512,512),Image.LANCZOS),(0,0)); i=Image.open(R+'android/app/src/racing/res/mipmap-xxxhdpi/ic_launcher.png'); o.paste(i,(530,20),i); i=Image.open(R+'android/app/src/racing/res/mipmap-hdpi/ic_launcher.png'); o.paste(i,(760,20),i)
c=Image.open(R+'icon-flight-512.png').convert('RGBA'); c.thumbnail((300,280)); o.paste(c,(540,232),c); o.save('ic.png')

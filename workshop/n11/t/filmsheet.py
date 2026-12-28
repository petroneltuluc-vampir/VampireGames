import sys,glob
from PIL import Image
rows=[]
for n in sys.argv[2:]:
    f=[Image.open(f'{n}-{i}.jpg') for i in range(12) if glob.glob(f'{n}-{i}.jpg')]; rows+=[f[:4],f[4:8],f[8:12]]
im=Image.new('RGB',(4*483,len(rows)*273),'#fff')
for y,r in enumerate(rows):
    for x,i in enumerate(r): im.paste(i,(x*483,y*273))
im.save(sys.argv[1],quality=88)

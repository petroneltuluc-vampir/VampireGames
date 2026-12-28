# only the close pictures, two rows of eight, large: strip2.py out.jpg name [name...]
import sys
from PIL import Image
rows=[]
for n in sys.argv[2:]:
    for l in open(n+'.txt').read().split('\n')[1:]: r=[Image.open(f) for f in l.split()]; rows+=[r[:8],r[8:16]]
w,h=rows[0][0].size; im=Image.new('RGB',(8*(w+3),len(rows)*(h+3)),'#fff')
for y,r in enumerate(rows):
    for x,i in enumerate(r): im.paste(i,(x*(w+3),y*(h+3)))
im=im.resize((im.width*4//5,im.height*4//5),Image.LANCZOS); im.save(sys.argv[1],quality=88); print(im.size)

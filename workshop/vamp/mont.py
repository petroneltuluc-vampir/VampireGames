import sys,os
from PIL import Image
L=sys.argv[2].split(','); w,h,c=map(int,sys.argv[3].split(',')); W=Image.new('RGB',(w*c,h*-(-len(L)//c)))
for k,n in enumerate(L):
    f=f'w_{w}_{n}.png'
    if os.path.exists(f): W.paste(Image.open(f).resize((w,h)),(w*(k%c),h*(k//c)))
W.save(sys.argv[1])

# sheet.py out.jpg cols width pictures... : test pictures side by side
import sys; from PIL import Image
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=[Image.open(f).convert('RGB') for f in sys.argv[4:]]; L=[i.resize((w,round(i.height*w/i.width)),Image.LANCZOS) for i in L]; h=max(i.height for i in L); r=(len(L)+c-1)//c; im=Image.new('RGB',(c*w,r*h))
for n,i in enumerate(L): im.paste(i,(n%c*w,n//c*h))
im.save(o,quality=92); print(im.size)

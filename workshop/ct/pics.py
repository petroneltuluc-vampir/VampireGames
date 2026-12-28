# pics.py out.jpg columns width file ...
import sys; from PIL import Image
o,c,w,*F=sys.argv[1:]; c=int(c); w=int(w); I=[Image.open(f).convert('RGB') for f in F]; I=[i.resize((w,round(i.height*w/i.width)),Image.LANCZOS) if i.width!=w else i for i in I]; h=max(i.height for i in I); r=(len(I)+c-1)//c; s=Image.new('RGB',(c*w,r*h))
for k,i in enumerate(I): s.paste(i,(k%c*w,k//c*h))
s.save(o,quality=90); print(s.size)

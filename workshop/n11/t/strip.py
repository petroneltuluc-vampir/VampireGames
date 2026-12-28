import sys
from PIL import Image
out=sys.argv[1]; rows=[]
for n in sys.argv[2:]:
    for l in open(n+'.txt').read().split('\n'): rows.append([Image.open(f) for f in l.split()])
W=max(len(r) for r in rows); w,h=rows[0][0].size; k=float(200/w); w2,h2=int(w*k),int(h*k); im=Image.new('RGB',(W*(w2+3),len(rows)*(h2+4)),'#fff')
for y,r in enumerate(rows):
    for x,i in enumerate(r): im.paste(i.resize((w2,h2),Image.LANCZOS),(x*(w2+3),y*(h2+4)))
im.save(out,quality=88); print(im.size)

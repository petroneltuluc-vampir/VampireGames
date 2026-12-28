import sys; from PIL import Image
o=sys.argv[1]; c=int(sys.argv[2]); l=[Image.open(f).convert('RGB') for f in sys.argv[3:]]; w,h=l[0].size; r=(len(l)+c-1)//c; im=Image.new('RGB',(w*c,h*r))
for i,q in enumerate(l): im.paste(q.resize((w,h)),(i%c*w,i//c*h))
im.save(o,quality=88); print(im.size)

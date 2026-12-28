# join.py out.png a.jpg b.jpg ... : pictures side by side (rows of N with -n)
import sys; from PIL import Image
a=sys.argv[1:]; out=a.pop(0); n=99
if a[0].startswith('-n'): n=int(a.pop(0)[2:])
I=[Image.open(x).convert('RGB') for x in a]; w,h=I[0].size; R=(len(I)+n-1)//n if n<99 else 1; n=min(n,len(I)); o=Image.new('RGB',(n*w,R*h))
for i,x in enumerate(I): o.paste(x.resize((w,h)) if x.size!=(w,h) else x,(i%n*w,i//n*h))
o.save(out); print(o.size)

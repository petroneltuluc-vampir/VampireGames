import sys,glob
from PIL import Image
pre,out,cols=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 4
f=sorted(glob.glob(pre+'[0-9][0-9].jpg')); im=[Image.open(x) for x in f]; w,h=im[0].size; rows=-(-len(im)//cols); o=Image.new('RGB',(w*cols,h*rows))
for i,x in enumerate(im): o.paste(x,(i%cols*w,i//cols*h))
k=min(1,2000/o.width); o=o.resize((int(o.width*k),int(o.height*k)),Image.LANCZOS); o.save(out,quality=90); print(o.size)

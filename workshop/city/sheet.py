import sys
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
out,cols,sz=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sys.argv[4:]
W=Image.new('RGB',(cols*sz,((len(fs)+cols-1)//cols)*(sz+14)),'white'); d=ImageDraw.Draw(W)
for i,f in enumerate(fs):
    try:
        a=Image.open(f); s=a.size; a.draft('RGB',(sz*2,sz*2)); a=a.convert('RGB'); a.thumbnail((sz,sz)); x,y=i%cols*sz,i//cols*(sz+14); W.paste(a,(x,y+14)); d.text((x+2,y+1),f'{i} '+'/'.join(f.split('/')[-2:])[-int(sz/6.5):]+f' {s[0]}x{s[1]}'[:12],fill='black')
    except Exception as e: print(f,e)
W.save(out)

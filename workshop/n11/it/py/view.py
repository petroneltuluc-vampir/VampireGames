# a sheet of finished things on the colour of the card: view.py out.jpg size name name ...
import sys; from PIL import Image,ImageDraw; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n11/it/out/'; o,n,N=sys.argv[1],int(sys.argv[2]),sys.argv[3:]; st=[q for q in N if q in('-r','-c')]; N=[q for q in N if q[0]!='-']; st=st or ['-r','-c']; W=max(1,min(len(N),1900//(n+8))); R=(len(N)+W-1)//W; im=Image.new('RGB',(W*(n+8),R*len(st)*(n+22)),'#1c1018'); d=ImageDraw.Draw(im)
for i,q in enumerate(N):
    for j,k in enumerate(st):
        try: p=Image.open(f'{S}{q}.{k[1]}.webp').convert('RGBA').resize((n,n),Image.LANCZOS)
        except FileNotFoundError: continue
        x,y=i%W*(n+8)+4,(i//W*len(st)+j)*(n+22)+2; im.paste(p,(x,y),p); d.text((x+4,y+n+4),q,fill='#e8d8c0')
im.save(o,quality=90); print(im.size)

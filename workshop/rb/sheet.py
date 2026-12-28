from PIL import Image,ImageDraw
L=[l.strip() for l in open('../png.txt')]
W=150;H=250;n=14
im=Image.new('RGB',(W*n,H*((len(L)+n-1)//n)),'#777'); d=ImageDraw.Draw(im)
for i,p in enumerate(L):
    a=Image.open(p).convert('RGBA'); a.thumbnail((W,H-14)); im.paste(a,((i%n)*W,(i//n)*H+13),a); d.text(((i%n)*W+3,(i//n)*H),p.split('/')[-1][:-4],fill='yellow')
im.save('../sheet.png'); print(im.size)

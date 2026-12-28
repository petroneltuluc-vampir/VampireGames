# pictures for the user: sheet.py OUT.jpg cols size who who ...
import sys; from PIL import Image, ImageDraw, ImageFont
B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/final/'; out,cols,w,*L=sys.argv[1:]; cols=int(cols); w=int(w); h=w*5//4
NAME=dict(vlad='Vlad',nocta='Nocta',krix='Krix',vespira='Vespira',volt='Volt',nyx='Nyx',ssar='Ssar',zsira='Zsira',gogmog='Gog and Mog',idada='Ida and Ada',falx='Falx',marea='Marea',rigel='Rigel',vega='Vega')
import glob; F=[f for f in glob.glob('/usr/share/fonts/truetype/**/*Bold*.ttf',recursive=True)]; f=ImageFont.truetype(sorted(F,key=lambda x:('DejaVuSans-Bold' not in x,x))[0],w//17) if F else ImageFont.load_default()
g=max(6,w//60); rows=-(-len(L)//cols); O=Image.new('RGB',(cols*(w+g)-g,rows*(h+g)-g),(14,12,24))
for i,n in enumerate(L):
    a=Image.open(B+n+'.png').convert('RGBA').resize((w,h),Image.LANCZOS); bg=Image.new('RGBA',(w,h)); 
    for y in range(h): bg.paste((int(62-26*y/h),int(48-20*y/h),int(86-26*y/h),255),(0,y,w,y+1))
    bg.alpha_composite(a); d=ImageDraw.Draw(bg); d.text((w*.045,h*.925),NAME[n],font=f,fill=(255,255,255,255),stroke_width=max(1,w//160),stroke_fill=(20,14,40,255)); O.paste(bg.convert('RGB'),((i%cols)*(w+g),(i//cols)*(h+g)))
O.save(out,quality=90); print(out,O.size)

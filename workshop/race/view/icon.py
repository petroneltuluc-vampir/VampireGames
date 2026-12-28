import sys
from PIL import Image, ImageFilter, ImageEnhance
R='/home/user/wizard-repo/'
def make(bg,scale=1.16,dx=0,top=150):
    b=Image.open(bg).convert('RGB').resize((1024,1024),Image.LANCZOS); b=ImageEnhance.Color(b).enhance(1.25).convert('RGBA')
    v=Image.open('/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/final/volt.png').convert('RGBA'); w=int(960*scale); v=v.resize((w,int(1200*scale)),Image.LANCZOS)
    x=(1024-w)//2+dx; y=top-int(165*scale); L=Image.new('RGBA',(1024,1024)); L.paste(v,(x,y),v)
    a=L.getchannel('A'); g=Image.new('RGBA',(1024,1024),(30,14,20,255)); g.putalpha(a.filter(ImageFilter.GaussianBlur(26)).point(lambda p:int(p*.55))); b.alpha_composite(g); b.alpha_composite(L); return b.convert('RGB')
if __name__=='__main__':
    o=Image.new('RGB',(1600,400))
    for i in range(4): o.paste(make(f'ico{i}.png').resize((400,400),Image.LANCZOS),(i*400,0))
    o.save('ic.png')

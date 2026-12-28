import sys; from PIL import Image
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/hv/'; n=sys.argv[1].split(','); o=Image.new('RGB',(len(n)*400,440),(74,34,40))
for i,k in enumerate(n):
    im=Image.open(S+'h%s.png'%k).convert('RGBA'); b=Image.new('RGBA',im.size,(74,34,40,255)); b.alpha_composite(im); o.paste(b.convert('RGB').crop((100,20,500,460)),(i*400,0))
o.save(S+'z1.png')

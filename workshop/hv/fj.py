from PIL import Image; import os
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/hv/'; N=['me','ilka','emil','ada','mira','nero','vesper','grigore','varga','drac','eye','radio']; o=Image.new('RGB',(4*448,3*448),(46,40,56))
for i,n in enumerate(N):
    f=S+'w/tmp/f/%s.png'%n
    if os.path.exists(f): im=Image.open(f).convert('RGBA'); o.paste(im,(i%4*448,i//4*448),im)
o.save(S+'z1.png')

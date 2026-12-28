import sys,glob; from PIL import Image,ImageDraw
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ho/'; out=sys.argv[1]; names=sys.argv[2:]; c=3; w=640; h=320; r=(len(names)+c-1)//c; im=Image.new('RGB',(w*c,(h+4)*r)); d=ImageDraw.Draw(im)
for i,n in enumerate(names): a=Image.open(S+f'tex/{n}.png').resize((w,h),Image.LANCZOS); im.paste(a,((i%c)*w,(i//c)*(h+4))); d.text(((i%c)*w+6,(i//c)*(h+4)+4),n,fill=(255,255,0))
im.save(S+'s/'+out)

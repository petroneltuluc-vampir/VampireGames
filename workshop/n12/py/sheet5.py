import sys; from PIL import Image
O='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n11/it/out/'; out,cols,sz=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); N=sys.argv[4:]; r=(len(N)+cols-1)//cols; W=Image.new('RGB',(cols*sz*2,r*sz),'#241a2c')
for i,n in enumerate(N):
    for j,k in enumerate('rc'): im=Image.open(O+n+'.'+k+'.webp').convert('RGBA').resize((sz-4,sz-4),Image.LANCZOS); W.paste(im,((i%cols)*sz*2+j*sz,i//cols*sz),im)
W.save(out,quality=90)

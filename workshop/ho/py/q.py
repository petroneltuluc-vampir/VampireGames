import sys; from PIL import Image; from glob import glob
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/hv/w/out/'
L=[]
for n in('nero','vesper','grigore','varga','drac','me'):
    for k in 'ck': L.append(Image.open(S+f'{n}-{k}.png')); 
print([ (i.size,i.mode) for i in L[:4]])
im=Image.new('RGB',(6*320,640),(90,40,40))
for i,a in enumerate(L): a=a.convert('RGBA').resize((320,int(320*a.height/a.width))).crop((0,0,320,320)); im.paste(a,((i//2)*320,(i%2)*320),a)
im.save(sys.argv[1])

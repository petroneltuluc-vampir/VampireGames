import sys; sys.path.insert(0,'..'); from pam import load; from PIL import Image
L=[load(f+'.pam') for f in sys.argv[2:]]; w,h=L[0].size; W=Image.new('RGB',(w*len(L),h),'#5b6c86')
for i,m in enumerate(L): W.paste(m,(i*w,0),m)
W.save(sys.argv[1])

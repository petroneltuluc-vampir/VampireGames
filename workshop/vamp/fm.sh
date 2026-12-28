../city/venv/bin/python -I -c "
import sys; from PIL import Image
L=[Image.open(f) for f in sys.argv[1:]]; w,h=L[0].size; c=3 if w>h else 6; r=-(-len(L)//c); s=min(1,1950/(w*c)); W=Image.new('RGB',(int(w*s)*c,int(h*s)*r))
for i,a in enumerate(L): W.paste(a.resize((int(w*s),int(h*s))),(i%c*int(w*s),i//c*int(h*s)))
W.save('$PWD/w.png')" "$@"

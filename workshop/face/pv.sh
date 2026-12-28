timeout 110 ../city/venv/bin/python -I por7.py ${1:-480} ${2:-20} $PWD/p1.png ${3:-.4} 2>&1 | grep -E "^locks|Error|line [0-9]+,"
python3 -I -c "
from PIL import Image; im=Image.open('$PWD/p1.png'); b=Image.new('RGBA',im.size,(120,40,35,255)); b.alpha_composite(im); n=im.width; b.crop((int(n*.2),int(n*.04),int(n*.8),int(n*.74))).resize((857,1000),3).save('$PWD/p2.png')"

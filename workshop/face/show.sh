cd /tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/face
timeout ${4:-68} ../city/venv/bin/python -I por.py $1 $2 $PWD/p1.png $3 2>&1 | grep -E "^hair g|^beard g|Error|line [0-9]"
python3 -I -c "
from PIL import Image; im=Image.open('$PWD/p1.png'); b=Image.new('RGBA',im.size,(120,40,35,255)); b.alpha_composite(im); n=im.width; b.crop((int(n*.1),int(n*.12),int(n*.85),int(n*.87))).resize((1000,1000),3).save('$PWD/p2.png')"

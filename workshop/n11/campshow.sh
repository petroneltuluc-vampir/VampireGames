#!/bin/bash
# campshow.sh: paint, pack, photograph the shelter in both styles -> n11/t/camp-new.jpg
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; export NODE_PATH=$(npm root -g)
(cd $S/n11/py && ../../bl/venv/bin/python packk.py camp 1536 /home/user/wizard-repo/vampire-camp) || exit 1
cd $S/n11/t; node camp2.js ${1:-8768} real cn-r & node camp2.js ${1:-8768} comic cn-c & wait
$S/bl/venv/bin/python - <<'P'
from PIL import Image
o=Image.new('RGB',(620*3,460*4))
for a,q in enumerate('rc'):
    for i in range(6): o.paste(Image.open(f'cn-{q}-{i}.png').convert('RGB'),(i%3*620,(a*2+i//3)*460))
o.save('camp-new.jpg',quality=88)
P

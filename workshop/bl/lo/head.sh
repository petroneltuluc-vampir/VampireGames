#!/bin/bash
# head.sh out.png "who who" size : heads from the front, the side and from behind, close
B=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $B/bl/lo; ../venv/bin/python packlo.py /home/user/wizard-repo/racing/riders.js | tail -1; cd $B/race/view
L=$(python3 -c "
import json; V=dict(f=[.55,1.75,1.75],s=[2.0,1.55,.25],b=[-.9,1.9,-1.75]); print(json.dumps([dict(car='bike',who=w,c=V[v],l=[0,1.26,.02],f=30) for w in '$2'.split() for v in '${4:-f s b}'.split()]))"); NC=$(echo ${4:-f s b} | wc -w); timeout 100 node shot.js $1 "$L" $3 $3 ${5:-$NC} | cut -c1-300
../../city/venv/bin/python -c "
from PIL import Image
a=Image.open('$1').convert('RGBA'); b=Image.new('RGBA',a.size,(120,140,170,255)); b.alpha_composite(a); b.convert('RGB').save('$1')"

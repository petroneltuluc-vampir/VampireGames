#!/bin/bash
# look.sh out.png "who who" view cols : pack the busts and show them on the bike
B=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $B/bl/lo; ../venv/bin/python packlo.py /home/user/wizard-repo/racing/riders.js; cd $B/race/view
L=$(python3 -c "
import json,sys; print(json.dumps([dict(car='${5:-bike}',who=w,v=v) for w in '$2'.split() for v in '$3'.split()]))"); timeout 100 node shot.js $1 "$L" ${6:-460} ${6:-460} $4 | cut -c1-600
../../city/venv/bin/python -c "
from PIL import Image
a=Image.open('$1').convert('RGBA'); b=Image.new('RGBA',a.size,(120,140,170,255)); b.alpha_composite(a); b.convert('RGB').save('$1')"

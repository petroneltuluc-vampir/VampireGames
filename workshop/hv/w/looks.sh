#!/bin/bash
# looks.sh who.. : body + face pictures of light copies, two at a time -> tmp/look-<who>.png
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/hv/w/py; export S
one(){ w=$1; VT=$w-a $S/bl/venv/bin/python viewlow.py $w > ../tmp/v1-$w.log 2>&1; VT=$w-b $S/bl/venv/bin/python viewlow.py $w face > ../tmp/v2-$w.log 2>&1; $S/bl/venv/bin/python -I -c "
from PIL import Image
a=Image.open('$S/hv/w/tmp/vl$w-a.png'); b=Image.open('$S/hv/w/tmp/vl$w-b.png'); o=Image.new('RGB',(max(a.width,b.width),a.height+b.height)); o.paste(a,(0,0)); o.paste(b,(0,a.height)); o.save('$S/hv/w/tmp/look-$w.png')" && echo $w $(grep "missed" ../tmp/low-$w.log | cut -c1-80); }
export -f one; printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'one {}'

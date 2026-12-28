#!/bin/bash
# look.sh who : waits for the painter, then body + face pictures in tmp/look-<who>.png
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/hv/w/py; w=$1
while pgrep -f "lowp.py $w " > /dev/null; do sleep 2; done
grep -q " done$" ../tmp/low-$w.log || { tail -5 ../tmp/low-$w.log | cut -c1-300; exit 1; }
$S/bl/venv/bin/python viewlow.py $w > ../tmp/v1.log 2>&1; cp ../tmp/vl.png ../tmp/vl1.png; $S/bl/venv/bin/python viewlow.py $w face > ../tmp/v2.log 2>&1
$S/bl/venv/bin/python -I -c "
from PIL import Image
a=Image.open('$S/hv/w/tmp/vl1.png'); b=Image.open('$S/hv/w/tmp/vl.png'); o=Image.new('RGB',(max(a.width,b.width),a.height+b.height)); o.paste(a,(0,0)); o.paste(b,(0,a.height)); o.save('$S/hv/w/tmp/look-$w.png')"; grep "missed\|unfolded\|triangles" ../tmp/low-$w.log | cut -c1-120

#!/bin/bash
# a quick picture of one figure with two processors: one.sh out.png W SPP who [zoom] (ENV from outside)
cd "$(dirname "$0")/py"; o=$PWD/../$1; w=$4; TH=${TH:-2} timeout ${T:-110} ../venv/bin/python $w.py $o.tmp.png $2 $3 .5 $5 2>&1 | grep -E "rror:|rror |line [0-9]|no material" | grep -v CUEW | tail -4; ../venv/bin/python -c "
import sys; from PIL import Image
m=Image.open('$o.tmp.png').convert('RGBA'); g=Image.new('RGBA',m.size,'#241a30'); g.alpha_composite(m); g.convert('RGB').save('$o'); print(m.size)"; rm -f $o.tmp.png

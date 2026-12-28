#!/bin/bash
# look.sh name cell width samples view.. : sculpt and show, two pictures at a time, joined in tmp/<name>.png
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; B=$S/hv/m; n=$1; c=$2; w=$3; s=$4; shift 4
cd $B/cc; if [ "$c" != 0 ]; then [ $n -nt $n.cpp ] && [ $n -nt kit.h ] || g++ -O3 -march=native -ffast-math -std=c++20 -w -pthread $n.cpp -o $n || exit 1; ./$n $c $n 2>/dev/null; fi
cd $B/py; i=0; for v in "$@"; do TH=2 timeout 280 ../../../bl/venv/bin/python one.py $n $B/tmp/_$n-$v.png $w $s $v -bg 2>&1 | grep -E "rror|line [0-9]|no mat" | grep -v CUEW | tail -4 & i=$((i+1)); [ $((i%2)) = 0 ] && wait; done; wait
../../../bl/venv/bin/python -I - $B/tmp/$n.png $(for v in "$@"; do echo $B/tmp/_$n-$v.png; done) <<'PY'
import sys; from PIL import Image
L=[Image.open(f).convert('RGB') for f in sys.argv[2:]]; c=min(2,len(L)); w,h=L[0].size; r=(len(L)+c-1)//c; o=Image.new('RGB',(w*c,h*r))
for i,m in enumerate(L): o.paste(m,(i%c*w,i//c*h))
o.save(sys.argv[1])
PY

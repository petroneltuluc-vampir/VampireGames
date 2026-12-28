#!/bin/bash
# look.sh name cell width samples view... : sculpt and show, two pictures at a time
B=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh; n=$1; c=$2; w=$3; s=$4; shift 4
cd $B/cc; if [ "$c" != 0 ] && [ -f $n.cpp ]; then [ $n -nt $n.cpp ] && [ $n -nt kit.h ] || g++ -O3 -march=native -ffast-math -std=c++20 -w -pthread $n.cpp -o $n || exit 1; if [ -n "$GRPS" ]; then for g in $GRPS; do ./$n $c $n$g g=$g 2>/dev/null; done; else ./$n $c 2>/dev/null; fi; fi
cd $B/py; i=0; for v in "$@"; do TH=2 timeout 280 ../../bl/venv/bin/python one.py $n $B/out/_$n-$v.png $w $s $v -bg 2>&1 | grep -E "render [0-9]|rror|line [0-9]|no mat" | grep -v CUEW | tail -4 & i=$((i+1)); [ $((i%2)) = 0 ] && wait; done; wait

#!/bin/bash
# final.sh cell width samples name... : the big transparent pictures for the menu, one after the other
B=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh; c=$1; w=$2; s=$3; shift 3; mkdir -p $B/out/fin
for n in "$@"; do cd $B/cc; if [ -f $n.cpp ]; then [ $n -nt $n.cpp ] && [ $n -nt kit.h ] || g++ -O3 -march=native -ffast-math -std=c++20 -w -pthread $n.cpp -o $n || continue; mkdir -p $B/out/fin/$n; if grep -q "^GROUPS=" $B/py/v_$n.py; then for g in 0 1; do ./$n $c fin/$n/$n$g g=$g 2>/dev/null; done; else ./$n $c fin/$n/$n 2>/dev/null; fi; fi
 cd $B/py; ls $B/out/art-* $B/out/board* $B/out/pano* $B/out/silver.npy > /dev/null; for f in $B/out/board*.npz; do [ -d $B/out/fin/$n ] && [ $n = cube ] && ln -sf $f $B/out/fin/$n/; done; ln -sf $B/out/art-surf.png $B/out/fin/$n/ 2>/dev/null
 [ -f $B/cc/$n.cpp ] && D=$B/out/fin/$n/ || D=$B/out/; CCDIR=$D TH=${TH:-3} timeout 1500 ../../bl/venv/bin/python one.py $n $B/out/fin/$n.png $w $s main 2>&1 | grep -E "render [0-9]|rror|line [0-9]|no mat|aspect" | grep -v CUEW | tail -4; rm -f $B/out/fin/$n/$n*_*.bin; done; echo finished

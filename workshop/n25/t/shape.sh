#!/bin/bash
# shape.sh cell folder name... : the sculpted parts of the vehicles, into veh/out/<folder>/<name>/
B=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh; c=$1; d=$2; shift 2
for n in "$@"; do D=$B/out/$d/$n; mkdir -p $D; cd $B/cc; ./$n $c $d/$n/$n 2>/dev/null; [ $n = cube ] && ln -sf $B/out/board*.npz $D/; ln -sf $B/out/art-surf.png $D/; echo "$n $(ls $D/*.bin 2>/dev/null | wc -l) parts, $(du -shL $D | cut -f1)"; done

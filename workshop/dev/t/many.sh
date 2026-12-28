#!/bin/bash
# many.sh <diff> <seconds> <god> <night index...>: the new version alone, two nights at the same time
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/dev/t; mkdir -p dmg; export NODE_PATH=$(npm root -g) D=$1 T=$2 G=$3; shift 3
one() { local o=dmg/many-$D-$G-$1.txt; MS=${T}000 timeout $((T+45)) node st3.js spared $D $G $1 0 $((60+$1*30)) > $o 2>&1; echo "$D god $G night $1: $(grep '^dmg' $o) deaths $(grep -c '^died' $o) clues $(grep -c 'card: Clue' $o) errors $(grep -c PAGEERR $o) $(grep STUCK $o | cut -c1-50)"; }
export -f one; printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'one {}'

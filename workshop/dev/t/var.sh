#!/bin/bash
# var.sh <diff> <seconds> <god> <night> "<set A>" "<set B>": two sets of values side by side in the new version
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/dev/t; mkdir -p dmg; export NODE_PATH=$(npm root -g)
one() { local o=dmg/var-$1-$2-$4-$6.txt; SET="$5" PORT=8768 MS=${T}000 timeout $((T+45)) node st3.js spared $2 $3 $4 0 $((60+$4*30)) > $o 2>&1; echo "$6 $5 $2 night $4: $(grep '^dmg' $o) deaths $(grep -c '^died' $o) clues $(grep -c 'card: Clue' $o) errors $(grep -c PAGEERR $o)"; }
T=$2; one new $1 $3 $4 "$5" A & one new $1 $3 $4 "$6" B & wait

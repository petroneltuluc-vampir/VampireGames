#!/bin/bash
# dmg.sh <diff> <seconds> <god 0|1> <night index...>: old and new version side by side: damage per minute, hits, lowest life, kills per minute, deaths
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/dev/t; mkdir -p dmg; export NODE_PATH=$(npm root -g); D=$1 T=$2 G=$3; shift 3
one() { local o=dmg/$1-$2-$3.txt; PORT=$4 MS=${T}000 timeout $((T+45)) node $5 spared $2 $G $3 0 $((60+$3*30)) > $o 2>&1; echo "$1 $2 night $3: $(grep '^dmg' $o) deaths $(grep -c '^died' $o) clues $(grep -c 'card: Clue' $o) errors $(grep -c PAGEERR $o)"; }
for n in "$@"; do one old $D $n 8772 st3old.js & one new $D $n 8768 st3.js & wait; done

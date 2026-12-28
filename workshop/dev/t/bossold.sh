#!/bin/bash
# boss.sh <diff> <spared|bitten> <ms> <night index...>: the story steps and bosses of the nights (all tasks count as done), two at the same time
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/dev/t; mkdir -p boss; export NODE_PATH=$(npm root -g) D=$1 K=$2 MS=$3; shift 3
one() { local o=boss/old-$D-$K-$1.txt; PORT=8772 ONE=1 timeout 110 node st3old.js $K $D 0 $1 0 400 > $o 2>&1; echo "$D $K night $1: $(grep -o 'step [0-9]* done after [0-9]* s, energy [0-9]* life [0-9]*' $o | sed 's/ done after / /; s/ s, energy /s e/; s/ life / l/; s/step //' | tr '\n' ' ') | $(grep -c 'hideout:' $o) finished, deaths $(grep -c '^died' $o) $(grep '^died' $o | cut -c9-20 | tr '\n' ',') errors $(grep -c PAGEERR $o) $(grep STUCK $o | cut -c1-80)"; }
export -f one; printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'one {}'

#!/bin/bash
# nights.sh <diff> <spared|bitten> <night index:step:energy...>   plays the story parts of the nights, two at the same time, and prints one line per night
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/dev/t; mkdir -p boss; export NODE_PATH=$(npm root -g) D=$1 K=$2; shift 2
one() { IFS=: read n s e <<< "$1"; local o=boss/$D-$K-$n.txt; ONE=1 timeout 110 node st3.js $K $D 0 $n ${s:-0} ${e:-400} > $o 2>&1; echo "$D $K night $((n+1)): $(grep -o 'step [0-9]* done after [0-9]* s, energy [0-9]* life [0-9]*' $o | sed 's/ done after / /; s/ s, energy /s e/; s/ life / l/; s/step //' | tr '\n' ' ') | $(grep -c 'hideout:' $o) finished, deaths $(grep -c '^died' $o) $(grep '^died' $o | cut -c9-20 | tr '\n' ',') errors $(grep -c PAGEERR $o) $(grep STUCK $o | cut -c1-80)"; }
export -f one; printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'one {}'

#!/bin/bash
# picks.sh n k [n k ...]: takes all clues of these nights, one night after the other
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/n11/t; export NODE_PATH=$(npm root -g); while [ $# -gt 1 ]; do TO=60000 timeout 280 node pick.js $1 $2 390x844 q$1n > q$1n.txt 2>&1; echo "night index $1: $(grep -c '^{"i"' q$1n.txt) clues, $(grep -c ERR q$1n.txt) errors, $(tail -2 q$1n.txt | tr '\n' ' ' | cut -c1-200)"; shift 2; done

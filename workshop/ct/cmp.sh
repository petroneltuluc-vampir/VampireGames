#!/bin/bash
# the layout must stay exactly the same as in 1.105
cd $(dirname $0); export NODE_PATH=$(npm root -g); timeout 100 node js/dice.js 8766 js/new.json > /tmp/dice.txt 2>&1; for w in "b49b99ed6c 1205" "84019f0e1e 93" "234bd3017d 906" "07174e2b48" "f8ab3b6110" "279860f10b" "9b41ef6765"; do grep -q "$w" /tmp/dice.txt || { echo "LAYOUT CHANGED: $w"; cat /tmp/dice.txt | cut -c1-300; exit 1; }; done; echo "layout identical"

#!/bin/bash
# every night of the story on its own (index 0-6 and 8), test player, one after another
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/dev/t; export NODE_PATH=$(npm root -g); for n in ${@:-0 1 2 3 4 5 6 8}; do echo "== night index $n"; ONE=1 MS=${MS:-45000} timeout 100 node st3.js spared normal 1 $n 0 400 2>&1 | grep -v "^intro\|404" | cut -c1-260 | tail -14; done

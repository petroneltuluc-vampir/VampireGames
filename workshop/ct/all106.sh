#!/bin/bash
# everything once: small tests first, then the story player, two at a time
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; export NODE_PATH=$(npm root -g); cd $S/vamp
( sed "s#^#$S/hv/one.sh #" $S/hv/rest.txt; echo "$S/hv/one.sh t12 $S/vamp t12.js"; echo "$S/hv/one.sh offl $S/hv offl.js"; sed "s#^#$S/vamp/q106.sh #" $S/vamp/q105.txt ) > $S/ct/all106.txt
xargs -P 2 -L 1 bash < $S/ct/all106.txt; echo ALL DONE

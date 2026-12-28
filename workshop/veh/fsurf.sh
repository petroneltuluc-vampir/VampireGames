#!/bin/bash
# the menu picture of the surfboard with the artwork upright for the viewer
B=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh; mkdir -p $B/out/fin/surf; cd $B/cc; ./surf .0068 fin/surf/surf 2>/dev/null
ln -sf $B/out/art-surf-menu.png $B/out/fin/surf/art-surf.png; cd $B/py; ARTSURF=art-surf-menu.png CCDIR=$B/out/fin/surf/ TH=4 timeout 1500 ../../bl/venv/bin/python one.py surf $B/out/fin/surf-new.png 1200 48 main 2>&1 | grep -E "render [0-9]|rror|line [0-9]|no mat|aspect" | grep -v CUEW | tail -4; rm -f $B/out/fin/surf/surf*_*.bin; echo finished

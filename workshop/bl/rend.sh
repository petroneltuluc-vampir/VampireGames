#!/bin/bash
# final pictures one after the other from the sculptures that are there: rend.sh who who ... (TH processors, N samples)
B=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl; cd $B/py
for w in "$@"; do t=$(date +%s); TH=${TH:-2} ../venv/bin/python $w.py $B/final/$w-new.png 960 ${N:-72} 1 2>&1 | grep -E "render [0-9]|rror:|line [0-9]" | grep -v CUEW | tail -3; [ -f $B/final/$w-new.png ] && mv $B/final/$w-new.png $B/final/$w.png; echo "$w $(( $(date +%s)-t ))s"; done; echo all done

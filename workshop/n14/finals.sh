#!/bin/bash
# finals.sh who who: sculpt fine, then the picture 960x1200 with 72 samples, two processors
B=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl
for w in "$@"; do cd $B/cc; case $w in falx|marea) ./moon .0100 $w;; *) ./star .0100 $w;; esac 2>&1 | grep -E blocks
t=$(date +%s); cd $B/py; TH=2 ../venv/bin/python $w.py $B/final/$w-new.png 960 72 1 2>&1 | grep -E "render [0-9]|rror:|line [0-9]" | grep -v CUEW | tail -3; [ -f $B/final/$w-new.png ] && mv $B/final/$w-new.png $B/final/$w.png; echo "$w $(( $(date +%s)-t ))s"; done; echo done "$@"

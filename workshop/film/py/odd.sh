#!/bin/bash
# waits for the even pictures, then calculates the odd ones: first where he speaks, then the rest
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/film
while kill -0 10482 2>/dev/null || kill -0 10483 2>/dev/null; do sleep 2; done
P=$S/bl/venv/bin/python
for r in "199 363" "1 199" "363 407"; do set -- $r; nice -n 5 $P py/render.py $S/film/f/z 900 10 $1 $2 4 2 1 >> f/z_1.log 2>&1 & nice -n 5 $P py/render.py $S/film/f/z 900 10 $(($1+2)) $2 4 2 1 >> f/z_3.log 2>&1 & wait; echo "part $r done $(date -u +%H:%M:%S)"; done

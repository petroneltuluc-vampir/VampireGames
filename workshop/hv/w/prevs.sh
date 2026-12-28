#!/bin/bash
# prevs.sh "views" who.. : previews, two at a time -> tmp/p-<who>.png
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/hv/w/py; export S V="$1" W=${W:-400} SP=${SP:-8}; shift
printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'timeout 400 $S/bl/venv/bin/python -u prev.py {} .05 "$V" $W $SP > ../tmp/pv-{}.log 2>&1; tail -1 ../tmp/pv-{}.log | cut -c1-220'

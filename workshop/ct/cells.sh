#!/bin/bash
# cells.sh "a b c" "d e" ... : renders cells, one process per group, two at a time (R = script)
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad
printf '%s\0' "$@" | xargs -0 -P 2 -I{} bash -c "$S/ct/one.sh ${R:-rend.py} {}"

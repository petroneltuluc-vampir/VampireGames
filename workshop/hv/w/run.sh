#!/bin/bash
# run.sh who.. : light copies, two at a time; logs in tmp/low-<who>.log
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/hv/w/py
one(){ timeout 900 $S/bl/venv/bin/python -u lowp.py $1 ${2:-1024} > ../tmp/low-$1.log 2>&1; }
export -f one; export S; printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'one {}'

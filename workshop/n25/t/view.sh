#!/bin/bash
# view.sh folder name width samples out.png "az,el,dist,roll,fov" [threads]
B=/tmp/claude-0/s/419743353919/scratchpad/veh; cd $B/py; CCDIR=$B/out/$1/$2/ TH=${7:-2} timeout 900 ../../bl/venv/bin/python one.py $2 $5 $3 $4 "c$6" 2>&1 | grep -E "render [0-9]|rror|line [0-9]|no mat|aspect" | grep -v CUEW | tail -4

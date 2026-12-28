#!/bin/bash
# faces.sh "who:yaw:rim:rim2[:sister]" .. : portraits, two at a time -> tmp/f/<name>.png/.npz
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/hv/w/py; export S SZ=${SZ:-448} SP=${SP:-40} HQ=${HQ:-.8}
printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'IFS=: read w y r r2 h u s <<< "{}"; n=${s:-$w}; H=$h UP=$u RIM="($r)" RIM2="($r2)" timeout 500 $S/bl/venv/bin/python -u face.py $w ../tmp/f/$n.png $SZ $SP $HQ $y $s > ../tmp/f/$n.log 2>&1; tail -1 ../tmp/f/$n.log | cut -c1-200'

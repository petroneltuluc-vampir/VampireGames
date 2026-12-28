#!/bin/bash
# low.sh name fine coarse size : the light copy of a machine with its texture
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; B=$S/hv/m; n=$1; cd $B/cc
[ $n -nt $n.cpp ] && [ $n -nt kit.h ] || g++ -O3 -march=native -ffast-math -std=c++20 -w -pthread $n.cpp -o $n || exit 1
for g in $(cd $B/py; python3 -c "
import re; s=open('v_$n.py').read(); m=re.search(r'groups=\[([^\]]*)\]',s); print(' '.join(x.strip().strip('\"').strip(\"'\") for x in m.group(1).split(',')))"); do ./$n $2 ${n}h$g msk g=$g; ./$n $3 ${n}u$g uni g=$g; done 2>&1 | grep -i "grid\|error" | cut -c1-120
cd $B/py; TH=${TH:-3} ../../../bl/venv/bin/python low.py $n ${4:-1024} 2>&1 | grep -v "^Info\|CUEW\|^$\|use_nodes\|Deprec"

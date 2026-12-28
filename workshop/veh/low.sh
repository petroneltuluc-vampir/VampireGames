#!/bin/bash
# low.sh name fine coarse : the light copy with its texture
B=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh; n=$1; cd $B/cc
G=$(cd $B/py; ../../bl/venv/bin/python -c "
import re,sys; s=open('v_$n.py').read(); m=re.search(r'groups=\[([^\]]*)\]',s); print(' '.join(x.strip().strip('\"').strip(\"'\") or '-' for x in m.group(1).split(',')) if m else '-')")
for g in $G; do [ "$g" = - ] && { ./$n $2 ${n}h msk; ./$n $3 ${n}u uni; } || { ./$n $2 ${n}h$g msk g=$g; ./$n $3 ${n}u$g uni g=$g; }; done 2>&1 | grep grid
cd $B/py; TH=${TH:-4} ../../bl/venv/bin/python low.py $n ${4:-1024} 2>&1 | grep -v "^Info\|CUEW\|^$\|use_nodes"

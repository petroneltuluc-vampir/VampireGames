#!/bin/bash
# only the second half: thin out, unfold, paint
cd /tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/py; TH=${TH:-3} ../../bl/venv/bin/python low.py $1 ${2:-1024} 2>&1 | grep -v "^Info\|CUEW\|^$\|use_nodes"

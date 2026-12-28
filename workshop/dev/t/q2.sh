#!/bin/bash
# waits for the first list, then plays the nights with the new limit, two at a time
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/dev/t; export NODE_PATH=$(npm root -g)
until grep -q "ALL DONE" /tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/tasks/beeih63z6.output; do sleep 2; done
cat > q2.txt <<'E'
t4 MS=95000 spared normal 1 4 0 160
t5 MS=95000 spared normal 1 5 0 160
t6 MS=95000 spared normal 1 6 0 160
t7 MS=95000 spared normal 1 7 0 160
t3 MS=95000 spared normal 1 3 0 160
u7 MS=95000 bitten normal 1 7 0 160
E
xargs -P 2 -L 1 ./q.sh < q2.txt; echo ALL DONE

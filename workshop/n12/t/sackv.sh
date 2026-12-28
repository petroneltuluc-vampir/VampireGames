#!/bin/bash
# sackv.sh: the bag in the shelter, closed and open, both styles -> n12/p/sack.jpg
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; export NODE_PATH=$(npm root -g); cd $S/n12/p
C='[[-0.35,1.55,1.25, 1.1,0.55,-0.9, 50],[0.75,1.05,-0.05, 1.12,0.55,-0.95, 50],[0.35,1.25,-0.2, 0.95,0.5,-1.0, 55]]'
SETUP="ST.t.c=V.CLUES[0].map((_,i)=>i);ST.c.push(...ST.t.c);V.scrubLoad();for(let i=0;i<80&&!(V.KINDS.sack&&V.PEOPLE.scrubs);i++)await new Promise(r=>setTimeout(r,100));m.p={x:V.CAMP.x-.2,y:V.CAMP.y+.1,z:V.CAMP.z+4};"
for st in real comic; do STYLE=$st N=0 ST=6 SIZE=640x480 DPR=1.5 AT="V.CAMP" CAMS="$C" SET="$SETUP" OUT=sk-$st timeout 100 node $S/n12/t/view.js & done; wait
STYLE=real N=0 ST=6 SIZE=640x480 DPR=1.5 AT="V.CAMP" CAMS="$C" SET="$SETUP S.robeT=9;" OUT=sk2-real timeout 100 node $S/n12/t/view.js & STYLE=comic N=0 ST=6 SIZE=640x480 DPR=1.5 AT="V.CAMP" CAMS="$C" SET="$SETUP S.robeT=9;" OUT=sk2-comic timeout 100 node $S/n12/t/view.js & wait
ls sk-* sk2-*; $S/bl/venv/bin/python $S/n12/t/grid.py sack.jpg 3 sk-real*0.* sk-real*1.* sk-real*2.* sk2-real*0.* sk2-real*1.* sk2-real*2.* sk-comic*0.* sk-comic*1.* sk-comic*2.* sk2-comic*0.* sk2-comic*1.* sk2-comic*2.*

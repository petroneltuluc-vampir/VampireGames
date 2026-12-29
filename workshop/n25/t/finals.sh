#!/bin/bash
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; F=$S/n25/fin
one() { bash $S/n25/t/shape.sh .0064 t25 $1; bash $S/n25/t/view.sh t25 $1 1500 64 $F/$1.png "$2" 2; rm -f $S/veh/out/t25/$1/*.bin; }
(one bike "10,6,5.5,-12,46"; one heavy "22,9,8,-14,48") & (one cube "40,28,6,-10,34"; one needle "-24,10,8,14,46") & wait; echo finished

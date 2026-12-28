#!/bin/bash
# everything that still has to be painted, one after the other
B=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh; cd $B
while pgrep -f final.sh > /dev/null; do sleep 2; done
for n in trex skull bat squid; do (cd cc; g++ -O3 -march=native -ffast-math -std=c++20 -w -pthread $n.cpp -o $n); echo "low $n"; TH=4 ./low.sh $n .010 .013 > out/low-$n.log 2>&1; tail -1 out/low-$n.log; done
for n in bike insect surf saucer; do echo "low $n"; TH=4 ./lowpy.sh $n > out/low-$n.log 2>&1; tail -1 out/low-$n.log; done
TH=4 ./final.sh .0068 1200 48 bike insect bat squid
echo all done

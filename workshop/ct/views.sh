#!/bin/bash
# views.sh <port> <style> <level> <prefix>: the same places every time
cd $(dirname $0); export NODE_PATH=$(npm root -g)
A="street=31,2.4,88,29,2.6,40 street2=-31,2.4,-60,-36,3.2,-110 cross=35,2.6,37,60,3.4,-10 shops=31,2.2,76,24.6,2.6,66 wall=95,2,60,99.5,2.6,54"
B="alley=60,2.2,66,60,3,90 roofs=31,26,60,70,12,130 church=2,3.2,42,0,9,0 fair=165,6,165,165,14,120 cars=31,1.9,70,27.4,.9,64"
[ -n "$ONLY" ] && { node city.js $1 $2 $3 $4 $ONLY; exit; }
(node city.js $1 $2 $3 $4 $A & node city.js $1 $2 $3 $4 $B & wait)

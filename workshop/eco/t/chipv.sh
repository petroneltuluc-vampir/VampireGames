#!/bin/bash
# chipv.sh <tag> <port> <level> <real|comic> [state]
cd $S/eco/t; timeout 240 node chip.js $2 "${5:-vampire play city}" $1 "{\"vampire-gfx\":\"\\\"high\\\"\",\"vampire-style\":\"\\\"$4\\\"\"}" "__VAMP.setLevel($3)" && python3 chip.py $1

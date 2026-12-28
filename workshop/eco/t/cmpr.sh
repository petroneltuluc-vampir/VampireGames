#!/bin/bash
# cmpr.sh "<track level> <track level> ..."  old and new next to each other, two browsers at a time
cd $S/eco/t; export NODE_PATH=$(npm root -g); rm -f ../out/cmpr/*.png
for a in "$@"; do (timeout 100 node cmpr.js 8770 old $a) & (timeout 100 node cmpr.js 8772 new $a) & wait; done; $S/bl/venv/bin/python cmpr.py old new

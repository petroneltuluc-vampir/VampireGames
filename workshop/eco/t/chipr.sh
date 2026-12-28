#!/bin/bash
# chipr.sh <tag> <port> <level> <track>  : work of the graphics chip for one race picture, level pinned
cd $S/eco/t; timeout 240 node chip.js $2 "racing play" $1 "{\"flight-gfx\":\"\\\"high\\\"\",\"flight-track\":\"\\\"$4\\\"\",\"flight-who\":\"\\\"vladimir\\\"\",\"flight-car\":\"\\\"coffin\\\"\"}" "__FLIGHT.setLevel($3)" && python3 chip.py $1

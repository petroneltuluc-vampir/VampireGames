#!/bin/bash
# chipr2.sh <tag> <port> <level> <track> <who> <car> : like chipr.sh, with a chosen character and vehicle
cd $S/eco/t; timeout 240 node chip.js $2 "racing play" $1 "{\"flight-gfx\":\"\\\"high\\\"\",\"flight-track\":\"\\\"$4\\\"\",\"flight-who\":\"\\\"$5\\\"\",\"flight-car\":\"\\\"$6\\\"\"}" "__FLIGHT.setLevel($3)" && python3 chip.py $1

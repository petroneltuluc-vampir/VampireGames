#!/bin/bash
# the three light layers, one after the other: run.sh NAME PU SPP MESH
cd $S/n26/h; for p in ${5:-sky sun glow lin}; do MESH=$4 $S/bl/venv/bin/python helmet.py $S/n26/h/$1 $2 $3 $p 2>&1 | grep -E "^Traceback|Error:|^$p"; done

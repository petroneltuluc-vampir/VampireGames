#!/bin/bash
# two.sh W SPP Q out a b : two characters at the same time, half the processors each
cd "$(dirname "$0")/py"; W=$1; N=$2; Q=$3; O=$4; shift 4; L=()
for c in "$@"; do (TH=2 timeout 170 ../venv/bin/python $c.py $PWD/../_$c.png $W $N $Q $EXTRA 2>&1 | grep -E "render [0-9]|rror:|line [0-9]" | grep -v -E "CUEW" | tail -4) & L+=("_$c.png"); done; wait; cd ..; venv/bin/python pair.py $O "${L[@]}"

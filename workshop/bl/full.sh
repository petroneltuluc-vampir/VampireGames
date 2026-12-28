#!/bin/bash
# one larger picture of the whole figure per character, two at a time: full.sh out W SPP who who
cd "$(dirname "$0")/py"; O=$1; W=$2; N=$3; shift 3; L=(); for w in "$@"; do (TH=2 timeout 900 ../venv/bin/python $w.py $PWD/../_f_$w.png $W $N 1 2>&1 | grep -E "render [0-9]|rror:|rror |line [0-9]" | grep -v CUEW | tail -3) & L+=("_f_$w.png"); done; wait; cd ..; venv/bin/python pair.py $O "${L[@]}"

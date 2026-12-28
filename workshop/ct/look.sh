#!/bin/bash
# look.sh <style> <level> <prefix> spec spec ...   two browsers share the pictures of cars.js, one sheet shots/<prefix>.jpg (env COLS PW)
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/ct; export NODE_PATH=$(npm root -g); st=$1; lv=$2; pre=$3; shift 3; n=$(( ($#+1)/2 )); A=("${@:1:$n}"); B=("${@:$((n+1))}")
timeout 85 node cars.js ${PORT:-8766} $st $lv $pre "${A[@]}" & p1=$!; if [ ${#B[@]} -gt 0 ]; then timeout 85 node cars.js ${PORT:-8766} $st $lv $pre "${B[@]}" & p2=$!; wait $p2 || exit 1; fi; wait $p1 || exit 1
F=(); for s in "$@"; do F+=(shots/$pre-${s//:/_}.png); done; ../bl/venv/bin/python pics.py shots/$pre.jpg ${COLS:-2} ${PW:-960} "${F[@]}"

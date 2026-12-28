#!/bin/bash
# final pictures: two at a time, two processors each
B=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl; N=72
sc(){ cd $B/cc; case $1 in vlad) ./vlad .013;; nocta) ./vlad .013 nocta;; volt|nyx) ./cyb .013 $1;; ssar|zsira) ./liz .013 $1;; krix|vespira) ./krix .013 $1;; ramor) ./mino .013 ramor;; capra) ./capra .013;; gogmog|idada) ./two .013 $1;; esac >/dev/null 2>&1; }
one(){ sc $1; cd $B/py; t=$(date +%s); TH=2 ../venv/bin/python $1.py $B/final/$1.png 960 $N 1 2>&1 | grep -E "render [0-9]|rror:|line [0-9]" | grep -v CUEW | tail -3; echo "$1 $(( $(date +%s)-t ))s"; }
while [ $# -gt 0 ]; do one $1 & [ -n "$2" ] && one $2 & wait; shift; shift; done; echo all done

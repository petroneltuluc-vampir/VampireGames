#!/bin/bash
# one final picture again: again.sh who
B=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl; cd $B/cc; case $1 in nocta) ./vlad .013 nocta;; vlad) ./vlad .013;; volt|nyx) ./cyb .013 $1;; ssar|zsira) ./liz .013 $1;; krix|vespira) ./krix .013 $1;; ramor) ./mino .013 ramor;; capra) ./capra .013;; gogmog|idada) ./two .013 $1;; esac >/dev/null 2>&1
cd $B/py; t=$(date +%s); TH=${TH:-2} ../venv/bin/python $1.py $B/final/$1-new.png 960 ${N:-72} 1 2>&1 | grep -E "render [0-9]|rror:|line [0-9]" | grep -v CUEW | tail -3; [ -f $B/final/$1-new.png ] && mv $B/final/$1-new.png $B/final/$1.png; echo "$1 again $(( $(date +%s)-t ))s"

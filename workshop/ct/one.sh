#!/bin/bash
# one.sh script.py names... : one render process, only the important lines
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/ct/py; f=$1; shift
timeout 3000 $S/bl/venv/bin/python $f "$@" 2>&1 | grep --line-buffered -E 'CELL|LOOK|ROOM|PROP|rror|line [0-9]' | grep --line-buffered -v CUEW

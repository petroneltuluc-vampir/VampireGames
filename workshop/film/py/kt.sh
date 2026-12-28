#!/bin/bash
# the comic pictures of the film, two at a time
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/film
printf '%s\n' 0 1 | xargs -P 2 -I{} bash -c "nice -n 4 $S/bl/venv/bin/python py/ftoon.py f/z f/kt 0 407 2 2 {} > f/kt_{}.log 2>&1; echo part {} done"

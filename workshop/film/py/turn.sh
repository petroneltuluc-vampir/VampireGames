#!/bin/bash
# the odd pictures of the quick head turn, two processes
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/film; P=$S/bl/venv/bin/python
nice -n 5 $P py/render.py $S/film/f/z 900 10 141 199 4 2 1 > f/t_1.log 2>&1 & nice -n 5 $P py/render.py $S/film/f/z 900 10 143 199 4 2 1 > f/t_3.log 2>&1 & wait; echo turn done

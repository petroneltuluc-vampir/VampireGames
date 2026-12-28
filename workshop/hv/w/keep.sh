#!/bin/bash
# the Keeper from start to end: light copy, look, comic skin, portrait
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/hv/w
./run.sh keeper; grep "missed\|hanging" tmp/low-keeper.log | cut -c1-120; ./look.sh keeper; (cd py; $S/bl/venv/bin/python -u texp.py keeper; $S/bl/venv/bin/python -u texc.py keeper) 2>&1 | tail -3
./faces.sh "keeper:16:1.,.45,.16:.30,.45,1.:5.1:.10"; ls -la --time-style=full-iso out/keeper-?.png tmp/f/keeper.png tmp/look-keeper.png | awk '{print $5,$7,$9}'

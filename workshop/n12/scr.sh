#!/bin/bash
# the hero in scrubs from start to end: light copy, look, skins, portrait, files for the game
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/hv/w; P=$S/bl/venv/bin/python; mkdir -p $S/n12/f
./run.sh scrubs; grep "missed\|hanging" tmp/low-scrubs.log | cut -c1-120; ./look.sh scrubs; cd py; ($P -u texp.py scrubs; $P -u texc.py scrubs) 2>&1 | tail -3
$P farfix.py scrubs 2>&1 | tail -2 | cut -c1-200; BODIES=1 ONLY=scrubs $P pack.py $S/n12/f/vampire-scrubs.bin 2>&1 | tail -3; $P packk.py $S/n12/f/vampire-scrubs-comic.bin scrubs

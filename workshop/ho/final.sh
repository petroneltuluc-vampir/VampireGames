#!/bin/bash
# the final light of the three storeys: light map, light for people, quiet, reflections
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/ho; P="nice -n 6 $S/bl/venv/bin/python"
for no in 3 1 2; do $P py/bake.py $no 2048 160 3 all > d/b$no.log 2>&1 && $P py/dn.py $no > d/n$no.log 2>&1 && $P py/env.py $no 48 3 > d/e$no.log 2>&1; echo "storey $no: $(grep -h 'light map\|people' d/b$no.log | tr '\n' ' ') $(tail -1 d/n$no.log | cut -c1-80) $(tail -1 d/e$no.log | cut -c1-80)"; done; echo light done

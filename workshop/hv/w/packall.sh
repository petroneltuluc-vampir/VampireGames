#!/bin/bash
# both files with people
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; R=/home/user/wizard-repo; cd $S/hv/w/py; (ONLY=me,vampM,vampF,hum0,hum1,hum2,hum3,zom0,zom1,zom2,zom3 $S/bl/venv/bin/python pack.py $R/vampire-people.bin | tail -1 & BODIES=1 ONLY=nero,vesper,grigore,varga,drac,ada,ilka,emil $S/bl/venv/bin/python pack.py $R/vampire-story.bin | tail -1 & wait)

#!/bin/bash
# make.sh [shapes|pics|js ...]: packs what changed, puts the game together and checks the syntax
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/ct/py; P=$S/bl/venv/bin/python; R=/home/user/wizard-repo
for k in "$@"; do case $k in shapes) $P pack2.py $R 82 real shapes & ;; pics) $P pack2.py $R 82 real pictures & ;; comic) $P pack2.py $R 82 comic pictures & ;; esac; done
cd ../js; python3 asm.py ${CARSJS:+$R/vampire.html $CARSJS}; node --check _check.mjs && echo SYNTAX OK; wait

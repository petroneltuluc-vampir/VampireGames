#!/bin/bash
# renders the named things with two processes: go.sh name name ...
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/n11/it; a=(); b=(); i=0; for n in "$@"; do if [ $((i++%2)) = 0 ]; then a+=($n); else b+=($n); fi; done
one() { local l=$1; shift; for n in "$@"; do :; done; [ $# -gt 0 ] && $S/bl/venv/bin/python py/run.py -t 2 "$@" > $l 2>&1; }
one g1.log "${a[@]}" & one g2.log "${b[@]}" & wait; grep -hv "WARN\|^$" g1.log g2.log | grep -v "^[a-zA-Z0-9]* [0-9.]*s " | tail -25; echo "done $(cat g1.log g2.log | grep -c '^[a-zA-Z0-9]* [0-9.]*s ') of $#"

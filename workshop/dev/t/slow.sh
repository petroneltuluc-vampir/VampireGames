#!/bin/bash
# slow.sh <diff> <seconds> <runs> <night index...>: how long does the test player need for every clue; traces of the slow ones
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/dev/t; export NODE_PATH=$(npm root -g); D=$1 T=$2 R=$3; shift 3
one() { local o=slow/$1-$2-$3.txt; TRACE=4 MS=${T}000 timeout $((T+45)) node st3.js spared $2 0 $1 0 $((60+$1*30)) > $o 2>&1; python3 - $o "$1 $2 run $3" <<'P'
import sys,re,json
t=open(sys.argv[1]).read(); m=re.search(r'^clues (.*)$',t,re.M); c=json.loads(m[1]) if m else []; tm=re.search(r'^time (\{.*?\})',t,re.M); end=float(re.findall(r'^> t(\d+)',t,re.M)[-1]) if '> t' in t else 0
d=[(a[0],b[1]-a[1],a[2]) for a,b in zip(c,c[1:]+[[0,end]])]; L=[int(x) for x in re.findall(r' L (-?\d+) in',t)]
print(sys.argv[2],'clues',len(c),'of game time',end,'s | s per clue',' '.join(f'{b}' for a,b,_ in d),'| slow',[(a,b) for a,b,_ in d if b>60],'| deaths',len(re.findall(r'^died',t,re.M)),re.findall(r'^died at (.*)$',t,re.M),'| lowest life',min(L or [0]),'mean',round(sum(L)/max(1,len(L))),'| errors',t.count('PAGEERR'))
P
}
mkdir -p slow; for n in "$@"; do for ((r=1;r<=R;r+=2)); do one $n $D $r & [ $r -lt $R ] && one $n $D $((r+1)) & wait; done; done

#!/bin/bash
# quick pictures: qk.sh out.png W SPP "ENV who [zoom]" ... (two at a time)
cd "$(dirname "$0")/py"; O=$1; W=$2; N=$3; shift 3; i=0; L=()
for c in "$@"; do f=$PWD/../_q$i.png; rm -f $f; (v="$c"; z=""; e=(); for t in $v; do case $t in *=*) e+=("$t");; zoom) z=zoom;; *) w=$t;; esac; done; env TH=2 "${e[@]}" timeout 165 ../venv/bin/python $w.py $f $W $N .5 $z 2>&1 | grep -E "rror:|rror |line [0-9]|no material" | grep -v CUEW | tail -4) & L+=($f); i=$((i+1)); [ $((i%2)) = 0 ] && wait; done; wait; cd ..; venv/bin/python - "$O" "${L[@]}" <<'P'
import sys; from PIL import Image
ims=[]
for f in sys.argv[2:]:
    try: m=Image.open(f).convert('RGBA')
    except Exception as e: print('missing',f); continue
    g=Image.new('RGBA',m.size,'#241a30'); g.alpha_composite(m); ims.append(g.convert('RGB'))
if ims:
    o=Image.new('RGB',(sum(m.width for m in ims),max(m.height for m in ims))); x=0
    for m in ims: o.paste(m,(x,0)); x+=m.width
    o.save(sys.argv[1]); print(o.size)
P

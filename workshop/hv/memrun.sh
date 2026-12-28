#!/bin/bash
# memrun.sh <script.js> <seconds> : runs one browser check and writes down the memory of all browser processes
export NODE_PATH=$(npm root -g); timeout $2 node $1 > $1.log 2>&1 & P=$!; T0=$(date +%s); M=0
while kill -0 $P 2>/dev/null; do m=$(ps -eo rss,args | grep -E "chrom|headless_shell" | grep -v grep | awk '{s+=$1} END {print int(s/1024)}'); [ "${m:-0}" -gt $M ] && M=$m; t=$(( $(date +%s)-T0 )); [ $((t%8)) -eq 0 ] && echo "$t s ${m:-0} MB"; [ "${m:-0}" -gt 9000 ] && { echo "too much, stopping"; kill $P; }; sleep 1; done; wait $P; echo "exit $? highest $M MB after $(( $(date +%s)-T0 )) s"

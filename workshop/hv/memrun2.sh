#!/bin/bash
export NODE_PATH=$(npm root -g); timeout 55 node $1 $2 $3 & P=$!; M=0; T0=$(date +%s)
while kill -0 $P 2>/dev/null; do m=$(ps -eo rss,args | grep -E "chrom|headless_shell" | grep -v grep | awk '{s+=$1} END {print int(s/1024)}'); [ "${m:-0}" -gt $M ] && M=$m; [ "${m:-0}" -gt 8000 ] && kill $P; sleep 1; done; echo "highest $M MB, $(( $(date +%s)-T0 )) s"

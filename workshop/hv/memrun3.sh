#!/bin/bash
export NODE_PATH=$(npm root -g); timeout 60 node $1 $2 $3 | grep "step\|PAGEERR" | tail -2 & P=$!; M=0; N=0; T0=$(date +%s)
while kill -0 $P 2>/dev/null; do g=$(ps -eo rss,args | grep -- "--type=gpu-process" | grep -v grep | awk '{s+=$1} END {print int(s/1024)}'); r=$(ps -eo rss,args | grep -- "--type=renderer" | grep -v grep | awk '{s+=$1} END {print int(s/1024)}'); [ "${g:-0}" -gt $M ] && M=$g; [ "${r:-0}" -gt $N ] && N=$r; sleep 1; done; echo "$2 seed $3: graphics $M MB, page $N MB, $(( $(date +%s)-T0 )) s"

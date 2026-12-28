#!/bin/bash
# shots.sh car view… : quick pictures; a view = az,el,dist,fov[,tx,ty,tz]
cd "$(dirname "$0")"; n=$1; shift; [ $n -nt $n.cpp ] && [ $n -nt base.h ] && [ $n -nt tool.h ] || g++ -O3 -march=native -ffast-math -std=c++20 -w -pthread $n.cpp -o $n || exit 1
i=0; for v in "$@"; do i=$((i+1)); IFS=, read -ra a <<< "$v"; ./$n shot /tmp/_$n$i.ppm ${W:-900} ${H:-540} "${a[@]:0:4}" ${a[4]:-0} ${a[5]:-.65} ${a[6]:-0} ${AA:-2}; ../../bl/venv/bin/python -c "from PIL import Image; Image.open('/tmp/_$n$i.ppm').save('v-$n$i.png')"; rm /tmp/_$n$i.ppm; done

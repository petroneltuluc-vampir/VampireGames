#!/bin/bash
# four.sh car [size] : four views in one picture
cd "$(dirname "$0")"; n=$1; k=${2:-1}; e=${3:-0,.65,0}; read a b c d <<< "$(python3 -c "k=$k; print('35,10,%g,30,$e 150,14,%g,30,$e 90,3,%g,28,$e 20,16,%g,30,$e'%(7.5*k,7.5*k,8.5*k,6.2*k))")"; AA=${AA:-1} W=${W:-760} H=${H:-440} ./shots.sh $n $a $b $c ${V4:-$d} && ../../bl/venv/bin/python - <<EOP
from PIL import Image
I=[Image.open(f'v-$n{i}.png') for i in(1,2,3,4)]; w,h=I[0].size; o=Image.new('RGB',(w*2,h*2)); [o.paste(im,(i%2*w,i//2*h)) for i,im in enumerate(I)]; o.save('v-$n.jpg',quality=88)
EOP

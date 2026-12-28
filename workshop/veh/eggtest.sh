#!/bin/bash
# eggtest.sh name : the egg over the menu background, 700 wide
B=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh; cd $B/py; CCDIR=$B/out/ TH=2 timeout 200 ../../bl/venv/bin/python one.py egg $B/out/$1.png 700 24 main 2>&1 | grep -E "render [0-9]|rror|line [0-9]" | grep -v CUEW
../../bl/venv/bin/python - $1 <<'E2'
import sys; from PIL import Image
B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/out/'; a=Image.open(B+sys.argv[1]+'.png').convert('RGBA'); g=Image.open('/home/user/wizard-repo/racing/bg.webp').convert('RGBA').resize((1400,int(1400*.75))).crop((300,200,300+a.width,200+a.height)); g.alpha_composite(a); s=Image.open(B+'silver-look.png').convert('RGB').resize((700,350)); o=Image.new('RGB',(a.width+700,a.height),(46,40,96)); o.paste(g.convert('RGB'),(0,0)); o.paste(s,(a.width,0)); o.save(B+sys.argv[1]+'-bg.png')
E2

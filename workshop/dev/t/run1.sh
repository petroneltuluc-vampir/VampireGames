#!/bin/bash
# run1.sh <style> <step> <out> <level> <options js> <script>   puts the test player and a script together
cat > /tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/dev/t/_$$.txt <<X
const OPT = $5;
$(cat bot.txt)
$(cat $6)
X
timeout 170 node hp.js $1 $2 $3 $4 _$$.txt; rm -f _$$.txt

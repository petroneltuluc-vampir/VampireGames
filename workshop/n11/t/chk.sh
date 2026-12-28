#!/bin/bash
# syntax check of the game's program
cd /home/user/wizard-repo; node -e "
const s=require('fs').readFileSync('vampire.html','utf8'); const m=[...s.matchAll(/<script type=\"module\">([\s\S]*?)<\/script>/g)].map(x=>x[1]).join('\n'); require('fs').writeFileSync('/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n11/t/mod.mjs', m)"; node --check /tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n11/t/mod.mjs && echo syntax ok

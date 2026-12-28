#!/bin/bash
# puts the wishes into the working copy and checks the syntax
cd /tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/dev/q; python3 all.py || exit 1
python3 - <<'PY'
import re
s=open('/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/dev/vampire.html').read(); m=re.search(r'<script type="module">\n(.*?)</script>',s,re.S).group(1); open('/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/dev/q/check.mjs','w').write(m)
PY
node --check check.mjs && echo SYNTAX OK

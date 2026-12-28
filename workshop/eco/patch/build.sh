#!/bin/bash
# old versions + all changes -> $S/eco/new, then the list of the files
set -e; export S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd $S/eco/patch
python3 v.py; python3 f.py; python3 c.py | tr '\n' ' '; echo; python3 p.py | tr '\n' ' '; echo; rm -f $S/eco/new/flight-a.html
cd $S/eco/new; python3 tools/files.py | cut -c1-400
$S/bl/venv/bin/python - <<'PY'
import re,subprocess,glob,tempfile,os
for f in sorted(glob.glob('*.html')):
    s=open(f,encoding='utf-8').read()
    for i,(a,b) in enumerate(re.findall(r'<script([^>]*)>(.*?)</script>',s,re.S)):
        if 'src=' in a or not b.strip() or 'importmap' in a: continue
        p=tempfile.mktemp(suffix='.mjs' if 'module' in a else '.js'); open(p,'w').write(b.replace('<\\/script>','')); r=subprocess.run(['node','--check',p],capture_output=True,text=True); os.remove(p)
        if r.returncode: print(f,i,r.stderr[:400])
print('syntax ok')
PY

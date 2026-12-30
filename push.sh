#!/bin/bash
# copies my scripts (no pictures, no sounds, no downloads) into the public branch "workshop"
S=/tmp/claude-0/s/419743353919/scratchpad; cd $S/ws || exit 1; mkdir -p workshop
for d in seq n14 n15/js n15/py n16 n17 n18/t n19 n20 n21 n22 n23/t n23/patch n24/t n24/patch n25/t n26/h n26/t n26/patch n27/t n27/py n28 n29/t n29/patch n30/t n30/patch n31/t n32/t n32/patch n32/bake n33/t n33/patch n34/t n34/patch; do [ -d $S/$d ] || continue
  (cd $S && find $d -type f \( -name '*.js' -o -name '*.py' -o -name '*.sh' -o -name '*.mjs' -o -name '*.html' -o -name '*.txt' -o -name '*.md' -o -name 'shot*.json' \) -size -200k -print0) | while IFS= read -r -d '' f; do mkdir -p "workshop/$(dirname "$f")"; cp "$S/$f" "workshop/$f"; done; done
cp $S/waitbuild.sh $S/ws/push.sh $S/requirements.txt workshop/ 2>/dev/null
git add -A; git diff --cached --quiet || { printf '%s\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Qqm64aNUYNSX4y9So3uHmF\n' "$1" | git commit -qF -; git push -q origin HEAD:workshop 2>&1 | grep -v '^remote:'; }
git log --oneline -1; git status -sb | head -1

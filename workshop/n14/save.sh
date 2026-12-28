#!/bin/bash
# saves the state of the game on the branch racing-canyon (not live) and the scripts on the branch workshop
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd /home/user/wizard-repo || exit 1
[ "$(git branch --show-current)" = racing-canyon ] || { echo "wrong branch"; exit 1; }
python3 tools/files.py >/dev/null; git add -A; git diff --cached --quiet || { printf '%s\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Qqm64aNUYNSX4y9So3uHmF\n' "$1" | git commit -qF -; git push -q origin racing-canyon 2>&1 | tail -2; }
git log --oneline -1; bash $S/ws/push.sh "Workshop: $1"

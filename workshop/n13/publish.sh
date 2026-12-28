#!/bin/bash
# one commit on main from the work branch, mirrored to /home/user/wizard
set -e; S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd /home/user/wizard-repo
[ -z "$(git status --porcelain)" ] || { echo "not everything is saved"; git status --short | head; exit 1; }
git fetch -q origin main; git checkout -q main; git merge -q --ff-only origin/main; git merge --squash racing-aliens > /dev/null; git commit -qF $S/n13/message.txt; git log --oneline -2
git push -q origin HEAD:main; git show --name-status --format= | while read st f; do if [ "$st" = D ]; then rm -f "/home/user/wizard/$f"; else mkdir -p "/home/user/wizard/$(dirname "$f")"; cp "$f" "/home/user/wizard/$f"; fi; done
diff -rq . /home/user/wizard | grep -v "\.git" | head -5; H=$(git rev-parse HEAD); sed -i -E "s/grep -q [0-9a-f]{40}/grep -q $H/" $S/waitbuild.sh; grep -c $H $S/waitbuild.sh; git status -sb | head -2

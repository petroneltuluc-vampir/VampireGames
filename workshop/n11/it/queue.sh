#!/bin/bash
# waits until the running batch is finished, then renders the next ones
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; while pgrep -f "py/run.py -t 2" >/dev/null; do sleep 2; done; $S/n11/it/go.sh "$@"

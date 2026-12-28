cd /tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n15/py; P=../../bl/venv/bin/python; N=${1:-race}; Q="${2:-128}"
(cd ../js && node export.mjs $N ../bake/$N) || exit 1
nice -n 5 $P bake.py $N sun,normal 2 1 2>&1 | grep -E "^(sun|normal|sky|sand|Trace|Error)"; nice -n 5 $P bake.py $N sky,sand .5 $Q 2>&1 | grep -E "^(sun|normal|sky|sand|Trace|Error)"

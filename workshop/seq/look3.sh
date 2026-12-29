python3 patch.py || exit 1; sed -n '/<script type="module">/,/<\/script>/p' /home/user/vampiregames/flight.html | sed '1d;$d' > chk.mjs; node --check chk.mjs || exit 1
timeout 110 node laps.js desert 60 400 900 & P=$!; timeout 110 node laps.js mushroom 60 400 900 & Q=$!; wait $P $Q; timeout 80 node laps.js open 60 400
../city/venv/bin/python ../vamp/sheet.py a.png 2 1800 l-desert-60.png l-desert-400.png l-mushroom-60.png l-mushroom-400.png l-open-60.png l-open-400.png

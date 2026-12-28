# Workshop

These are the scripts that built and tested the pictures, figures, houses, vehicles and sounds of the games.
The games themselves are on the branch `main`. Nothing on this branch is part of the website or of the apps.

The scripts were written for one folder, `$S`. To use them again:

1. Copy `workshop/` to a new folder and set `S` to it (`export S=...`). Some scripts hold the old folder as a fixed path. Replace it: `grep -rl /tmp/claude-0 . | xargs sed -i "s#/tmp/claude-0/[^/]*/[^/]*/scratchpad#$S#g"`.
2. Make a Python environment in `$S/bl/venv` with `requirements.txt` (Blender as the module `bpy`, numpy, Pillow, ...).
3. For the browser tests: Node with Playwright, and `export NODE_PATH=$(npm root -g)`.

Not saved here: the raw materials (photo textures, scans, the 3D figures between two steps). They are several gigabytes. The finished models are in the `.bin` and `.webp` files on `main`.

| Folder | What it does |
| --- | --- |
| `n11/` | Hungry Vampire 1.111: shelter (`py/`), clues, message log and item pictures (`js/`, `py/`), tests (`t/`) |
| `hv/` | Hungry Vampire: figures (`w/py2`), machines (`m/py`), comic look (`toon.py`), checks before a release (`rest110.txt`) |
| `ho/`, `city/`, `ct/` | the house of night 8, parked cars, the city |
| `film/`, `face/`, `bl/` | figures, faces, hair and clothes in Blender |
| `veh/`, `race/`, `worlds/`, `mega/`, `seq/`, `sk/` | Vampire Racing: vehicles, drivers, worlds |
| `pk/`, `sep/`, `mq/` | card games, separation into three apps, table connection |
| `dev/t/` | test player for the story of Hungry Vampire (`nights.sh`, `fin.sh`, `st3.js`) and other tests |
| `eco/t/` | power and speed measurements, downloads, apps |
| `voice/`, `snd/` | voices and sounds |

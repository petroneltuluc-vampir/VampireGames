# puts the new menu into flight.html; every place must be there exactly once
import re, sys
F = '/home/user/vampiregames/flight.html'; H = open(F, encoding='utf-8').read(); S0 = len(H)
def sub(a, b, n=1):
    global H
    k = H.count(a); assert k == n, (k, a[:120]); H = H.replace(a, b)
def cut(a, b, new=''):  # from a (included) to b (not included)
    global H
    i = H.index(a); assert H.count(a) == 1, a[:80]; j = H.index(b, i); H = H[:i] + new + H[j:]
# ---------------- styles
sub("""  @media (max-aspect-ratio:1/1) { #menu .stage { position:absolute; } } /* upright, the picture scrolls away with the page, so no text runs over it */
""", """  /* The menu shows the selected track: its picture is as large as possible, the character and the vehicle stand small in front of it */
  #menu.first > * { visibility:hidden; } #menu .stage .bg { object-position:28% 50%; } #menu .stage .who { left:0; height:74%; bottom:-2%; transform:translateX(-14%); } #menu .stage .car { width:min(52%,54vh); right:3%; bottom:8%; } #menu .stage .car.long { width:min(62%,64vh); right:1%; bottom:7%; }
  #bStart { position:sticky; bottom:8px; z-index:1; } /* always in view */
  @media (max-aspect-ratio:1/1) { #menu .stage { position:absolute; } } /* upright, the picture scrolls away with the page, so no text runs over it */
""")
sub("""    .mcol { margin:0 0 0 53%; max-width:560px; min-height:100%; display:flex; flex-direction:column; justify-content:center; padding:calc(16px + env(safe-area-inset-top)) calc(24px + env(safe-area-inset-right)) calc(16px + env(safe-area-inset-bottom)) 10px; }
""", """    .mcol { margin:0 0 0 53%; max-width:560px; min-height:100%; display:flex; flex-direction:column; justify-content:center; padding:calc(16px + env(safe-area-inset-top)) calc(24px + env(safe-area-inset-right)) calc(16px + env(safe-area-inset-bottom)) 10px; }
    #menu .stage { width:100%; -webkit-mask-image:none; mask-image:none; } #menu .stage .bg { object-position:50% 50%; } #menu .stage .who { height:66%; bottom:0; transform:translateX(-10%); } #menu .stage .car { width:min(25%,56vh); right:auto; left:26%; bottom:4%; } #menu .stage .car.long { width:min(29%,64vh); left:24%; bottom:4%; }
    #menu .mcol { margin-left:54%; padding-left:20px; max-width:none; background:linear-gradient(90deg,transparent,rgba(17,16,66,.68) 24px); } #menu .mcol > * { max-width:560px; }
""")
# ---------------- the page
sub('<img class="bg" src="racing/bg.webp" alt="">', '<img class="bg" alt="">', 2)
cut('    <p id="mDesc">', '    <div class="row"><span class="small">World</span>')
sub("""<button data-m="flag">Capture the flag</button></div>
    </div>
""", """<button data-m="flag">Capture the flag</button></div>
    </div>
    <p id="mDesc" aria-live="polite"></p>
""")
sub(' class="hide more"', '', 4)
sub('<li class="rule">Missing a gate costs 5 seconds, a crash 2 seconds. Then the clock turns red for a moment.</li>', '<li class="rule"></li>', 2)
sub("""
<div class="screen hide" id="garage">""", open('/tmp/claude-0/s/419743353919/scratchpad/n29/patch/menu.html', encoding='utf-8').read() + """
<div class="screen hide" id="garage">""")
# ---------------- the program
cut("const APP_VERSION = '56';\n", "// ---------------------------------------------------------------- random & noise", """const $ = id => document.getElementById(id), { store, isTouch, KNOWN, TRACK, fmt, pause } = MENU;
const [WORLD, MODE] = TRACK.split('-'), CTF = MODE === 'flag'; // CTF: capture the flag, a wide world without a course
const FOREST = WORLD === 'forest', SHROOM = WORLD === 'mushroom', DUST = WORLD === 'dust', DARKW = WORLD === 'darkmega', MEGA = WORLD === 'megalith' || DARKW, DESERT = WORLD === 'desert' || DUST || MEGA, // the ship graveyard and the meadows of the megaliths are built like the desert
  CANYON = WORLD === 'canyon', // its shape comes from racing/canyon.js, its look from racing/canyonlook.js
  VALLEY = SHROOM && CTF; // the mushroom world without a road, with ponds, crystals and two giants
const WORLD_NAMES = { forest: 'Alien forest', desert: 'Alien desert', dust: 'Ship graveyard', mushroom: 'Glowing mushrooms', megalith: 'Forgotten Megaliths', darkmega: 'Dark Megaliths', canyon: 'Canyon Run' };
const trackName = WORLD_NAMES[WORLD] + (CTF ? ', capture the flag' : ', race');

""")
open(F, 'w', encoding='utf-8').write(H); print(S0, '->', len(H))

# a second try for the file at the next race, and the sources. Run once.
D = '/home/user/vampiregames/'
def sub(f, a, b):
    s = open(D + f, encoding='utf-8').read(); assert s.count(a) == 1, (f, s.count(a), a[:80]); open(D + f, 'w', encoding='utf-8').write(s.replace(a, b))
sub('flight.html', "function audioInit() {\n  if (AU.ctx || !AU.on) return;\n", "function audioInit() {\n  if (!AU.on) return; if (AU.ctx) return shotsLoad(); // tries again if the file did not come last time\n")
sub('THIRD_PARTY_NOTICES.md', "## Voice in the film (", """## Shots (`racing/shots.bin`, used by Vampire Racing)
Sound effects from Pixabay (https://pixabay.com/sound-effects/), used under the Pixabay Content License — https://pixabay.com/service/license-summary/
Hover bike: "Laser zap" (freesound_community). Needle fighter: "Machine gun" (Dragon-Studio). Silver egg: "SFX - Sci-Fi Gunshots Set, Style #01" (Fronbondi_Skegs).
Flying surfboard: "Laser weld" (freesound_community). T-rex skull: "Plasma Gun Fire" (LordSonny). Ancient cube: "Laser zap 2" (freesound_community).
Flying horseshoe: "Flash laser gun" (freesound_community). Heavy fighter: "Laser gun shot" (KalsStockMedia). Flying squid: "Sci-fi gun shot" (SoundReality).
Flying saucer: "FF ray gun blast #3" (flutie8211). Dragon skull: "SciFi laser gun shot sizzling" (KalsStockMedia).
Cut, mixed, shaped and levelled for this game. They are part of the game and may not be passed on by themselves.

## Voice in the film (""")

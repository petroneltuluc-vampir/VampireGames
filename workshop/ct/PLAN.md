# Hungry Vampire: new city and parked cars (goal: version 1.106)
Wish: "Yes, make the city and parked cars new too" = same film-like quality as the new figures, both styles, still playable on the phone.
## Rules that must not change
- layout from the seeded dice (R()), heights HG/hAt, collisions, LIGHTS, FIRES, CARPARK (848 cars), places(): same numbers as before. New looks use their own hash, never R().
- Budget (level 0 real): published 344k triangles / 105 calls / 77 MB pictures. City now 357k triangles in all, 4.4k per block, 848 cars, 5.2k tris per car set.
## Technique
- FAR = one mesh per block as now (flat bays, simple things), pictures rendered from the new big models; casts the shadows.
- NEAR = quarter blocks (31 m) with real depth, copied together when the player comes close (typed arrays, 1 per frame, LRU), far quarter collapses in the vertex shader (uniform mask).
- windows: glass mask in aux; rooms behind lit windows and shops by ray-box (interior pictures), curtains, broken panes.
- comic: own flat pictures (vampire-city-comic.bin), same shapes, ink lines come from the depth.
- cars: SDF models in $S/veh/cc style -> low copies -> one car picture.
## Workshop
- $S/ct : city.js (pictures: port style level prefix name=x,y,z,tx,ty,tz), views.sh (10 standard places), cnt.js (counts), old/ (published 1.105 for comparison on port 8767; new = 8766), pids in new.pid old.pid

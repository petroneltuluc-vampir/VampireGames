# rooms: versions with the short tracks and without shield walls must not mix with this one; texts; version 54
import sys
F='/home/user/vampiregames/flight.html'; s=open(F,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    if s.count(a)!=n: print('NOT',s.count(a),'times:',a[:170]); sys.exit(1)
    s=s.replace(a,b)
rep("const ROOMS = ['/r', '/r7'], roomTopic = () => NET.base + ROOMS[+CANYON]; // versions before 1.115 do not know the canyon and would load it again and again: they do not see such a room\n",
"""// A room says which track it plays. From version 1.124 on (longer tracks, shield walls) the name ends in '2': versions from 1.115 on then say that the game needs an update.
// Versions before 1.115 would load the page again and again: they only listen to '/r' and do not see the room.
const ROOMS = ['/r', '/r7'], TRACKS_NOW = '2', roomTopic = () => NET.base + '/r7';
""")
rep("room: NET.room, track: TRACK, bots:","room: NET.room, track: TRACK + TRACKS_NOW, bots:")
rep("""    if (!KNOWN.test(info.track)) return roomError('This room plays a world that your version of the game does not have yet. Update the game, then join again.');
    if (info.track !== TRACK) {""","""    const track = String(info.track).replace(/2$/, '');
    if (KNOWN.test(info.track)) return roomError('The host of this room has an older version of the game. The host has to update it first.');
    if (track + TRACKS_NOW !== info.track || !KNOWN.test(track)) return roomError('This room needs a newer version of the game. Update the game, then join again.');
    if (track !== TRACK) {""")
rep("location.replace('flight.html?track=' + info.track + '&room='","location.replace('flight.html?track=' + track + '&room='")
rep("After a battle in orbit, five giant ships have crashed outside a ruined city. Fly from wreck to wreck,","After a battle in orbit, seven giant ships have crashed outside a ruined city. Fly from wreck to wreck,")
rep("through a cave, and jump off three cliffs.'","through a cave, and jump off four cliffs.'")
rep("At three cliffs you <b>jump</b>,","At four cliffs you <b>jump</b>,")
rep("The best shields hang in the air behind the cliffs.","The best shields and some shield walls hang in the air behind the cliffs.")
rep("The best shields hang up there.${SHROOM","The best shields and some shield walls hang up there.${SHROOM")
rep("const APP_VERSION = '53';","const APP_VERSION = '54';")
open(F,'w',encoding='utf-8').write(s); print('ok')

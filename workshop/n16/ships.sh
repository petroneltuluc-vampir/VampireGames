# ships.sh out.png car who who2 [team] : front and back with two drivers
S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; o=$1; shift; L=$(node -e "
const L=[]; for(const a of process.argv.slice(1)){ const [car,who,v,team]=a.split(':'); L.push({car,who,v:v||'front',...(team?{team}:{}),fl:1}); } console.log(JSON.stringify(L))" "$@"); timeout 100 node $S/veh/shot.js $o "$L" 640 440 2 2>&1 | tail -4

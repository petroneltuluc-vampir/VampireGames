export S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad NODE_PATH=$(npm root -g):/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/mq/node_modules; cd $S/n18/t; O=$S/n18/out/last; rm -rf $S/n18/out/last; mkdir -p $O
two() { wait; }
(timeout 62 node auto.js oracle $O/oracle 5 760x360 "mobile" 50 '[]' 6 & timeout 62 node auto.js escoba $O/escoba 3 760x280 "mobile,dark" 50 '[]' 6 & wait)
(timeout 62 node auto.js septica $O/septica 3 712x336 "mobile,dark" 50 '[]' 6 & timeout 62 node auto.js schafkopf $O/schafkopf 3 360x660 "mobile" 50 '[]' 6 & wait)
(timeout 62 node auto.js poker $O/poker 4 760x360 "mobile" 50 '[]' 6 & timeout 75 node cauto.js $O/chess 712x336 "mobile" 50 5 6 1 & wait)

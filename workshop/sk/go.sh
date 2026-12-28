S=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad; cd /home/user/wizard-repo
cp *.html *.js *.css *.woff2 *.png $S/bidsite/; for f in oracle escoba chess septica schafkopf; do sed -i 's/^let V = null;/let V = null; Object.defineProperty(window,"V",{get:()=>V});/' $S/bidsite/$f.html; done
sed -i 's/? 2900 : 1100)/? 90 : 50)/' $S/bidsite/schafkopf.html; sed -i 's/? 3000 : 1400)/? 120 : 60)/' $S/bidsite/septica.html
cd $S; rm -f sk/s_*.png; python3 -m http.server 8767 -d $S/bidsite >/dev/null 2>&1 & W=$!
node $S/mq/broker.js > $S/brk.log 2>&1 & K=$!
sleep 1; Q=; for m in $*; do timeout 85 node $S/sk/skt.js $m & Q="$Q $!"; done; wait $Q; kill $W $K

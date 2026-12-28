import re,glob,json
def rd(f): return open(f).read()
def wr(f,s): open(f,'w').write(s)
def must(s,a,b,n=1):
    assert a in s,a[:80]; return s.replace(a,b,n) if n else s.replace(a,b)
REL='https://github.com/petroneltuluc-vampir/VampireGames/releases/download/android/'
src=rd('index.html')
tiles=src[src.index('  <section class="tiles"'):src.index('  </section>',src.index('  <section class="tiles"'))+len('  </section>\n')]
i=tiles.index('    <a class="tile wide"')
# ---- Vampire Cards
c=src.replace(tiles,tiles[:i]+'  </section>\n')
c=must(c,'<title>Vampire Games</title>','<title>Vampire Cards</title>'); c=must(c,'<h1>Vampire Games</h1>','<h1>Vampire Cards</h1>')
c=c.replace('manifest.webmanifest','manifest-cards.webmanifest').replace('icon-192.png','icon-cards-192.png').replace('apple-touch-icon.png','icon-cards-192.png').replace('Install Vampire Games on','Install Vampire Cards on').replace('VampireGames.apk','VampireCards.apk').replace("fetch('index.html?fresh='","fetch('cards.html?fresh='")
c=must(c,'<p class="tag">Games to play with friends, online or offline.</p>','<p class="tag">Card games and chess to play with friends, online or offline.</p>')
c=must(c,'  <section class="panel" id="update" hidden>','''  <section class="panel" id="more">
    <h2>More vampire games</h2>
    <p id="moreTxt">Two more games, each on its own.</p>
    <div class="row"><a class="btn" data-apk="VampireRacing" href="flight.html">Vampire Racing</a><a class="btn" data-apk="HungryVampire" href="vampire.html">Hungry Vampire</a></div>
    <div id="move" hidden><p>Did you play them in this app before? Install the new app first. Then tap here, and it takes over your saved story, times and settings.</p><div class="row" id="moveRow" style="margin-top:12px"></div></div>
  </section>

  <section class="panel" id="update" hidden>''')
c=must(c,'<footer>Vampire Games</footer>','<footer><a href="index.html" id="all" style="color:inherit">All vampire games</a></footer>')
c=must(c,"  // ---- Update button","""  // ---- the other two games: on the website their pages, in the Android app their own apps
  if (inApp) {
    document.getElementById('all').hidden = true;
    if (!window.VGApp) document.getElementById('more').hidden = true; // friends on the hotspot: only the card games are here
    else {
      document.getElementById('moreTxt').textContent = 'Vampire Racing and Hungry Vampire are now apps of their own. These buttons download them.';
      for (const a of document.querySelectorAll('[data-apk]')) a.href = '"""+REL+"""' + a.dataset.apk + '.apk';
      const keep = p => { const o = {}; for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (k.startsWith(p) && k !== 'vampire-games') o[k] = localStorage.getItem(k); } return o; };
      for (const [p, scheme, name] of [['flight-', 'vampireracing', 'Vampire Racing'], ['vampire-', 'hungryvampire', 'Hungry Vampire']]) {
        const o = keep(p); if (!Object.keys(o).length) continue; const b = document.createElement('a'); b.className = 'btn'; b.textContent = 'Move to ' + name; b.href = scheme + '://take?d=' + encodeURIComponent(btoa(unescape(encodeURIComponent(JSON.stringify(o)))));
        document.getElementById('moveRow').append(b); document.getElementById('move').hidden = false;
      }
    }
  }

  // ---- Update button""")
wr('cards.html',c)
# ---- the start page
three='''  <section class="tiles" aria-label="Pick a game">
    <a class="tile wide" href="flight.html" style="--c:#2b2470">
      <img src="racing/hero.webp" alt="">
      <span class="t"><span class="name">Vampire Racing</span><span class="sub">12 vampires, 10 strange vehicles, 6 worlds. Race and shoot, alone or with friends.</span><span class="who">1 to 6 players</span></span>
    </a>
    <a class="tile wide" href="vampire.html" style="--c:#7d1626">
      <img src="vampire-hero.webp" alt="">
      <span class="t"><span class="name">Hungry Vampire</span><span class="sub">Hunt in a dead city full of zombies. Fly when it gets hot.</span><span class="who">1 player</span></span>
    </a>
    <a class="tile wide" href="cards.html" style="--c:#4c2fae">
      <img src="cards-hero.webp" alt="">
      <span class="t"><span class="name">Vampire Cards</span><span class="sub">Robot Oracle, Escoba, Șeptică, Schafkopf, Poker and Chess.</span><span class="who">With friends or the computer</span></span>
    </a>
  </section>
'''
x=src.replace(tiles,three)
x=must(x,'<p>No internet where you play? The host can install the Android app: it runs the games on the host\'s phone, and friends join over its hotspot from their browser.</p>','<p>For Android there are three apps, one for each game. They also work without internet: the host needs the app, and friends join over the host\'s hotspot from their browser.</p>')
a=x.index('<div class="row"><a class="btn" href="https://github.com'); b=x.index('</div>',a)+6
x=x[:a]+'<div class="row">'+''.join(f'<a class="btn" href="{REL}{f}.apk">{n}</a>' for f,n in (('VampireRacing','Vampire Racing (APK)'),('HungryVampire','Hungry Vampire (APK)'),('VampireCards','Vampire Cards (APK)')))+'</div>'+x[b:]
x=must(x,"This loads the newest version of all the games.","This loads the newest version of all three games.")
wr('index.html',x)
# ---- links inside each game
for f in 'oracle escoba septica schafkopf poker chess scores'.split():
    s=rd(f+'.html'); s=s.replace('index.html','cards.html').replace('VampireGames.apk','VampireCards.apk').replace('<footer>Vampire Games</footer>','<footer>Vampire Cards</footer>')
    if f=='scores': s=s.replace('icon-192.png','icon-cards-192.png')
    wr(f+'.html',s)
s=rd('vampire.html'); s=s.replace('<a class="back" href="index.html">‹ Vampire Games</a>','<a class="back home" href="index.html">‹ All games</a>').replace('Counts for Alien Worlds too','Counts for Vampire Racing too').replace("APP_VERSION = '19'","APP_VERSION = '20'")
s=must(s,'<script type="module">','<script src="app.js" data-apk="HungryVampire"></script>\n<script type="module">'); wr('vampire.html',s)
s=rd('flight.html'); s=must(s,'<script type="module">','<script src="app.js" data-apk="VampireRacing"></script>\n<script type="module">')
s=must(s,"light: r.color[0], ...(r.car","...(r.car").replace("and its lights have the colour of the racer","only the hover bikes have the colour of the racer"); wr('flight.html',s)
wr('app.js','''// For Hungry Vampire and Vampire Racing, which are also Android apps of their own:
// in the app the link to the other games becomes an update button, and saved games come over from the old common app.
(() => {
  const APK = document.currentScript.dataset.apk, prefix = APK === 'HungryVampire' ? 'vampire-' : 'flight-';
  const links = [...document.querySelectorAll('.home')], app = window.VGApp, local = location.protocol === 'http:' && /^808\\d$/.test(location.port);
  const m = /^#take=(.+)$/.exec(location.hash);
  if (app && m) { // only after a yes, and only what belongs to this game
    try {
      const o = JSON.parse(decodeURIComponent(escape(atob(decodeURIComponent(m[1]))))), keys = Object.keys(o).filter(k => k.startsWith(prefix) && typeof o[k] === 'string'); history.replaceState(null, '', location.pathname);
      if (keys.length && confirm('Take over your saved games and settings from Vampire Cards? They replace what is saved here.')) { for (const k of keys) localStorage.setItem(k, o[k]); location.reload(); }
    } catch (e) {}
  }
  if (local) for (const a of links) a.hidden = true, a.style.display = 'none';
  const foot = links[0]; if (!foot) return;
  if (app) {
    const b = document.createElement('a'), say = t => { b.textContent = t; }; b.className = foot.className; b.href = '#'; let force = false; const first = 'Look for an update'; say(first); foot.after(b);
    window.VGUpdate = { on(o) { if (o.state === 'checking') say('Looking for a newer version\\u2026'); else if (o.state === 'latest') { say('You have the newest version (' + o.version + '). Tap to reinstall it.'); force = true; } else if (o.state === 'opened') say('The download opened in your browser. Tap the file when it has finished.'); else if (o.state === 'error') say(o.msg || 'The update did not work.'); } };
    b.addEventListener('click', e => { e.preventDefault(); e.stopPropagation(); try { app.update(force); } catch (x) { say('The update did not work.'); } });
  } else if (!local && /Android/.test(navigator.userAgent)) { const b = document.createElement('a'); b.className = 'back'; b.style.marginLeft = '14px'; b.href = 'https://github.com/petroneltuluc-vampir/VampireGames/releases/download/android/' + APK + '.apk'; b.textContent = 'Android app'; foot.after(b); }
})();
''')
# ---- manifests
m=json.loads(rd('manifest-flight.webmanifest')); m['name']=m['short_name']='Vampire Racing'; m['description']='Vampires race through strange worlds. Choose a character and a vehicle.'; m['background_color']=m['theme_color']='#111042'; wr('manifest-flight.webmanifest',json.dumps(m,indent=2,ensure_ascii=False)+'\n')
m=json.loads(rd('manifest.webmanifest')); m['description']='Vampire Cards, Hungry Vampire and Vampire Racing.'; wr('manifest.webmanifest',json.dumps(m,indent=2,ensure_ascii=False)+'\n')
m=json.loads(json.dumps(m).replace('icon-192','icon-cards-192').replace('icon-512','icon-cards-512')); m['name']=m['short_name']='Vampire Cards'; m['description']='Robot Oracle, Escoba, Șeptică, Schafkopf, Poker and Chess.'; m['start_url']=m['id']='./cards.html'; wr('manifest-cards.webmanifest',json.dumps(m,indent=2,ensure_ascii=False)+'\n')
# ---- service worker
s=rd('sw.js'); s=s.replace('games-v100','games-v101'); extra=['./cards.html','./app.js','./fleet.js','./cards-hero.webp','./manifest-cards.webmanifest','./icon-cards-192.png','./icon-cards-512.png']+['./'+f for f in sorted(glob.glob('racing/*.webp'))+['racing/hero.webp']]
extra=list(dict.fromkeys(extra)); s=must(s,"'./oracle.html',","'./oracle.html', "+', '.join("'%s'"%e for e in extra)+','); s=s.replace(" './alien-hero.webp',",""); wr('sw.js',s)
s=rd('THIRD_PARTY_NOTICES.md').replace('Alien Worlds','Vampire Racing'); wr('THIRD_PARTY_NOTICES.md',s)
# ---- Android
g=rd('android/app/build.gradle'); g=must(g,'    // One fixed signing key','''    buildFeatures { buildConfig true }

    // Three apps from the same code. "cards" keeps the id of the first app, so it updates what is already installed.
    flavorDimensions 'game'
    productFlavors {
        cards {
            applicationId 'com.wizardtable.app'
            manifestPlaceholders = [label: 'Vampire Cards', orientation: 'portrait', scheme: 'vampirecards']
            buildConfigField 'String', 'APK', '"VampireCards"'
            buildConfigField 'int', 'PORT', '8080'
        }
        hungry {
            applicationId 'com.wizardtable.hungry'
            manifestPlaceholders = [label: 'Hungry Vampire', orientation: 'fullUser', scheme: 'hungryvampire']
            buildConfigField 'String', 'APK', '"HungryVampire"'
            buildConfigField 'int', 'PORT', '8081'
        }
        racing {
            applicationId 'com.wizardtable.racing'
            manifestPlaceholders = [label: 'Vampire Racing', orientation: 'sensorLandscape', scheme: 'vampireracing']
            buildConfigField 'String', 'APK', '"VampireRacing"'
            buildConfigField 'int', 'PORT', '8082'
        }
    }

    // One fixed signing key'''); g=must(g,"        applicationId 'com.wizardtable.app'\n        minSdk","        minSdk"); wr('android/app/build.gradle',g)
p='android/app/src/main/AndroidManifest.xml'; s=rd(p); s=must(s,'"Vampire Games"','"${label}"'); s=must(s,'screenOrientation="portrait"','screenOrientation="${orientation}"'); s=must(s,'            </intent-filter>\n','''            </intent-filter>
            <!-- takes over saved games from the first app, which had all the games in one -->
            <intent-filter>
                <action android:name="android.intent.action.VIEW" />
                <category android:name="android.intent.category.DEFAULT" />
                <data android:scheme="${scheme}" android:host="take" />
            </intent-filter>
'''); wr(p,s)
J='android/app/src/main/java/com/wizardtable/app/'; s=rd(J+'MainActivity.java')
s=must(s,'new LocalServer(LocalServer.PORT,','new LocalServer(BuildConfig.PORT,')
s=must(s,'''                setRequestedOrientation(url != null && url.contains("flight.html")
                        ? ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE
                        : url != null && url.contains("vampire.html")''','''                setRequestedOrientation("VampireRacing".equals(BuildConfig.APK)
                        ? ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE
                        : "HungryVampire".equals(BuildConfig.APK)''').replace('Alien Worlds is played','Vampire Racing is played')
s=must(s,'else web.loadUrl("http://127.0.0.1:" + LocalServer.PORT + "/index.html");\n    }','''else web.loadUrl(home(getIntent()));
    }

    /** The start page; with saved games from the first app when that one has opened us. The page asks before it takes them. */
    private static String home(Intent i) {
        String u = "http://127.0.0.1:" + BuildConfig.PORT + "/index.html";
        Uri d = i != null && Intent.ACTION_VIEW.equals(i.getAction()) ? i.getData() : null;
        String take = d != null && "take".equals(d.getHost()) ? d.getQueryParameter("d") : null;
        return take == null ? u : u + "?t=" + System.currentTimeMillis() + "#take=" + Uri.encode(take);
    }

    @Override
    protected void onNewIntent(Intent i) {
        super.onNewIntent(i);
        if (web != null && Intent.ACTION_VIEW.equals(i.getAction())) web.loadUrl(home(i));
    }'''); wr(J+'MainActivity.java',s)
s=rd(J+'LocalServer.java'); s=must(s,'    public static final int PORT = 8080;\n\n',''); s=must(s,'if (u.endsWith(".svg"))','if (u.endsWith(".webp")) return "image/webp";\n        if (u.endsWith(".svg"))') if '.webp' not in s else s; wr(J+'LocalServer.java',s)
s=rd(J+'Updater.java'); s=must(s,'releases/download/android/VampireGames.apk";','releases/download/android/" + BuildConfig.APK + ".apk";'); wr(J+'Updater.java',s)
# ---- workflow
p='.github/workflows/android.yml'; s=rd(p)
a=s.index('          mkdir -p android/app/src/main/assets/www'); b=s.index('      - name: Build the APK')
s=s[:a]+'''          app() { d=android/app/src/$1/assets/www; mkdir -p $d; shift; cp -r "$@" theme.css theme.js font-bricolage.woff2 font-figtree.woff2 qrcode.js mqtt.min.js $d/; }
          app cards cards.html oracle.html escoba.html septica.html schafkopf.html poker.html chess.html scores.html scores.js chat.js manifest-cards.webmanifest manifest-oracle.webmanifest manifest-escoba.webmanifest manifest-septica.webmanifest manifest-schafkopf.webmanifest manifest-poker.webmanifest manifest-chess.webmanifest icon-cards-*.png icon-oracle-*.png icon-escoba-*.png icon-septica-*.png icon-schafkopf-*.png icon-poker-*.png icon-chess-*.png
          app hungry vampire.html app.js three.module.min.js vampire-people.bin vampire-comic.bin vampire-city.bin vampire-sounds.bin vampire-hero.webp vampire-hero-comic.webp vampire-moon.webp manifest-vampire.webmanifest icon-vampire-*.png
          app racing flight.html app.js fleet.js racing three.module.min.js megaliths.bin darkmegaliths.bin manifest-flight.webmanifest icon-flight-*.png
          # each app starts with its own game
          cp cards.html android/app/src/cards/assets/www/index.html
          cp vampire.html android/app/src/hungry/assets/www/index.html
          cp flight.html android/app/src/racing/assets/www/index.html

'''+s[b:]
s=must(s,'cp android/app/build/outputs/apk/release/app-release.apk VampireGames.apk','''for x in cards:VampireCards hungry:HungryVampire racing:VampireRacing; do cp android/app/build/outputs/apk/${x%%:*}/release/app-${x%%:*}-release.apk ${x##*:}.apk; done
          cp VampireCards.apk VampireGames.apk # the name that the first app looks for when it updates itself''')
s=must(s,'gh release create android VampireGames.apk','gh release create android VampireCards.apk HungryVampire.apk VampireRacing.apk VampireGames.apk')
s=re.sub(r'--notes "Vampire Games \([^)]*\)\. Install this on','--notes "Three apps: VampireCards.apk (Robot Oracle, Escoba, Șeptică, Schafkopf, Poker, Chess), HungryVampire.apk and VampireRacing.apk. VampireGames.apk is Vampire Cards under its old name. Install on',s)
s=must(s,'if [ -f VampireGames.apk ]; then cp VampireGames.apk out/; fi','ls -l *.apk > out/apks.txt 2>/dev/null || true')
s=must(s,"      - 'escoba.html'","      - 'cards.html'\n      - 'app.js'\n      - 'fleet.js'\n      - 'racing/**'\n      - 'escoba.html'"); s=s.replace("      - 'alien-*.webp'\n",""); wr(p,s)

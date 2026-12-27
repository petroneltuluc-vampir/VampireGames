# Robot Oracle

A one-file online trick-predicting card game, Robot Oracle, for 3 to 6 players. No accounts or server needed. The host's browser runs the game.

## Put it on GitHub Pages (one time, about 5 minutes)

1. Sign in at https://github.com (create a free account if you don't have one). Only you need an account. Your friends don't.
2. Click **+** (top right) → **New repository**.
   - Name it something like `wizard`.
   - Choose **Public**. Free GitHub Pages needs a public repository.
   - Click **Create repository**.
3. On the new repository page, click **uploading an existing file**.
   Drag in `index.html` and click **Commit changes**.
4. Go to **Settings** → **Pages** (left menu).
   - Under **Build and deployment**, set **Source** to **Deploy from a branch**.
   - Set the branch to **main** and the folder to **/ (root)**, then click **Save**.
5. Wait a minute or two and reload the Pages settings page. It will show your site address, for example:
   `https://YOUR-USERNAME.github.io/wizard/`

That address is the game. Bookmark it.

## Playing

1. **Host:** open the address, type your name and tap **Create a new table**. You get a 5-letter code and an invite link.
2. Send the invite link to the others (or tell them the code).
3. **Players:** open the link, type a name and tap **Join table**.
4. When everyone is in, the host taps **Start game**. With 4 players there are 15 rounds.

## Good to know

- **The host's page runs the game.** Keep it open, and keep the screen on, until the game ends. The page asks the phone to stay awake for 20 minutes after the last touch or move, but some phones ignore this. If the host's page closes, everyone is paused. When the host reopens the address, **Resume as host** continues the game where it stopped, and the others reconnect on their own.
- **If a player drops out**, they open the same link and join with the **same name**. They get their seat and cards back.
- **Each player only receives their own cards**, so nobody can peek at other hands.
- Devices connect through a free public message relay (broker.emqx.io, with broker.hivemq.com as a backup) over a normal secure web connection, so players can be on different Wi-Fi or mobile networks. Messages are encrypted between each player and the host: the relay and the other players cannot read them. The free relays come with no uptime guarantee.

## Updating

To change the game later, upload a new `index.html` to the same repository (**Add file** → **Upload files**). The site updates within a minute or two.

Phones keep the files of the games, so that they open quickly and without the internet. `files.json` lists every file with a fingerprint of its contents, and a phone loads a file again only when its fingerprint has changed. So after changing any file run `python3 tools/files.py` and publish the new `files.json` together with it.

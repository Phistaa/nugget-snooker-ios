# Nugget Snooker – iPhone & iPad

The club scoreboard as a home-screen app for iPhone and iPad. You don't need the App Store or an Apple
account.

**App link: https://phistaa.github.io/nugget-snooker-ios/**

What you get on the iPhone:
- Its own icon on the home screen. It opens full screen, without the Safari bars.
- Works offline after the first open. The page, fonts and icon are saved on the phone.
- On iPad the layout scales to the screen. In landscape the scoreboard is on the left and the points pad on the right.
- Three languages: Croatian, English and Dutch (**HR | EN | NL**, top right).

Scores are stored on each device, not shared between phones. Safari and the home-screen icon keep
separate scores, so always open the app from the icon.

## Install on an iPhone or iPad

1. Open **https://phistaa.github.io/nugget-snooker-ios/** in **Safari**. Other browsers can't add it to the home screen.
2. Tap the **Share** button (the square with an arrow), scroll down and tap **Add to Home Screen**.
3. Tap **Add**, then open **Nugget Snooker** from the home screen.

## Updates

Updates install themselves. Open the app while online, close it fully (swipe it away in the app
switcher) and open it again. The new version is then in use. Your scores are kept.

If an old version stays on: delete the icon, open the link in Safari again and add it to the home
screen again. This clears the scores on that phone.

## How to use

**Players and tables**
- Type the two player names at the top.
- Several matches can run at once: tap **+ New table** and switch between **Table 1, Table 2…**
  with the tabs. Each table has its own players, score, frames and log.
- **Next frame** ends the frame and gives it to the player who leads. If the score is level, the app asks
  who won.

**Entering points**
- Tap the numbered balls (1 = red … 7 = black). The balls you tap form one break. **End break**
  passes the turn to the other player.
- You can also type points in the box and press **Add**.
- **Foul 4 / 5 / 6 / 7** gives the points to the opponent. Turn on **Foul and miss** before the foul
  if the referee calls a miss. The opponent then chooses whether to play on or have the shot played again.
- **Free ball**, **Safety**, **Touching ball** and **Re-spotted black** have their own buttons.
  A safety gives no points to anyone. It only passes the turn.
- The panel shows points left on the table, reds left and how many snookers the trailing player needs.

**Logs and undo**
- **Logs** lists everything entered on the table with the time, frame by frame. Nothing is deleted, not
  even when a frame ends.
- You can only undo from inside **Logs**. The orange button shows what it will remove, for example
  "Undo: Pavle +16". The entry it will remove next has a dashed frame around it. Undone entries
  stay in the log, crossed out, with the time they were undone. Undo can also reopen the last frame.
- **Stats** shows balls potted, pot success, fouls, safeties, breaks of 50+ and centuries, and time at the
  table for each player.

**Voice (🎤, bottom left)**
- Tap 🎤 and say, for example: "Pavle 15", "Pavle red and black", "Damir foul 5", "Damir foul and miss",
  "Free ball", "Safety", "End break", "Logs", "Stats" or "Next frame". Saying "me 15" adds the points
  to the player at the table.
- Voice can't undo on purpose. Use the button in Logs.
- Voice uses Apple's speech recognition in the language you picked (HR / EN / NL). If 🎤 does not
  react, turn on Settings → General → Keyboard → **Enable Dictation** and allow the microphone when asked.

**Admin console**
- Tap the title 5 times, or open the link with `#admin` at the end, to see all tables on this device with
  their statistics. The first time, you choose a PIN. **Log out** hides the console again.

## Rebuild after the web app changes (for maintainers)

The web app is built first as the standalone page (`snooker/standalone/index.html` in the project),
from the live Claude artifact. Then:

```
python3 tools/prepare_assets.py ../standalone/index.html
git commit -am "Update web app" && git push
```
Every push to `main` republishes the site through GitHub Actions (`.github/workflows/pages.yml`).

One-time setting: repository **Settings → Pages → Build and deployment → Source: GitHub Actions**.

Files:
- `pwa/` – the published site (index.html, offline service worker `sw.js`, manifest, icons, fonts).
- `tools/tablet.css`, `tools/tablet.js` – the iPad layout and screen-size scaling (same as the Android app).
- `tools/sw.template.js` – the offline cache. The script stamps a new version on every rebuild.

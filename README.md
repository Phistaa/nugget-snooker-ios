# Nugget Snooker – iPhone & iPad

The club scoreboard as a home-screen app for iPhone and iPad. No App Store and no Apple
account needed. It is published at **https://phistaa.github.io/nugget-snooker-ios/**.

What it does on the iPhone:
- Its own icon on the home screen, opens full screen without the Safari bars.
- Works offline after the first open (page, fonts and icon are cached on the phone).
- iPad: the layout scales to the screen; in landscape the scoreboard is on the left and the points pad on the right.

Scores are stored on each device. The Safari tab and the home-screen icon keep separate scores,
so always open it from the icon.

## Install on an iPhone or iPad

1. Open **https://phistaa.github.io/nugget-snooker-ios/** in **Safari**.
2. Tap the **Share** button (square with an arrow), scroll down and tap **Add to Home Screen**.
3. Tap **Add**. Open **Nugget Snooker** from the home screen.

Updates arrive by themselves: open the app while online and the next start uses the new version.

Voice input (🎤) uses Apple's speech recognition. If it does not react, turn on
Settings → General → Keyboard → **Enable Dictation**.

## Update after the web app changes

```
python3 tools/prepare_assets.py ../standalone/index.html
git commit -am "Update web app" && git push
```
Every push to `main` republishes the site through GitHub Actions (`.github/workflows/pages.yml`).

One-time setting: repository **Settings → Pages → Build and deployment → Source: GitHub Actions**.

Files:
- `pwa/` – the published site (index.html, offline service worker `sw.js`, manifest, icons, fonts).
- `tools/tablet.css`, `tools/tablet.js` – the iPad layout and screen-size scaling (same as the Android app).
- `tools/sw.template.js` – the offline cache; the script stamps a new version on every rebuild.

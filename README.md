# Studio — iPad hub

A cozy studio whose window opens onto twelve places. Time of day, sun and weather follow each place for real, and four daily tasks bring the room to life.

## What's in this folder

| File | What it does |
|---|---|
| `index.html` | The whole hub (one file) |
| `manifest.webmanifest`, `icon-*.png`, `apple-touch-icon.png` | Home Screen app name and icon |
| `games.json` | Canadiens / Victoire game days (filled in daily by the script) |
| `scripts/fetch_games.py` + `.github/workflows/games.yml` | Daily job that updates `games.json` |
| `audio/` | Drop your ambience loops here (see `audio/README.txt`) |

## Put it online with GitHub Pages (free)

1. Create a new **public** repository on github.com (for example `studio`).
2. Upload everything in this folder, keeping the folders as they are. The `.github` folder is hidden on Mac: press `Cmd + Shift + .` in Finder to see it, or drag the whole folder into GitHub's upload page.
3. In the repository: **Settings → Pages → Build and deployment → Deploy from a branch → `main` / root → Save**. After a minute your hub is at `https://YOUR-NAME.github.io/studio/`.
4. **Settings → Actions → General → Workflow permissions → Read and write permissions → Save**, so the daily game script can update `games.json`.
5. **Actions → Update game nights → Run workflow** once to fill `games.json` right away. It then runs every morning by itself.

## Put it on the iPad

1. Open the address in **Safari**.
2. **Share → Add to Home Screen**. It opens full-screen like an app.
3. Tap the **speaker** next to the clock to turn sound on, and **Enable motion** (top right) for the parallax window. iPadOS asks for permission once.

## How it behaves

- **Clock and date** always show your own time.
- **The window** follows each scene's real place: its local time, sunrise and sunset, and live weather from Open-Meteo (no account needed). The line under the date shows the place, its time and weather.
- **Tap that line** to make every scene follow **Montréal's** time and weather instead. Tap again to go back.
- **Tasks** reset at midnight. Tap a done task's pill to undo it.
- **Game nights:** on Canadiens or Victoire game days, the Montréal view lights up in team colours from dusk.
- **Preview mode:** add `#preview` to the end of the address to get the time, weather and game-light buttons back for testing.

| Scene | Real place |
|---|---|
| Gaspésie | Percé |
| Train window | Cantons-de-l'Est |
| Tropical beach | Tulum |
| Japan | Fujikawaguchiko |
| Montréal | Montréal |
| Firefly pond | Laurentides |
| Paris | Paris |
| Northern lights | Yellowknife |
| La Réunion · Mafate | Mafate |
| Cabane à sucre | Montérégie |
| Desert night | Merzouga |
| Underwater | Great Barrier Reef |

To change a place, edit the `PLACES` list in `index.html` (name, latitude, longitude, time zone).

## Notes

- The Victoire schedule comes from the PWHL's public HockeyTech feed, which isn't officially documented. If it changes, the Canadiens still work and the Actions log will say "Victoire: skipped".
- If the iPad's silent switch or Focus mode is on, sound may stay muted.

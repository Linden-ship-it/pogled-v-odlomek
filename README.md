# Pogled v odlomek: DVŽ 2 (all passages)

A quiet prayer site: one painting and the Slovenian text (SSP) for each passage from Father Janez Poljanšek's DVŽ 2 material (gradivo 1–5, 15 Oct – 10 Dec 2026, 19 passages). It's a static site: plain HTML, JS and JPG, with no build step, no external scripts, no tracking, and it works offline once loaded.

## Using it
- **Opens on** the newest gradivo (DVŽ 2 - 5), first passage. `index.html#lk-1-39-45` opens a specific passage.
- **Passage panel:** title, *Prošnja za milost* (the grace, verbatim from the gradivo), Father Janez's note, then the text. It can be dragged; tap the reference to fold it; A−/A+ text size (remembered).
- **Bottom:** labelled toggles for the passages of this gradivo (the timer keeps running), ‹ / › older and newer gradivo, the date button opens the list of all passages. Keyboard ←/→ goes passage by passage, Esc closes. On phones, swipe on the picture.
- **Icons** (bottom left on PC, appear on mouse move; top right on phones): passage on/off, prayer timer (separate panel, 30 min default, soft bell, ends with the *Pogovor* line), **Potek molitve** (Father Janez's contemplation method from DVŽ 2-3, verbatim), light/dark.
- **Theme:** follows the device on the first visit, then remembers the choice.
- **First visit:** an 8-step tour (Slovenian), shown once. Replay it from Potek molitve → "Kako deluje stran".
- **Layout:** each picture has zones in `manifest.json` (`subject`, `faces`, `keep`, `quiet`). The passage panel goes in a calm `quiet` zone; neither the panel nor the timer ever covers `faces`. On phones the subject is centred, and when the faces are wider than the phone screen the picture is drawn smaller over a soft blurred copy so every face stays visible.

## Files
| Path | What |
|---|---|
| `index.html`, `data.js`, `manifest.json`, `img/*.jpg`, `fonts/`, `favicon.svg`, `.nojekyll` | **the website** (all that GitHub Pages needs) |
| `src/` | build scripts and sources: `make_passages.py` (DVŽ data, verbatim from the PDFs), `zones.py` (image zones), `build.py` + `template_v3.html` + `extras.py` (page), `check.mjs` (automated check), `sources/` (passages.json, sessions.json, SSP texts) |
| `TODO.md` | tracker of every request Florian has made for the app and its status |
| `DECISIONS.md` | decisions made under Florian's decision method ([judgment] items first) |
| `CHECK_REPORT.md` | last automated check result |
| `image_review.md` | image self-critique (with the 11 Dec update) |
| `img/originals/`, `img/rejected/`, `shots/` | kept on the box for review, **ignored by git** (see `.gitignore`) |

**Rebuild** (only after changing data or zones): `python3 src/make_passages.py && python3 src/zones.py && python3 src/build.py`
**Check** (headless Chrome over CDP, Node 22+): `node src/check.mjs` → `CHECK_REPORT.md` + `shots/check/`. It serves the site under `/pogled-v-odlomek/` on localhost, like GitHub Pages, and walks all 19 passages on phone 390×844 and PC 1440×900 in light and dark.

## Push to GitHub Pages (Florian, at the office)
No build step: the repository root *is* the site.
1. Create a repo on GitHub, e.g. `pogled-v-odlomek`. Free GitHub Pages needs a **public** repo; see the note below.
2. Upload the contents of this folder to the repo root. Either drag the files into "Add file → Upload files" (the `.gitignore`d folders `shots/`, `img/rejected/`, `img/originals/` are not needed; skip them), or from a terminal:
   ```
   cd dvz_site
   git init && git add . && git commit -m "Pogled v odlomek: DVŽ 2"
   git branch -M main
   git remote add origin https://github.com/<account>/pogled-v-odlomek.git
   git push -u origin main
   ```
3. On GitHub: **Settings → Pages → Build and deployment → Source: "Deploy from a branch" → Branch: `main`, folder `/ (root)` → Save.** (If you'd rather keep the site in a `docs/` folder, move these files into `docs/` and choose `/docs`.)
4. After about 1 minute the site is at `https://<account>.github.io/pogled-v-odlomek/`. All paths are relative, so the subpath works (checked).
5. Updates later: replace the changed files and commit, and Pages redeploys by itself.

**Note before going public:** the site contains Father Janez's graces and notes from the DVŽ PDFs and the SSP Bible text (© Svetopisemska družba Slovenije). A public repo makes them readable by anyone with the link.

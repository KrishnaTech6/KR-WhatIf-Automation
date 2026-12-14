# KR's What If Explained — autopilot

Makes one video every second day and publishes it to YouTube and Instagram.
Claude does the creative work; this repo holds the free parts.

| Path | What |
|---|---|
| `queue.txt` | Topics you want next (optional). |
| `settings.json` | Switches: dry runs, manual/API YouTube upload, publish time, language. |
| `history.json` | Every topic already made, so nothing repeats. |
| `yt_learnings.md` | Auto: views, % viewed, where viewers leave, thumbnail CTR per video, plus **Baseline and hits** (median of the last 20 uploads; a hit = 3x that; open streaks; rows of flops). Topic picks and the script stage read it. |
| `lexicon.json` | Pronunciation fixes for the voice; grows by itself. |
| `brand/` | KR, logo, cards, music: the parts that never change. |
| `runs/<slug>/` | Per-video state, voice scripts, shot list, and published links. |
| `tools/` | The video engine: `python3 tools/wi.py <slug> sheets / render / vertical ...` (see `tools/README.md`). |
| `kaggle/` | Chatterbox voiceover that runs on Kaggle's free GPU. |
| `scripts/` | YouTube login (one time, on your computer), the uploader, `release_times.py` (when each video goes out: a main video every 2nd day, one Short/Reel every day, each at a random test time, separately for YouTube and Instagram) and `time_test.py` (the posting-time test: calendar, daily views snapshots and the report `time_test.md` on branch `time-test`). |
| `.github/workflows/` | `voiceover` (Kaggle), `publish-youtube`, `verify-youtube` (nightly: did the scheduled videos really go public?), `keepalive` (weekly login check), `learn-youtube` (Mon/Wed/Fri: YouTube stats -> `yt_learnings.md`). |
| `docs/` | Home page and privacy policy (GitHub Pages) for the Google OAuth app. |

Pause everything: create a file named `PAUSE` in the repo root. Delete it to resume.

## Secrets and variables (Settings → Secrets and variables → Actions)

| Name | Kind | From |
|---|---|---|
| `KAGGLE_USERNAME` | variable | your Kaggle username |
| `KAGGLE_API_TOKEN` | secret | Kaggle → Settings → API → Create New Token (or `KAGGLE_KEY` from an older kaggle.json) |
| `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` | secrets | `python scripts/youtube_auth.py client_secret.json` |

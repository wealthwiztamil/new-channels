# Handover

For any person or AI account (Claude, ChatGPT or other) that takes over this work. Read this file, then `PLAN.md` (owner's rules and topic lists), then `state/work.json`. Talk to the owner, Jeeva, in simple Tamil or Tanglish, briefly, without technical words, answer first.

## Where things stand (27 Dec 2026)

| Part | State |
|---|---|
| YouTube upload keys | all six right: private test upload 27 Dec 13:32 IST, each clip landed on its own channel (Money Mastery Tamil, Galaxy Tech Corner, Wallet & Wall Street, Vazhithondral, Nattu Boltu, Zero Light Tamil) |
| Instagram through Buffer | four new accounts connected, see below |
| Scripts | Money Mastery 30, வழித்தோன்றல் 30, Wallet 30, Nattu Boltu 30, separate Shorts 30, Galaxy Tech Corner 4, Zero Light Tamil 1 |
| First video, `fintech/001` | voice recorded, a few lines being recorded again, then the final edit, then the owner's approval |
| Automatic nightly work (voice, edit, upload) | not built yet |
| Telegram, two bots | written and tested against a pretend Telegram. Older bot (`TELEGRAM_BOT_TOKEN`): finished videos only, `tools/sendvideo.py`. New bot (`ALERT_BOT_TOKEN`): daily status, warnings and the owner's orders, `tools/bot.py`, workflow **Telegram orders** |
| Owner's app (GitHub Pages) | built, `dash/`, `tools/dash.py`, `tools/health.py`, workflow **App and alerts**; starts once `DASH_PASSWORD` is in Secrets; numbers need `YT_API_KEY` |

**Nothing has been uploaded. Nothing goes public before the owner says OK to that channel's first video.**

## Next jobs, in order

1. Finish `fintech/001`, send it to the owner, correct what he asks.
2. For every new key run the workflow **Private test upload** and check that it landed on the right channel (the upload permission cannot show which channel a key belongs to) and that YouTube does not lock it.
3. Build the nightly chain: voice on Kaggle, edit on GitHub Actions, upload, Reel, `state/work.json`.
4. First videos of Galaxy Tech Corner and Wallet, then வழித்தோன்றல் and Nattu Boltu, then Zero Light Tamil. Each gets its own pictures and look.
5. The remaining 26 Galaxy Tech Corner scripts and the remaining 29 scripts of Zero Light Tamil.
6. The website, then the Jobs & Career channel.

## Channels

| Folder | Channel | Upload key | Instagram |
|---|---|---|---|
| `fintech` | Money Mastery Tamil | `YT_REFRESH_MONEY` | @moneymasterytamil, **older** Buffer account |
| `gtc` | Galaxy Tech Corner | `YT_REFRESH_GTC` | @galaxytechcorner |
| `wallet` | Wallet & Wall Street | `YT_REFRESH_WALLET` | not now |
| `vazhi` | வழித்தோன்றல் | `YT_REFRESH_VAZHI` | @vazhithondral |
| `nattu` | Nattu Boltu | `YT_REFRESH_NATTU` | @nattubolt |
| `kalam` | Zero Light Tamil | `YT_REFRESH_KALAM` | none: long videos only |

Marketing Tips Tamil is a seventh, older channel. It runs by itself from the owner's private repository `tamil-shorts`. **Do not change its main branch, schedule, stock or running jobs.**

**To add a channel:** one entry in `plan/channels.json` (id, name, `yt`, `key`, `per_day`, times …), a folder `scripts/<id>/`, optionally `plan/titles-<id>.txt`, an entry in `state/work.json`, and its key in Secrets. The app, the daily message and the alerts read that list. Also name the key in `dash.yml`, `test-upload.yml` and `tools/upload.py`.

## How one video is made

1. **Script**: `scripts/<channel>/NNN.txt`. One line = `spoken || words on screen || picture hint`. `python3 tools/lint.py <channel>` checks length and wording; `python3 tools/sums.py` recalculates the sums.
2. **Lines for the voice**: `python3 tools/voicejob.py fintech/001` writes `voice/fintech-001.json`. English words are turned into Tamil sounds by `tools/speak.py` and `tools/lexicon.txt`; it stops and names a word the list lacks. Commit and push the file.
3. **Voice**: made on Kaggle by the model IndicF5 from the owner's own voice sample. The sample and the voice job stay in the private repository, on the branch `new-channels-voice` (workflow "Kaggle job"). Start it with the input `new fintech-001 a`; collect it with `fetch fintech-001:a`. The result lands on the branch `new-channels-out`.
4. **Trim** the recorded lines into `work/fintech001/voice/<id>.wav`; listen for rushed or wrong words and record those **whole sentences** again. Never join parts of two recordings.
5. **Edit**: `python3 tools/render.py fintech/001 stills` draws one picture per line to check; `python3 tools/make.py fintech/001 2` makes the video in about 10 minutes and keeps finished pieces if it stops. After a change delete the `p*.mp4` pieces it affects.
6. **Pictures**: `art/<channel>/` with a depth map each, chosen by the words in `art/looks.json`. The 3D scenes come from Blender scripts in `art/src/`.
7. **Post**: YouTube directly; Instagram through Buffer. Every upload is marked as altered content, because the voice is AI-made.

Needs: Python 3, ffmpeg, numpy, opencv-python, Pillow with Raqm, and Blender only for new 3D pictures.

## Limits that matter

- **GitHub**: this public repository has no monthly limit on minutes. The private one has 2,000 a month, which the older channel needs. Start a voice job once and check it once, two hours later. Never check every minute.
- **Kaggle**: about 30 GPU hours a week. The older channel and all six new ones together need an estimated 20 to 24.
- **Buffer, free plan**: 3 accounts and one key per Buffer account. A new key stops the old one at once.
  - This repository's `BUFFER_API_KEY` sees @vazhithondral, @nattubolt, @galaxytechcorner.
  - @moneymasterytamil sits beside the older channel. Its Reels must be posted by a workflow on a branch of the private repository, which already has that key.

## Secrets

Names only. Values are in GitHub → Settings → Secrets and variables → Actions, and are never shown again.

- Present: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, the six `YT_REFRESH_…` keys above, `BUFFER_API_KEY`
- Still to add, or to confirm with **Check keys**: `ALERT_BOT_TOKEN`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `DASH_PASSWORD`, `OLD_REPO_READ_TOKEN` (read-only, for the older channel's numbers), `YT_API_KEY` (website)
- To check them, run the workflow **Check keys**. It prints names and results, never values.

Never ask for a password, key or token in a chat, never print one, and never revoke or reset one that exists.

## Rules that are easy to break

- Never put the voice sample, a key, or the private repository's scripts in this public repository.
- The owner's face never appears.
- Finance: education only, never a tip; say so at the start and the end. Forex only as RBI allows.
- Every fact, date and number needs a source. An old poem needs its text checked in two sources.
- வழித்தோன்றல் is pure Tamil. The other Tamil channels are everyday Tanglish, with the word next to a number in English.
- Hook first, welcome within 30 seconds. The hook is a question. "This is Jeeva" on Money Mastery Tamil, Galaxy Tech Corner and Wallet & Wall Street. End with follow and subscribe.
- Pictures, templates and movement change from video to video. YouTube does not pay for mass-made videos that all look alike.
- **Obey the owner's Telegram orders:** every automatic job asks `tools/control.py` first (paused, posting times, skipped videos, OK / redo). At the start of every session read `state/notes.json`, do what is not `done`, tell him, and mark it done. Never read messages of the older bot.
- Update `state/work.json` after every step; the daily message and the app read it. `posted` holds `{"7": {"at": "2026-12-30T07:00", "yt": "video id"}}`, `log` one line per step (`{"7": ["30 Dec 07:00 posted"]}`), `failed` a list of `{"n": 7, "stage": "voice", "why": "…"}`.

## If something stops

| Message | Meaning and cure |
|---|---|
| `invalid_grant` | the channel's upload key has ended; the owner makes a new one in OAuth Playground |
| Kaggle `queued` | both free machines are busy; look again after two hours |
| Buffer refused the key | someone made a new key; the owner stores the new one in Secrets |
| `lexicon lacks` | add the word and its Tamil sound to `tools/lexicon.txt` |
| `youtubeSignupRequired` | the key was made for a Google account without a channel; make it again and choose the channel by name |
| Video stays private on YouTube | the Google project needs YouTube's audit form |

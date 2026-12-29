# Handover: Jeeva's YouTube and Instagram channels

**ஜீவாவுக்கு:** இந்த file-ஐ Claude அல்லது ChatGPT-ல upload பண்ணி, கீழ "Prompts to copy"-ல இருக்கிற ஒண்ணை copy பண்ணி அனுப்புங்க. அது எல்லாத்தையும் புரிஞ்சுக்கிட்டு, விட்ட இடத்துல இருந்து தொடரும். Password, key எதையும் எந்த AI chat-லயும் போடாதீங்க.

**For the AI that reads this:** this file is complete on its own. If you can also open the repository https://github.com/wealthwiztamil/new-channels, read `state/work.json` and `state/notes.json` there for the newest state. Where an older note disagrees with this file, this file is right.

## Talking with the owner

- Jeeva speaks Tamil and Tanglish, often by voice typing, on his phone. Answer in simple Tamil or Tanglish: the answer first, short, no technical words.
- When he has to do something: one step at a time, with the link, and every text to copy in its own box.
- He finds one mistake and expects you to find all others of the same kind, in every channel, by yourself.
- Do not send anything unchecked. Publishing at the daily times is allowed for good (28 Dec 20:53), except the full videos of Money Mastery. Anything new in kind: show him first.
- Never ask for a password or key in the chat.

## Prompts to copy

Continue the whole work:

```
இந்த document-ஐ முழுசா படி. இது என் YouTube சேனல்களோட முழு விவரம். இதுல இருக்கிற rules எல்லாத்தையும் follow பண்ணு. "Where things stand" பார்த்து, அடுத்த வேலை என்னனு சுருக்கமா Tamil-ல சொல்லு.
```

Write one script (change the channel and the title):

```
இந்த document-ல இருக்கிற rules, script format, sample script-ஐ படி. Channel: Money Mastery Tamil. Title: (இங்க title). இந்த video-க்கு முழு script எழுது. Facts எல்லாம் official source-ல check பண்ணி, link கொடு. கடைசியில இதுக்கு 2 Shorts script-உம் எழுது: ஒண்ணு theory, ஒண்ணு calculation.
```

Correct a script:

```
இந்த document-ல இருக்கிற rules படி, கீழ இருக்கிற script-ஐ check பண்ணு. தப்பு எல்லாத்தையும் நீயே கண்டுபிடிச்சு மாத்து. என்ன மாத்தினேனு list கொடு.
```

Titles for the next month:

```
இந்த document-ல இருக்கிற title list-ஐ படி. (channel பேர்)-க்கு அடுத்த 30 titles கொடு. ஏற்கனவே இருக்கிற topic திரும்ப வரக்கூடாது.
```

## Where things stand (29 Dec 2026, 11:30)

| Part | State |
|---|---|
| Newest numbers | always `state/work.json` (this table only explains) |
| Publishing | by itself: every finished video goes to YouTube at once as **Private with its time** and becomes public at that time. Only the FULL videos of Money Mastery stay Private until he publishes them himself |
| Week until 2 Jan | numbers 1 to 6 of every channel (Galaxy 1, 2, 51, 3, 4, 5); voices run by themselves, order in `state/auto.json` |
| Look since 29 Dec | real sheet and bill side by side, arrows, living panels beside every board, 13 kinds of cuts, effects only where they fit, own upright covers for Shorts and Reels, thumbnails in six channel styles (PLAN.md, last part) |
| Pictures | Cloudflare draws about 115 a day, new at 05:30 IST; Nattu, Vazhi and Zero Light videos wait for their own pictures (`tools/complete.py`) |
| Marketing Tips Tamil | runs by itself, see `docs/6-marketing-tips.md`; its finished Shorts also go to YouTube as Private with time, 15 a day at 15:53 |
| Limits | app, More, Limits; warnings on Telegram at 85 % |
| Owner's app | https://wealthwiztamil.github.io/new-channels/ (password); the APK carries the whole project without keys |

**His words for the state of a video (29 Dec), used in the app and on Telegram:** *Posted* = public. *Ready* = on YouTube as Private with its time. *Editing now*, *Editing pending* = voice finished, waits. *Voice running now*. *Voice pending* = only the script exists.

## Next jobs, in order

1. Look at the first videos in the new style (4 of every channel) and their thumbnails; repair real mistakes only.
2. Scripts for January, Money Mastery first: week plan in PLAN.md (Mon, Wed, Fri NISM; Tue, Thu, Sat share market; Sunday 100 questions); full videos at least 6 minutes, share market 12; his OK on `plan/titles-next.txt`.
3. Every new batch brings at least one new live table, pair or panel.
4. Instagram for Wallet (both Buffer accounts are full); automatic reply to comments; website; answer PDFs; books.

## Channels

| Folder | Channel | Upload key | Instagram |
|---|---|---|---|
| `fintech` | Money Mastery Tamil | `YT_REFRESH_MONEY` | @moneymasterytamil, **older** Buffer account |
| `gtc` | Galaxy Tech Corner | `YT_REFRESH_GTC` | @galaxytechcorner |
| `wallet` | Wallet & Wall Street | `YT_REFRESH_WALLET` | not now |
| `vazhi` | வழித்தோன்றல் | `YT_REFRESH_VAZHI` | @vazhithondral |
| `nattu` | Nattu Boltu | `YT_REFRESH_NATTU` | @nattubolt |
| `kalam` | Zero Light Tamil | `YT_REFRESH_KALAM` | @zerolighttamil, **older** Buffer account |

Marketing Tips Tamil is a seventh, older channel. It runs by itself from the owner's private repository `tamil-shorts`. **Do not change its main branch, schedule, stock or running jobs.**

Posting times (IST), long video / Short and Reel: Money Mastery 07:00 / 13:00; Vazhithondral 06:00 / 18:00; Wallet 18:30 / 05:30; Nattu Boltu 17:00 / 12:00; Galaxy 10:00 / 20:00; Zero Light 21:00 / 12:30.

**To add a channel:** one entry in `plan/channels.json` (id, name, `yt`, `key`, `per_day`, times …), a folder `scripts/<id>/`, optionally `plan/titles-<id>.txt`, an entry in `state/work.json`, and its key in Secrets. The app, the daily message and the alerts read that list. Also name the key in `dash.yml`, `test-upload.yml` and `tools/upload.py`.


## Rules for every video

**Order:** 1. Hook: a QUESTION the viewer is asking himself. 2. "வாங்க, எப்படின்னு பாக்கலாம்". 3. Logo, 2 to 3 seconds. 4. Welcome. "This is Jeeva, welcome to …" on Money Mastery Tamil, Galaxy Tech Corner and Wallet & Wall Street; only "Welcome to …" on the others; Vazhithondral in Tamil. 5. What is new today. 6. The subject. 7. The common ending. All of 1 to 4 within 30 seconds. The order of the opening is the same in every video of every channel: the whole welcome line is spoken and written, then the logo comes with that channel's own sound.

**Ending of a long video, 5 to 10 seconds in all:** like, share with friends, "next video-ல உங்களுக்கு என்ன வேணும்? Comment-ல சொல்லுங்க", subscribe, thank you. Important and how-to videos (all of Galaxy Tech Corner) also: save it, it will help in future. Vazhithondral says all this in pure Tamil, Wallet in English.

**Faint name:** the channel's name stands very faintly in the exact centre of every video and Short.

**Length:** Money Mastery 10 to 12 minutes a chapter, as many chapters as a unit needs; the others 7 to 8; Zero Light about 10.

**Speech**

- Everyday Tanglish, like a friend explaining. Vazhithondral: pure Tamil. Wallet: American English.
- A number and the word beside it are in English: "4 things", not "4 விஷயங்கள்". Then "Number 1, goal", "Number 2, brain". The same for percent, dates, days, months, marks, increase and decrease.
- Say what the 4 things are before explaining them; about one second of silence after "4 things" and between them.
- A contrast is one sentence: "67 questions correct-ஆ போட்டும், ரவி fail ஆகிட்டார்". Never "67. Fail."

**Words on screen:** short, in Tamil; English only for finance or technical words that everybody uses. Wallet: English. Vazhithondral: Tamil only.

**Pictures:** realistic, moving, 3D; a new design for every video, never one template. No half dark, half picture screen. A laptop faces the person who uses it. Rooms have big screens with live charts. The owner's face never appears.

**Shorts and Reels:** at least 1 minute (60 to 75 seconds), upright. Never the opening of the video and no welcome. Start at the most important moment in the middle, stop before the answer, then send the viewer on: "முழுசா பார்க்கணும்னா, full video-வை click பண்ணுங்க. Follow பண்ணுங்க." Then: like, comment if you want more like this, share with friends; for how-to videos also save it. Do not promise a link for a comment until the automatic Instagram reply works; say "link bio-ல இருக்கு".

**Facts:** every fact, date and number needs a source, official first. Calculate every sum again. A poem's text is checked in two sources.

## Rules for each channel

**Money Mastery Tamil.** Lessons for the NISM exams, good enough to study from (the owner studies from them himself). Order: V-A, then VIII, then XV, then market basics, investment, trading, SIP, insurance, commodity, forex, world markets, crypto. Every lesson: a story from daily life, the rule, a calculation on a calculator, practice questions, a recap. Say at the start and the end that it is education only. Never a tip or a recommendation. Forex only as RBI allows. Say once: "Official book, syllabus, registration links எல்லாம் description-ல இருக்கு". Two Shorts a day from that day's video: one theory, one calculation.

**Galaxy Tech Corner.** AI, websites and automation for small businesses. Flow: a shop's problem, then the real screen while the thing is built, then before and after. Ends with the company's services and galaxytechcorner.com.

**Wallet & Wall Street.** For the USA: cards, credit score, insurance, mortgage, retirement. Entirely in English, American figures and rules, official US sources. Education only.

**வழித்தோன்றல் (Vazhithondral).** Old Tamil poems. No English word, spoken or written; numbers as நான்கு, முதல், இரண்டாம். Flow: question, welcome, the FULL poem appearing line by line on a stone inscription or palm leaf, the meaning, the old words, a small story, three lessons for today. Old-time pictures for the poem, today's pictures only in the part about today.

**Nattu Boltu.** How things work, from a bike engine to a tomato. No dolls, no lists. The real-looking object, cut open, one part at a time, slow motion, what goes wrong and how to look after it.

**Zero Light Tamil.** Deep sea, space and mysteries, told as a documentary with real footage (NASA, NOAA, Pixabay). Not a history channel. The question is asked at the start and answered at the end. Always separate what is known, what is a theory and what is open. Never invent a mystery.

## The Mutual Fund exam course (NISM Series V-A)

Official words: *Module* is the whole exam, *Unit* one part of the syllabus. Our videos: "Unit 1 Chapter 1", "Unit 1 Chapter 2" when a unit needs several.

| Videos | Unit | Marks |
|---|---|---|
| 1-3 | The three exams, registration and study plan, common topics | |
| 4-8 | 1 Investment Landscape | 8 |
| 9-12 | 2 Concept and Role of a Mutual Fund | 6 |
| 13 | 3 Legal Structure | 4 |
| 14-15 | 4 Legal and Regulatory Framework | 10 |
| 16-18 | 5 Scheme Related Information | 10 |
| 19-21 | 6 Fund Distribution and Channel Management | 6 |
| 22-26 | 7 NAV, Total Expense Ratio and Pricing | 8 |
| 27-30 | 8 Taxation, and a test on units 1 to 8 | 4 |
| 31-35 | 9 Investor Services | 15 |
| 36-38 | 10 Risk, Return and Performance of Funds | 7 |
| 39-41 | 11 Mutual Fund Scheme Performance | 7 |
| 42-46 | 12 Mutual Fund Scheme Selection | 15 |
| 47-48 | Two full mock tests | |

Exam: 100 questions, 2 hours, 50 to pass, no negative marks. Check the marks and the rules on the official pages again before recording. The official links are in `plan/links-fintech.txt`; NISM's own book may not be uploaded, only linked.

## Script format

One text file per video. A line is one spoken sentence: `spoken || words on screen || picture hint`.

```
# title: …
# desc: …
# short: 41-48            (the lines of the Short: from the middle)
# src: official link ; second link
[Name of the scene | what the picture shows]
Spoken sentence. || Words on screen || big
(gap)                     (one second of silence)
```

Picture hints: `big` one large phrase, `list:2` second line of a list, `flow` a chain with arrows, `calc:33*0.25=8.25` the calculator, `warn`, `tick`, `poem`.

Before a script is ready: read it aloud; look for every number with a Tamil word beside it; for bare facts without a joining word; for English in Vazhithondral; check sums, sources, hook, welcome, ending. In the repository: `python3 tools/lint.py`, `tools/sums.py`, `tools/count_words.py`.

## How one video is made

1. **Script**: `scripts/<channel>/NNN.txt`. One line = `spoken || words on screen || picture hint`. `python3 tools/lint.py <channel>` checks length and wording; `python3 tools/sums.py` recalculates the sums.
2. **Lines for the voice**: `python3 tools/voicejob.py fintech/001` writes `voice/fintech-001.json`. English words are turned into Tamil sounds by `tools/speak.py` and `tools/lexicon.txt`; it stops and names a word the list lacks. Commit and push the file.
3. **Voice**: made on Kaggle by the model IndicF5 from the owner's own voice sample. The sample and the voice job stay in the private repository, on the branch `new-channels-voice` (workflow "Kaggle job"). Start it with the input `new fintech-001 a`; collect it with `fetch fintech-001:a`. The result lands on the branch `new-channels-out`.
4. **Trim** the recorded lines into `work/fintech001/voice/<id>.wav`; listen for rushed or wrong words and record those **whole sentences** again. Never join parts of two recordings.
5. **Edit**: the engine is on the branch `engine`, folder `v3/` (https://github.com/wealthwiztamil/new-channels/tree/engine). `bash cloud.sh gtc/004 out.mp4` makes a full video, `cuts/gtc004` a Short: auto.py chooses the pictures and scenes from the script, k2 to k13.js draw, thumbx.py draws thumbnails, tallx.py upright covers. On GitHub all this is the workflow `make.yml`; `chain.yml` starts it every hour for each video whose voice is complete.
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

- Present and tested: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, the `YT_REFRESH_…` keys above and `YT_REFRESH_NANBAN` (stored only, nothing posts with it), `YT_API_KEY`, `BUFFER_API_KEY`, `ALERT_BOT_TOKEN`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `DASH_PASSWORD`, `OLD_REPO_READ_TOKEN` (contents read, Actions write), `PIXABAY_API_KEY`
- To check them, run the workflow **Check keys**. It prints names and results, never values.

Never ask for a password, key or token in a chat, never print one, and never revoke or reset one that exists.

## Accounts the owner keeps

Google accounts of the six channels, Google Cloud project (upload permission, "In production"), GitHub `wealthwiztamil`, Kaggle, two Buffer accounts, Telegram (two bots), Claude. He keeps passwords himself. His record of accounts and the two setup guides (Tamil and English) are in his Claude account.

Logos of all six channels: `art/logos/`. Each channel has its own 2.5 second logo opening.

Private repository `tamil-shorts` (his older channel Marketing Tips Tamil) must stay private: it holds his voice sample. Never touch its main branch, schedule or running jobs.

## Rules that are easy to break

- Never put the voice sample, a key, or the private repository's scripts in a public place.
- **Obey the owner's Telegram orders:** at the start of every session read `state/notes.json`, do what is not `done`, tell him, mark it done. Never read messages of the older bot.
- Update `state/work.json` after every step; the daily message and the app read it. `posted` holds `{"7": {"at": "2026-12-30T07:00", "yt": "video id"}}`, `log` one line per step, `failed` a list of `{"n": 7, "stage": "voice", "why": "…"}`.
- YouTube does not pay for mass-made videos that all look alike: change pictures, flow and words every time. Mark uploads as altered content, because the voice is AI-made from his own voice.

## If something stops

| Message | Meaning and cure |
|---|---|
| `invalid_grant` | the channel's upload key has ended; the owner makes a new one in OAuth Playground |
| Kaggle `queued` | both free machines are busy; look again after two hours |
| Buffer refused the key | someone made a new key; the owner stores the new one in Secrets |
| `lexicon lacks` | add the word and its Tamil sound to `tools/lexicon.txt` |
| `youtubeSignupRequired` | the key was made for a Google account without a channel; make it again and choose the channel by name |
| Video stays private on YouTube | the Google project needs YouTube's audit form |

## What was done so far

- 23-26 Dec: samples with his cloned voice; the older channel's stock; first plans.
- 27 Dec morning: this repository, 120 scripts, upload keys, Buffer, guides in two languages, the skill file.
- 27 Dec afternoon: private test uploads right on six channels; Telegram bot with voice orders; the app; 50 titles per channel.
- 27 Dec 15:00: the first template rejected; new samples in the 3D style; realistic rooms with live charts; cut-open engine; stone and palm leaf; 162 script lines corrected for numbers; units 9 to 12 added to the exam plan.
- 28 Dec 00:25: the owner asked that every finished video of every channel goes public by itself, day or night, until 2 January (`state/control.json` "auto"). `tools/check_video.py` checks length, sound, black and frozen picture first. After 2 January his OK is needed again. `nightly.yml` starts voices four times a day; `scenes.yml` draws the pictures. First voices are to be collected on 28 Dec 04:45: `fetch b1:b1 b2:b2 b3:b3 b4:b4 b5:b5 end1:e1`.

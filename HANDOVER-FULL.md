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


# All titles

Money Mastery 1-30, Vazhithondral 1-30, Wallet 1-30, Nattu Boltu 1-30, Galaxy 1-4 and Zero Light 1 have a script.


## Titles: Money Mastery Tamil

1. 67 மார்க் எடுத்தும் FAIL! | 3 NISM Exams Explained in Tamil
2. NISM Exam Register பண்றது எப்படி? + 30 Days Study Plan | Tamil
3. ஒரு முறை படிச்சா 3 Exams-க்கும் Use ஆகும்! 5 Common Topics | NISM
4. பணம் சேமிச்சா ஏழை ஆகிடுவீங்களா? Saving vs Investment | NISM V-A
5. Gold, Land, FD, Share: எது Best? | Asset Classes | NISM V-A
6. உங்க பணத்தை திருடுற 7 திருடர்கள்! | Investment Risks | NISM V-A
7. பணத்துக்கு பெரிய எதிரி உங்க மூளை தான்! 8 Biases + Risk Profile | NISM V-A
8. 100 ரூபாயை எப்படி பிரிக்கிறது? Asset Allocation + 12 Practice Questions | NISM V-A Complete
9. Mutual Fund-னா உண்மையில என்ன? 10 நண்பர்கள், ஒரு பலாப்பழம்! | NISM V-A
10. Open, Close, Active, Passive: எந்த Fund எதுக்கு? | NISM V-A
11. 13 Equity Funds ஒரே கதையில்! Large, Mid, Small, Flexi, ELSS | NISM V-A
12. Debt, Hybrid, Life Cycle Funds + 12 Practice Questions | NISM V-A Complete
13. AMC ஓடிட்டா உங்க பணம் என்ன ஆகும்? 5 காவலர்கள்! | NISM V-A
14. உங்க பணம் வர லேட் ஆனா 15% வட்டி! Mutual Fund-ல உங்க 8 உரிமைகள் | NISM V-A
15. ஒரே Share-ல எல்லா பணமும் போட முடியாது! ஏன்? | NISM V-A
16. 200 பக்க Document-ஐ 10 Minutes-ல படிக்கிறது எப்படி? | NISM V-A
17. 10 Rupees NFO Cheap-ஆ? இந்த Trap-ல மாட்டாதீங்க! | NISM V-A
18. 20 Questions-ல எத்தனை? NISM V-A Full Practice Test
19. Mutual Fund Distributor-க்கு எவ்வளவு வருமானம்? | NISM V-A
20. 68 வயசு தாத்தாவோட 10 Lakh. யார் தப்பு? | NISM V-A
21. Distributor Exam: 20 Questions, 4 Customers | NISM V-A Practice
22. இரவு 11 மணிக்குள்ள ஒரு கணக்கு! NAV எப்படி வருது? | NISM V-A
23. 2:59 PM vs 3:01 PM. 2 Minutes-ல விலை மாறும்! | NISM V-A
24. TER போச்சு, BER வந்துச்சு! 1% Fee உங்க பணத்துல எவ்வளவு? | NISM V-A
25. ஒரு அழுகின தக்காளி, மொத்த கூடையும் போச்சா? Side Pocket | NISM V-A
26. Calculator எடுங்க! 20 Calculation Test | NISM V-A Practice
27. சில நாள் பொறுமை, 38,125 Rupees மிச்சம்! | NISM V-A
28. Debt, Gold, Hybrid Fund Tax: ஒரே Lakh லாபம், 3 வேற Tax! | NISM V-A
29. மாசம் 10,000 வேணும். IDCW-ஆ, SWP-யா? | NISM V-A
30. 8 Units, 30 Questions, ஒரே Video! NISM V-A Grand Test
31. Form-ல ஒரே ஒரு Mistake, SIP Reject! KYC, Application | NISM V-A
32. Purchase, Redemption, Switch: உங்க பணம் எப்போ வரும்? | NISM V-A
33. SIP, STP, SWP: 3 பேர், 3 வேலை! | NISM V-A
34. Nominee இல்லனா பணம் யாருக்கு? Joint, Minor, Nominee | NISM V-A
35. Investor Services: 20 Practice Questions | NISM V-A Practice
36. Fund விலை ஏன் ஏறி இறங்குது? Risk Types | NISM V-A
37. 20% Return உண்மையா? Absolute, CAGR, XIRR Calculation | NISM V-A
38. Standard Deviation, Beta, Sharpe: பயமுறுத்துற பேர், Easy அர்த்தம்! | NISM V-A
39. உங்க Fund Pass-ஆ, Fail-ஆ? Benchmark, PRI vs TRI | NISM V-A
40. Alpha, Tracking Error: Fund Manager நல்லா விளையாடினாரா? | NISM V-A
41. Risk, Return, Performance: 20 Calculation Test | NISM V-A Practice
42. 25 வயசு மீனா, 60 வயசு தாத்தா: யாருக்கு எந்த Fund? | NISM V-A
43. ஒரு Fund-ஐ Select பண்ண 7 Checks | NISM V-A
44. Direct vs Regular, Growth vs IDCW: எது யாருக்கு? | NISM V-A
45. Fund Select பண்ணும்போது 6 Mistakes | NISM V-A
46. Scheme Selection: 5 Families, 20 Questions | NISM V-A Practice
47. 100 Questions Full Mock Test 1: Pass ஆவீங்களா? | NISM V-A
48. 100 Questions Full Mock Test 2 + Last Day Revision | NISM V-A
49. Derivative-னா என்ன? தக்காளி வியாபாரி ஒப்பந்தம் | NISM VIII
50. Hedger, Speculator, Arbitrageur: 3 பேர், ஒரே Market | NISM VIII
51. Nifty 50 எப்படி கணக்கு போடுறாங்க? Index Basics | NISM VIII
52. Futures-னா என்ன? இன்னைக்கு விலை, அப்புறம் Delivery | NISM VIII
53. Margin, Mark to Market: தினமும் காசு ஏன் குறையுது? | NISM VIII
54. Spot, Basis, Cost of Carry: Futures விலை Calculation | NISM VIII
55. Futures வச்சு Hedge பண்றது எப்படி? Beta Calculation | NISM VIII
56. Call, Put: Token Advance கொடுத்த கதை | Options NISM VIII
57. Option வாங்குறவர், விக்கிறவர்: யாருக்கு எவ்வளவு Risk? | NISM VIII
58. ITM, ATM, OTM: ஒரே Picture-ல | NISM VIII
59. Premium ஏன் தினமும் கரையுது? Time Value | NISM VIII
60. Delta, Gamma, Theta, Vega: 4 Greeks எளிமையா | NISM VIII
61. Bull Spread, Bear Spread: லாபம், நஷ்டம் Calculation | NISM VIII
62. Straddle, Strangle: எந்த பக்கம் போனாலும்? | NISM VIII
63. Covered Call, Protective Put, Collar | NISM VIII
64. Order போட்டா உள்ள என்ன நடக்குது? Trading System | NISM VIII
65. SPAN, Exposure Margin, Settlement | NISM VIII
66. F&O-ல SEBI-யோட முக்கிய Rules | NISM VIII
67. F&O Tax, Accounting: Business Income-ஆ? | NISM VIII
68. Customer-க்கு F&O விக்கும்போது பண்ணக்கூடாதது | NISM VIII
69. Payoff Calculation 20: Paper, Pen எடுங்க | NISM VIII Practice
70. 100 Questions Grand Test: Equity Derivatives | NISM VIII
71. Research Analyst யாரு? என்ன வேலை, என்ன பொறுப்பு | NISM XV
72. Share Market உள்ள யார் யார் இருக்காங்க? | NISM XV
73. Face Value, Book Value, Market Value: 3 விலை, ஒரே Share! | NISM XV
74. Bond Price ஏறினா Yield ஏன் இறங்குது? | NISM XV
75. Top-down, Bottom-up: ஒரு Company-ஐ எங்க இருந்து பார்க்கணும்? | NISM XV
76. GDP, Inflation, Repo Rate: உங்க Share-ஐ எப்படி தொடுது? | NISM XV
77. நல்ல Company, தப்பான Industry! Porter's 5 Forces | NISM XV
78. Company-ஐ Check பண்ண 10 கேள்விகள் | NISM XV
79. Balance Sheet-ஐ 10 நிமிஷத்துல படிக்கலாம் | NISM XV
80. லாபம் இருக்கு, காசு இல்ல! Cash Flow ரகசியம் | NISM XV
81. 12 Ratios, ஒரே ஒரு கடை Example | NISM XV
82. Bonus, Split, Rights: உங்க பணம் உண்மையில கூடுதா? | NISM XV
83. P/E 10 Cheap-ஆ, 50 Costly-யா? | Valuation NISM XV
84. ஒரு Company-ஓட உண்மையான விலை என்ன? DCF எளிமையா | Valuation NISM XV
85. Candle, Support, Resistance: Technical Analysis Basics | NISM XV
86. Moving Average, RSI, Volume: எதை எப்போ பார்க்கணும்? | NISM XV
87. Return 20%, ஆனா Risk எவ்வளவு? Beta, Standard Deviation | NISM XV
88. நல்ல Research Report எப்படி இருக்கும்? | NISM XV
89. Research Analyst பண்ணக்கூடாத 7 விஷயங்கள் | SEBI Rules | NISM XV
90. 100 Marks Grand Test: Research Analyst Exam | NISM XV Practice
91. Stock Market-னா என்ன? டீக்கடை Partnership கதை | Market Basics
92. Company ஏன் Share விக்குது? IPO | Market Basics
93. NSE, BSE, Broker, Demat: யார் என்ன பண்றாங்க? | Market Basics
94. Demat Account திறக்கும்போது பாக்க வேண்டியது | Market Basics
95. Market Order, Limit Order, Stop Loss | Market Basics
96. Large Cap, Mid Cap, Small Cap | Market Basics
97. Dividend, Bonus, Split: பணம் கூடுதா? | Market Basics
98. Investment-னா என்ன? Trading-னா என்ன? | வித்தியாசம்
99. Intraday-னா என்ன? ஒரே நாள்ல வாங்கி விக்கிறது | Trading
100. Intraday-ல நிறைய பேர் ஏன் பணம் இழக்குறாங்க? SEBI Data | Trading
101. Day Trading Charges: லாபம் வந்தும் நஷ்டம்? | Trading
102. Swing Trading-னா என்ன? | Trading
103. Risk Management: ஒரு Trade-ல எவ்வளவு இழக்கலாம்? | Trading
104. Candlestick எப்படி படிக்கிறது? | Trading
105. Trading Tax: Intraday, Delivery, F&O | Trading
106. Long Term Investing: Compounding Calculation | Investment
107. ஒரு Company-ஐ வாங்குறதுக்கு முன்னாடி 8 Checks | Investment
108. SIP-னா என்ன? மாசம் 1000-ல இருந்து | Mutual Fund
109. SIP vs Lump Sum: 10 வருஷ Calculation | Mutual Fund
110. Index Fund, ETF: எது எளிமை? | Mutual Fund
111. Emergency Fund: Investment-க்கு முன்னாடி இது | Money
112. Insurance-னா என்ன? Investment இல்ல! | Insurance
113. Term Insurance: எவ்வளவு Cover வேணும்? | Insurance
114. Health Insurance: Claim ஏன் Reject ஆகுது? | Insurance
115. PPF, EPF, NPS: எது எதுக்கு? | Government Schemes
116. Bond, FD, RBI Retail Direct | Fixed Income
117. Commodity-னா என்ன? Gold, Crude, மஞ்சள் | Commodity
118. MCX, NCDEX: Commodity Trading எப்படி நடக்குது? | Commodity
119. Commodity-ல Investment: Gold ETF, SGB, Silver | Commodity
120. Commodity Futures Margin, Risk | Commodity
121. Forex-னா என்ன? Dollar ஏன் ஏறுது? | Forex
122. இந்தியாவுல இருந்து Forex: எது Legal, எது இல்ல? RBI List | Forex
123. Forex App மோசடி: 5 அடையாளம் | Forex
124. USD INR Futures: NSE-ல எப்படி நடக்குது? | Forex
125. இந்தியாவுல இருந்து US Share வாங்கலாமா? LRS | World Market
126. வெளிநாட்டு Share Tax, TCS, Schedule FA | World Market
127. US, Japan, London Market: நேரம், Index | World Market
128. GIFT City-னா என்ன? | World Market
129. Crypto-னா என்ன? Blockchain ஒரு கணக்கு நோட்டு | Crypto
130. Crypto இந்தியாவுல Legal-ஆ? RBI, SEBI, FIU யார் என்ன சொல்றாங்க? | Crypto
131. FIU-ல Register ஆன Exchange-ஆனு எப்படி Check பண்றது? | Crypto
132. Crypto Investment vs Trading: Risk என்ன? | Crypto
133. Crypto Tax: 30%, 1% TDS Calculation | Crypto
134. Crypto Wallet, Key: தொலைஞ்சா என்ன ஆகும்? | Crypto
135. Crypto மோசடி: 7 அடையாளம் | Crypto


## Titles: Galaxy Tech Corner

1. AI Agent-னா என்ன? டீக்கடை Example-ல புரிஞ்சுக்கோங்க | Chatbot vs AI Agent Tamil
2. ஒரே நாள்ல ஒரு Website! AI வச்சு எப்படி பண்றது? | Tamil
3. நீங்க தூங்கும்போதும் Reply போகும்! WhatsApp Auto Reply Setup | Tamil
4. Bill, Quotation ஒரே Click-ல! Google Sheet போதும் | Tamil
5. Instagram Comment-க்கு தானா Reply + DM | Setup Tamil
6. ChatGPT, Claude, Gemini: உங்க வேலைக்கு எது? | Tamil
7. Shorts Automation எப்படி? Step by Step | Tamil
8. Notebook-ல Customer List எழுதுறீங்களா? CRM ஏன் வேணும்? | Tamil
9. n8n-ல உங்க First Automation | Beginners Tamil
10. Phone எடுத்துப் பேசுற AI! Voice Assistant எப்படி Work ஆகுது? | Tamil
11. Google Maps-ல உங்க கடை வரலையா? Business Profile Setup | Tamil
12. Domain, Hosting, Business Email: எது முதல்ல வாங்கணும்? | Tamil
13. Website இருக்கு, Enquiry வரல! 5 தப்புகள் | Landing Page Tamil
14. Lead வந்துச்சு, Reply பண்ண மறந்துட்டீங்க! Follow-up Automation | Tamil
15. Phone பண்ணாமலே Appointment! Booking System Setup | Tamil
16. Website-ல Payment வாங்குறது எப்படி? Safe-ஆ | Tamil
17. Attendance, Leave: ஒரு Form, ஒரு Sheet போதும் | Tamil
18. Laptop போச்சுனா Data-வும் போச்சா? 3 Copy Rule | Backup Tamil
19. App-ஆ, Website-ஆ? முதல்ல எதுல பணம் போடணும்? | Tamil
20. AI Agent தப்பா பதில் சொன்னா? Launch-க்கு முன்னாடி 7 Tests | Tamil
21. AI உங்களுக்கு சரியா பதில் தரலையா? Prompt தான் காரணம் | Tamil
22. Stock தீர்றதுக்கு முன்னாடியே Message! Reorder Alert | Tamil
23. Google Review கேக்க கூச்சமா? Automation கேக்கும் | Tamil
24. 30 நாள் Social Media Posts, 1 மணி நேரத்துல | AI Tamil
25. பாக்கி பணம் கேக்கணுமா? Invoice Reminder Automation | Tamil
26. உங்க Website-ல ஒரு Chatbot: எப்படி, எவ்வளவு? | Tamil
27. Website-க்கு எவ்வளவு ஆகும்? Quotation உள்ள என்ன இருக்கு | Tamil
28. Tuition Centre-க்கு AI: Fees, Attendance, Parents Message | Tamil
29. Clinic, Hotel-க்கு AI: Reception வேலை பாதி ஆகுமா? | Tamil
30. 90 நாள்ல உங்க Business Automation: முழு Plan | Tamil
31. Voice Note-ஐ எழுத்தா மாத்துற AI: உங்க Meeting Notes Ready | Tamil
32. Customer Data-வை AI-க்கு கொடுக்கலாமா? 5 Rules | Tamil
33. Excel-ல AI: 2 மணி நேர வேலை 5 நிமிஷத்துல | Tamil
34. Logo, Poster-ஐ AI-ல பண்ணலாமா? Copyright பிரச்சனை வருமா? | Tamil
35. உங்க Website ஏன் Slow? 5 காரணங்கள் | Tamil
36. Google-ல First Page: SEO-னா உண்மையில என்ன? | Tamil
37. Email-க்கு AI பதில் எழுதட்டும், நீங்க Check பண்ணுங்க | Tamil
38. WhatsApp Catalog-ல இருந்து Order, Bill வரைக்கும் Automation | Tamil
39. Android App பண்ண எவ்வளவு ஆகும்? உள்ள என்ன இருக்கு | Tamil
40. AI Voice, AI Photo: போலியை எப்படி கண்டுபிடிக்கிறது? | Tamil
41. உங்க Business-க்கு Dashboard: ஒரே Page-ல எல்லா Number-ம் | Tamil
42. Restaurant-க்கு QR Menu + Order System | Tamil
43. Real Estate Lead-ஐ விடாம பிடிக்கிற Automation | Tamil
44. Password தொலைஞ்சா Business நிக்குமா? Security Checklist | Tamil
45. n8n, Make, Zapier: எது உங்களுக்கு? | Tamil
46. AI-க்கு உங்க Company-ஐ சொல்லிக் கொடுங்க: Knowledge Base | Tamil
47. IoT-னா என்ன? கடையோட Fridge-ஐ Phone-ல பாருங்க | Tamil
48. Staff-க்கு வேலை பிரிச்சு கொடுக்கிற Bot | Tamil
49. ERP-னா என்ன? சின்ன Factory-க்கு தேவையா? | Tamil
50. AI Project தோத்துப் போக 5 காரணங்கள் | Tamil
51. API Key-னா என்ன? ஏன் யார் கிட்டயும் கொடுக்கக்கூடாது? | வீட்டுச் சாவி Example | Tamil
52. GitHub-னா என்ன? Private vs Public: எது எப்போ? | Tamil
53. OTP, Password, API Key, Token: எது எதுக்கு? | Tamil
54. API Key வெளிய போயிடுச்சா? முதல் 10 நிமிஷத்துல பண்ண வேண்டியது | Tamil
55. Email, Password இல்லாமலே உங்க Channel-ல Video போட முடியுமா? Token ரகசியம் | Safety Tamil
56. உங்க Telegram Bot-ஐ வேற ஒருத்தர் பேச வச்சா? Bot Token Safety | Tamil
57. AI App 1 நாள்ல ரெடி! ஆனா Launch பண்ணலாமா? 10 Checks | Tamil
58. உங்க Hospital Phone-ஐ AI எடுத்து Appointment போடும்: Tamil Voice Agent | Tamil
59. Claude-ல பண்ண Website ஏன் சாதாரணமா இருக்கு? Design Skill Setup | Tamil
60. Login, OTP, Role: ஒரு App-ல யாருக்கு எது தெரியணும்? | Tamil
61. Payment வந்துச்சு, Order வரல! Payment Fail ஆனா என்ன பண்ணணும்? | Tamil
62. AI உங்க App-ஐ Copy பண்ணுமா? Code-ஐ பாதுகாக்க வழிகள் | Tamil
63. Comment பண்ணா Link DM-ல வரும்: அது எப்படி வேலை செய்யுது? | Tamil
64. Meta Ads: Target பண்ணாத ஊர்ல இருந்து Call வருதா? | Tamil
65. Instagram-ல எந்த நேரத்துல Post போடணும்? உங்க Account-லயே பாருங்க | Tamil
66. College-ல இருந்தே Website பண்ணி சம்பாதிக்கலாமா? உண்மையான கணக்கு | Tamil
67. App-க்கு Backup, Rollback: தப்பானா பழைய நிலைக்கு எப்படி போறது? | Tamil


## Titles: Wallet & Wall Street

1. Full Coverage Isn't Full: The Deductible Math on Your Car Insurance
2. The Minimum Payment Trap: $2,000 Can Follow You for 11 Years
3. Your Credit Score: 5 Ingredients, and the One People Get Wrong
4. Term vs Whole Life: What the Extra $4,000 a Year Really Buys
5. Emergency Fund: Why "3 to 6 Months" Is the Wrong First Question
6. 15 vs 30 Year Mortgage: The $241,000 Question
7. Renters Insurance: Your Landlord's Policy Covers Everything Except You
8. APR vs APY: The Bank Shows You Whichever Looks Better
9. The 401(k) Match: Don't Leave Part of Your Salary Behind
10. Balance Transfers: When a $150 Fee Saves You $700
11. Home Insurance: The $90,000 Gap Hiding in a "Fully Insured" House
12. 5 Health Plan Words That Decide Your Bill
13. Umbrella Insurance: $1 Million of Protection, and Who Actually Needs It
14. 48 or 72 Month Car Loan? The Upside Down Trap
15. Roth vs Traditional: Tax the Seed or the Harvest?
16. The HSA: Three Tax Breaks, and Why Some People Never Spend It
17. The 1% Fee That Can Cost More Than a House
18. He Saved $303 a Month and Lost $16,000. The Refinance Trap
19. Someone Opened a Credit Card in My Name. The Free 10 Minute Lock
20. "Don't Take the Raise, You'll Lose Money!" The Tax Bracket Myth
21. A $4,200 Hospital Bill, One Phone Call, a Different Number
22. The College Account That Can Become a Retirement Account
23. "Guaranteed Income for Life." Read Page 19 First
24. His Ex-Wife Got Everything. One Forgotten Form
25. Your Biggest Asset Isn't Your House. It's You
26. Fixed Mortgage, But the Payment Went Up $200. Why?
27. Your Car is Gone, and You Still Owe $4,000. Gap Insurance Explained
28. How Much Life Insurance Do You Really Need? Build Your Number
29. Snowball vs Avalanche: Same Debt, Two Friends, Who Wins?
30. One Hour a Year: The Money Check-Up That Catches Everything
31. Sinking Funds: Why Christmas Shouldn't Go on a Credit Card
32. The $35 Overdraft: How One Coffee Turns Into Four Fees
33. Renting vs Buying: The Number Both Sides Leave Out
34. PMI: The Monthly Fee You Can Ask Your Lender to Drop
35. Actual Cash Value: Why Your 10 Year Old Roof Is Worth Half
36. Uninsured Drivers: Who Pays When They Hit You?
37. Your First Paycheck Is Smaller Than You Expected. Line by Line
38. W-4 Mistakes: Big Refund, or a Bill in April?
39. Traditional IRA, Roth IRA, 401(k): Which One First?
40. Dollar Cost Averaging: What Happens If You Invest at the Worst Time
41. CDs vs High Yield Savings: Where Should Idle Cash Sit?
42. Buy Now, Pay Later: Four Easy Payments, One Hidden Problem
43. Medical Debt and Your Credit: What Can and Can't Hurt You
44. Co-Signing a Loan: You Don't Get the Car, You Get the Debt
45. Out of Network: The Bill Nobody Warned You About
46. Deductible vs Out of Pocket Max: The Year Everything Goes Wrong
47. Social Security at 62, 67 or 70: The Break-Even Age
48. Leaving a Job? 4 Things You Can Do With Your Old 401(k)
49. Whole House Flood Myth: What Home Insurance Never Covers
50. The 50/30/20 Budget Doesn't Fit Everyone. Build Yours in 10 Minutes


## Titles: வழித்தோன்றல்

1. யாதும் ஊரே யாவரும் கேளிர்: முழுப் பாடலும் பொருளும் | புறநானூறு
2. கனி இருக்க ஏன் காய்? | ஒரு குறள், ஒரு வாழ்க்கைப் பாடம்
3. செம்புலப் பெயல் நீர் போல: இரண்டு மனங்கள் கலப்பது எப்படி? | குறுந்தொகை
4. எது உண்மையான அழகு? | நாலடியார் சொல்லும் பதில்
5. எண்ணித் துணிக கருமம்: முடிவு எடுப்பது எப்படி? | திருக்குறள்
6. நன்றி மறப்பது நன்றன்று: எதை மறக்க வேண்டும்? எதை மறக்கக் கூடாது?
7. உலகம் ஏன் இன்னும் இருக்கிறது? | உண்டால் அம்ம இவ்வுலகம் | புறநானூறு
8. தாமரைத் தேன் போன்ற நட்பு: நம்பிக்கை எப்படி உருவாகிறது? | நற்றிணை
9. கல்வி கரையில: எதைப் படிப்பது? எதை விடுவது? | நாலடியார்
10. கற்க கசடற: படித்தும் ஏன் வாழ்க்கை மாறவில்லை? | திருக்குறள்
11. நிலத்தினும் பெரிது, வானினும் உயர்ந்தது: அது என்ன? | குறுந்தொகை
12. ஒரு மனிதன் உருவாக ஐந்து பேர் தேவை | ஈன்று புறந்தருதல் | புறநானூறு
13. தீமை செய்தவரை எப்படித் தண்டிப்பது? | இன்னா செய்தாரை ஒறுத்தல் | திருக்குறள்
14. நல்லது செய்ய முடியாவிட்டால்? | பல்சான்றீரே | புறநானூறு
15. விதி இருக்கட்டும், உழைப்புக்குக் கூலி உண்டு | தெய்வத்தான் ஆகாதெனினும் | திருக்குறள்
16. எனக்காகச் சொல்லாதே, உண்மையைச் சொல் | கொங்குதேர் வாழ்க்கை | குறுந்தொகை
17. நாளை செய்யலாம் என்று தள்ளிப் போட்டது எது? | இன்றுகொல் அன்றுகொல் | நாலடியார்
18. நிலம் போலப் பொறுமை: அது பலவீனமா? | அகழ்வாரைத் தாங்கும் | திருக்குறள்
19. யானை புகுந்த வயல்: வரி எப்படி வாங்க வேண்டும்? | காய்நெல் அறுத்து | புறநானூறு
20. பிரச்சனையா? மூன்று படிகளில் தீர்வு | நோய்நாடி நோய்முதல் நாடி | திருக்குறள்
21. வயதாகியும் ஏன் நரை இல்லை? பிசிராந்தையாரின் ரகசியம் | யாண்டு பலவாக | புறநானூறு
22. உடை நழுவும் நொடியில் கை என்ன செய்யும்? அது தான் நட்பு | உடுக்கை இழந்தவன் கைபோல | திருக்குறள்
23. பணக்கார வீட்டில் என்ன குறை? | படைப்புப்பல படைத்து | புறநானூறு
24. வேகமான வண்டியும் பெரிய பேச்சும் செல்வமா? | நற்றிணை சொல்லும் உண்மையான செல்வம்
25. கேட்பது இழிவா? கொடுக்க மறுப்பது இழிவா? | ஈயென இரத்தல் | புறநானூறு
26. யார் சொன்னாலும் அப்படியே நம்பலாமா? | எப்பொருள் யார்யார்வாய் | திருக்குறள்
27. வண்டி ஓட்டத் தெரிந்தவரா? தலைவருக்கு ஒரு மன்னர் சொன்ன பாடம் | கால்பார் கோத்து | புறநானூறு
28. பிறப்பில் எல்லோரும் ஒன்று | பிறப்பொக்கும் எல்லா உயிர்க்கும் | திருக்குறள்
29. சொல்வது எளிது, செய்வது? | சொல்லுதல் யார்க்கும் எளிய | திருக்குறள்
30. புண்ணியத்துக்காகவா உதவுகிறோம்? | இம்மைச் செய்தது | புறநானூறு
31. இடுக்கண் வருங்கால் நகுக: துன்பத்தில் சிரிக்க முடியுமா? | திருக்குறள்
32. தொட்டனைத் தூறும் மணற்கேணி: அறிவு எப்படி வளர்கிறது? | திருக்குறள்
33. வெள்ளத் தனைய மலர்நீட்டம்: உங்கள் உயரத்தை யார் முடிவு செய்கிறார்கள்? | திருக்குறள்
34. தீயினால் சுட்டபுண் ஆறும்: ஆறாத காயம் எது? | திருக்குறள்
35. எண்ணிய எண்ணியாங்கு எய்துப: நினைத்ததை அடையும் வழி | திருக்குறள்
36. அருமை உடைத்தென்று அசாவாமை: முடியாது என்று தோன்றும் போது | திருக்குறள்
37. மோப்பக் குழையும் அனிச்சம்: விருந்தினரை எப்படி வரவேற்பது? | திருக்குறள்
38. அன்பிலார் எல்லாம் தமக்குரியர்: அன்பு உள்ளவர் யார்? | திருக்குறள்
39. உற்றுழி உதவியும்: ஒரு பாண்டிய மன்னன் கல்வியைப் பற்றிச் சொன்னது | புறநானூறு
40. நீரின்றி அமையா யாக்கை: உணவும் நீரும் யாருடைய பொறுப்பு? | புறநானூறு
41. ஓர் இல் நெய்தல் கறங்க: ஒரே தெருவில் அழுகையும் மணமுழவும் | புறநானூறு
42. நெல்லும் உயிர் அன்றே: நாட்டின் உயிர் எது? | புறநானூறு
43. மன்னனும் மாசறக் கற்றோனும்: யாருக்கு எங்கும் சிறப்பு? | மூதுரை
44. சுழன்றும் ஏர்ப் பின்னது உலகம்: உழவன் இல்லையென்றால்? | திருக்குறள்
45. அஞ்சுவது அஞ்சாமை பேதைமை: எப்போது பயப்பட வேண்டும்? | திருக்குறள்
46. காலத்தினால் செய்த நன்றி: சிறிய உதவி, பெரிய மதிப்பு | திருக்குறள்
47. முயற்சி திருவினை ஆக்கும்: முயற்சி செய்தும் கிடைக்கவில்லையா? | திருக்குறள்
48. அடக்கம் அமரருள் உய்க்கும்: அடக்கம் பலவீனமா? | திருக்குறள்
49. வையத்துள் வாழ்வாங்கு வாழ்பவன்: நல்ல வாழ்க்கை எது? | திருக்குறள்
50. நிலையாமை: இன்று இருப்பது நாளை இருக்குமா? | நாலடியார்


## Titles: Nattu Boltu

1. உங்க Bike Engine உள்ள என்ன நடக்குது? 4 Strokes + எப்படி Care பண்றது
2. ஒரு சின்ன விதை எப்படி நூறு தக்காளி தருது? | Seed to Tomato
3. Clutch பிடிச்சா உள்ள என்ன பிரியுது? Gearbox எப்படி Work ஆகுது
4. மண்ணுக்கு கீழ ஒரு Free Engineer! மண்புழு உள்ள என்ன நடக்குது?
5. வெளிய சூடு, உள்ள குளிர்! Fridge உண்மையில என்ன பண்ணுது?
6. ஒரு விரல் அழுத்தினா 150 Kilo வண்டி நிக்குது! Disc Brake எப்படி Work ஆகுது
7. Motor இல்லாம 60 Feet உயரத்துக்கு தண்ணி! தென்னை மரத்தோட ரகசியம்
8. Fan காத்தை குளிர வைக்குதா? இல்லவே இல்ல! அப்போ ஏன் குளிருது?
9. Battery உள்ள Current இல்லவே இல்ல! அப்போ எங்க இருந்து வருது?
10. கயிறு அறுந்தா Lift கீழ விழுமா? 1853-லயே பதில் கிடைச்சுடுச்சு!
11. Petrol Bunk-ல ஏமாத்துறாங்களா? Meter உள்ள என்ன நடக்குது + உங்க 5 உரிமைகள்
12. ஒரு அரிசி மணி எப்படி ஆயிரம் அரிசி ஆகுது? நெல்லோட 120 நாள் பயணம்
13. Soap அழுக்கை எப்படி பிடிக்குது? Washing Machine உள்ள நடக்கிற Magic
14. Mixie Blade கூர்மையா இருக்கா? தொட்டு பாருங்க, ஷாக் ஆவீங்க!
15. உங்க உயிர், ஒரு உள்ளங்கை அளவு Rubber மேல! Tyre ரகசியம்
16. 500 அடி ஆழத்துல இருந்து தண்ணி எப்படி மேல வருது? Borewell ரகசியம்
17. வெங்காயம் வெட்டினா ஏன் அழுகை வருது? அது வெங்காயத்தோட ஆயுதம்!
18. Gas Cylinder-ல இருக்கிறது Gas இல்ல! உள்ள என்ன இருக்கு?
19. Current போனாலும் Fan எப்படி ஓடுது? Inverter-க்குள்ள ஒரு நடனம்
20. ஒரு ஸ்பூன் தேன் = 12 தேனீக்களோட மொத்த வாழ்க்கை!
21. Helicopter நின்ன இடத்துலயே எப்படி பறக்குது? Engine நின்னா என்ன ஆகும்?
22. மணல்ல இருந்து Current! Solar Panel உள்ள என்ன நடக்குது?
23. Cooker மூடி மேல 300 Kilo! Pressure Cooker உள்ள என்ன நடக்குது?
24. AC குளிர்ச்சியை உருவாக்கவே இல்ல! அப்போ என்ன பண்ணுது?
25. கொசு உங்களை மட்டும் ஏன் கடிக்குது? அது 50 அடி தூரத்துல இருந்தே கண்டுபிடிக்கும்!
26. Concrete காய்ஞ்சு கெட்டியாகுதா? தப்பு! தண்ணி குடிச்சு கெட்டியாகுது!
27. Cycle ஓடும்போது ஏன் விழல? Scientists-க்கே 100 Years புரியாத Puzzle!
28. ஒரு ஆணி மூழ்குது, 1 லட்சம் டன் கப்பல் மிதக்குது! எப்படி?
29. மஞ்சள் சிவப்பாகும்! உங்க அடுப்படியில ஒரு Science Lab
30. 400 Ton விமானத்தை காத்து தூக்குது! Jet Engine உள்ள போகலாம்
31. Train தண்டவாளத்துல ஏன் வழுக்காம போகுது? சக்கரத்தோட ரகசியம்
32. UPI Speaker Box எப்படி பேசுது? உள்ள ஒரு SIM இருக்கு!
33. Diesel Engine-ல Spark Plug இல்ல! அப்போ எப்படி பத்துது?
34. வாழை மரமே இல்ல! அப்போ அது என்ன?
35. Power Steering: ஒரு விரல்ல Bus எப்படி திரும்புது?
36. Water Heater உள்ள ஒரு Safety Guard! Thermostat எப்படி Work ஆகுது?
37. Electric Scooter Motor சக்கரத்துக்குள்ளயே இருக்கு! எப்படி?
38. சிலந்தி வலை இரும்பை விட Strong-ஆ?
39. Camera Lens உள்ள வெளிச்சம் எப்படி Photo ஆகுது?
40. Crane சாயாம 50 மாடி எப்படி ஏறுது?
41. Transformer ஏன் "ம்ம்ம்"-னு சத்தம் போடுது?
42. Milk எப்படி தயிர் ஆகுது? உள்ள நடக்கிற வேலை
43. Turbo Engine: வீணா போற புகையில இருந்து Extra Power!
44. RO Water Filter உள்ள என்ன இருக்கு?
45. Submarine எப்படி மூழ்குது, எப்படி மேல வருது?
46. Touch Screen உங்க விரலை எப்படி கண்டுபிடிக்குது?
47. Bus-ல Air Brake: காத்து இல்லனா வண்டி நகராது!
48. Hen முட்டைக்குள்ள 21 நாள்: ஒரு குஞ்சு எப்படி உருவாகுது?
49. Wind Mill இவ்வளவு மெதுவா சுத்தி எப்படி Current தருது?
50. Rocket-க்கு காத்தே இல்ல, எதை தள்ளி மேல போகுது?


## Titles: Zero Light Tamil

1. Everest-ஐயே முழுங்குற ஆழம்! Mariana Trench அடியில என்ன இருக்கு?
2. கப்பல் இருக்கு, ஆட்கள் இல்ல! Mary Celeste மர்மம்
3. Bermuda Triangle: உண்மையில எத்தனை கப்பல் காணாம போச்சு?
4. Titanic: கடைசி 2 மணி 40 நிமிஷம்
5. கடலுக்கு அடியில ஒரு நகரம்: பூம்புகார்
6. கடலுக்குள்ள கேட்ட அந்த பயங்கர சத்தம்: The Bloop
7. குமரிக்கண்டம்: கதை எது? Science என்ன சொல்லுது?
8. இரவுல ஒளிரும் கடல்! எப்படி?
9. Dimensions Explained: 1D, 2D, 3D, 4D-னா உண்மையில என்ன? | Tamil
10. 72 நொடி Signal: விண்வெளியில இருந்து யார் அனுப்பினது?
11. மனுஷன் அனுப்பினதுலயே ரொம்ப தூரம் போனது: Voyager
12. 21 Grams Experiment: ஆன்மாவுக்கு எடை இருக்கா? 1907 சோதனை | Tamil
13. சூரியன் எப்போ சாகும்? பூமிக்கு என்ன ஆகும்?
14. பூமியோட இரட்டை, ஏன் நரகம் ஆச்சு? Venus கதை
15. வேற சூரிய குடும்பத்துல இருந்து வந்த விருந்தாளி: Oumuamua
16. 11 Dimensions: String Theory என்ன சொல்லுது? நிரூபிச்சாங்களா? | Tamil
17. Apollo 13: திரும்பி வந்த மூணு பேர்
18. பனிக்கு அடியில ஒரு கடல்! Europa-ல உயிர் இருக்கா?
19. Near Death Experiences: சாவு வரைக்கும் போய் வந்தவங்க என்ன சொன்னாங்க? | Tamil
20. Mars-ல இருந்த தண்ணி எங்க போச்சு?
21. வெளிச்சமே இல்ல, ஆனா உயிர் இருக்கு! கடலடி எரிமலை வாய்கள்
22. ஆழ்கடல் அரக்கன்: Giant Squid உண்மையா?
23. இவ்வளவு பெரிய பிரபஞ்சம். எல்லாரும் எங்க? Fermi Paradox
24. Meditation and the Brain: தியானம் பண்ணும்போது மூளையில என்ன நடக்குது? | Tamil
25. 9 பேர், ஒரு பனிமலை, ஒரு இரவு: Dyatlov Pass
26. 1908: ஒரு காடே சாஞ்சு போச்சு! Tunguska
27. யாராலயும் படிக்க முடியாத புத்தகம்: Voynich
28. 2,000 வருஷத்துக்கு முன்னாடி ஒரு Computer? Antikythera
29. வானத்துல இருந்து மட்டும் தெரியுற ஓவியம்: Nazca Lines
30. MH370: Official Report என்ன சொல்லுது?
31. நேரம் மெதுவா ஓடுற இடம் இருக்கா? Time Dilation
32. 100 வருஷமா யாரும் பார்க்காத கப்பல்: Endurance
33. பூமிக்குள்ள என்ன இருக்கு? நம்ம 12 kilometre தான் தோண்டியிருக்கோம்!
34. Multiverse: இன்னொரு நீங்க இருக்கீங்களா? | Tamil
35. கடலுக்குள்ள நதி ஓடுமா? Brine Pools
36. Saturn-ஓட மோதிரம் காணாம போகுதா?
37. ஒலியே இல்லாத இடம்: விண்வெளியில கத்தினா கேக்குமா?
38. 400 வருஷம் வாழுற சுறா! Greenland Shark
39. நம்ம Galaxy இன்னொண்ணோட மோதப் போகுதா? Andromeda
40. Challenger விபத்து: அந்த ஒரு Rubber Ring
41. கடலடியில 2,000 வருஷ கண்ணாடி: Roman கப்பல்கள்
42. Asteroid பூமிக்கு வந்தா? NASA பண்ணின Test: DART
43. மனுஷனுக்கு அனுமதி இல்லாத தீவு: Surtsey
44. நட்சத்திரம் எப்படி பிறக்குது, எப்படி சாகுது?
45. Octopus: 3 இதயம், 9 மூளைனு சொல்றாங்க, உண்மையா?
46. விண்வெளியில ஒரு வருஷம் இருந்தா உடம்பு என்ன ஆகும்?
47. கடல் ஏன் உப்பா இருக்கு? அதுக்குள்ள ஒரு பெரிய கதை
48. Titan: Petrol மாதிரி ஆறு ஓடுற நிலா
49. Sun-ல ஒரு புயல் வந்தா Internet போயிடுமா? 1859 Carrington
50. முதல் வெளிச்சம்: James Webb என்ன பார்த்தது?
51. # 28 Dec 13:43 (owner): soul, spiritual, dimensions 1D to 11D. Say plainly what is measured, what is theory (string theory, M-theory: 10 or 11 dimensions, not proven) and what is belief; respect every faith; two sources each.
52. Black Hole பக்கத்துல போனா உங்களுக்கு என்ன ஆகும்?
53. What is the 4th Dimension? நம்ம கண்ணால ஏன் பாக்க முடியாது? | Tamil
54. Flatland Story: 2D உலகத்துல ஒருத்தர் நம்மள எப்படி பாப்பார்? | Tamil
55. Tesseract Explained: 4D பெட்டியோட நிழல் | Tamil
56. பிரபஞ்சம் எங்க முடியுது?
57. Time as a Dimension: Einstein சொன்ன நாலாவது திசை | Tamil
58. Hidden Dimensions: சின்னதா சுருண்டு கிடக்கா? CERN தேடல் | Tamil
59. What is the Soul? ஆன்மா பத்தி அறிவியலும் நம்பிக்கையும் | Tamil
60. நாளைக்கு நிலா காணாம போனா?
61. பிரபஞ்சத்துல பெரும்பகுதி காணாம போச்சு! Dark Matter
62. What is Consciousness? "நான்"-ங்கிறது எங்க இருக்கு? | Tamil
63. 4 Kilometre பனிக்கு அடியில ஒரு ஏரி! Lake Vostok
64. தூங்காத கிரகம்: ஒரு பக்கம் பகல், ஒரு பக்கம் இரவு
65. Why Old Temples Feel Different: ஒலி, வெளிச்சம், கட்டிடக்கலை | Tamil


## Titles: Money Mastery, second Shorts

1. Credit Card Part 1: Minimum Due trap
2. Credit Card Part 2: 45 days free credit
3. Credit Card Part 3: ATM cash withdrawal
4. Credit Card Part 4: No cost EMI truth
5. Credit Card Part 5: Limit use and CIBIL
6. Credit Card Part 6: Reward points value
7. Insurance Part 1: Term vs money back
8. Insurance Part 2: Room rent trap
9. Insurance Part 3: Waiting period
10. Insurance Part 4: Bike insurance IDV
11. Insurance Part 5: No Claim Bonus
12. Loan Part 1: Flat rate vs reducing rate
13. Loan Part 2: EMI per lakh trick
14. Loan Part 3: Prepay small, save big
15. Loan Part 4: Loan app warning signs
16. Loan Part 5: Gold loan vs personal loan
17. Loan Part 6: Guarantor risk
18. Offer Part 1: Is the sale discount real?
19. Offer Part 2: Cashback maths
20. Offer Part 3: Unit price trick
21. Savings Part 1: 50-30-20 rule
22. Savings Part 2: The daily 100 rupees
23. Savings Part 3: FD ladder
24. Savings Part 4: PPF in 60 seconds
25. Scam Part 1: OTP and fake bank call
26. Scam Part 2: UPI collect request
27. Scam Part 3: Digital arrest
28. Tax Part 1: What is taxable income
29. Tax Part 2: Form 16 and refund
30. Tax Part 3: Old regime or new regime
31. SIP Part 1: 500 rupees, 20 years
32. SIP Part 2: One missed month
33. SIP Part 3: Start at 25 or 35?
34. SIP Part 4: Step-up SIP trick
35. Gold Part 1: Making charge maths
36. Gold Part 2: 22K or 24K?
37. Gold Part 3: Sell price shock
38. Inflation Part 1: 100 rupees after 10 years
39. Inflation Part 2: FD real return
40. Rule Part 1: Rule of 72 in 45 seconds
41. Rule Part 2: Emergency fund number
42. NISM Quiz Part 1: Can you answer this?
43. NISM Quiz Part 2: NAV question
44. NISM Quiz Part 3: Negative mark trap
45. NISM Quiz Part 4: P/E in 30 seconds
46. Market Part 1: What is a share?
47. Market Part 2: Why did it fall today?
48. Market Part 3: Stop loss, one example
49. Nominee Part 1: One form, big trouble
50. Nominee Part 2: Nominee is not the owner?


# Official links for every NISM video

- all : NISM exam register : https://certifications.nism.ac.in/nismaol/Candidate/UserRegistration.aspx
- all : Exam centres : https://www.nism.ac.in/exam-centres/
- all : Official book (free PDF, name & email கேக்கும்) : https://api.nism.ac.in/cmp/
- V-A : Official syllabus: Mutual Fund (V-A) : https://www.nism.ac.in/curriculum-mutual-fund-distributors/
- V-A : Exam-ல என்ன கேப்பாங்க (V-A) : https://www.nism.ac.in/test-objectives-mutual-fund-distributors/
- V-A : கேள்வி பதில் (V-A) : https://www.nism.ac.in/frequently-asked-questions-mutual-fund-distributors/
- XV : Official syllabus: Research Analyst (XV), PDF : https://www.nism.ac.in/wp-content/uploads/2025/12/Annexure-I-Syllabus.pdf
- XV : கேள்வி பதில் (XV) : https://www.nism.ac.in/frequently-asked-questions-research-analyst/
- VIII : கேள்வி பதில் (VIII) : https://www.nism.ac.in/revamp-nism/frequently-asked-questions-equity-derivatives-certification-examination/


# Sample scripts

One full script per channel, to show format and tone. They were written before the newest rules: hooks, length and Shorts follow the rules above, not these samples.


## Sample script: Money Mastery Tamil

| # title: 67 கேள்வி சரியா போட்டும் FAIL! | 3 NISM Exams Explained in Tamil
| # desc: Mutual Fund (V-A), Research Analyst (XV), Equity Derivatives (VIII): 3 NISM exams-க்கும் என்ன difference, negative mark calculation, உங்களுக்கு எது set ஆகும்.
| # cuts: cuts/fintech001-theory.txt ; cuts/fintech001-calc.txt
| # short: 1-3,52-61
| # src: https://www.nism.ac.in/curriculum-mutual-fund-distributors/ ; https://www.nism.ac.in/wp-content/uploads/2025/12/Annexure-I-Syllabus.pdf ; https://www.nism.ac.in/revamp-nism/equity-derivatives/
| [Hook | exam hall, young man staring at his answer sheet with a red FAIL stamp]
| 100 marks exam. ரவி, 67 questions correct-ஆ போட்டார். Pass mark, 60 marks தான். || 67 சரி. Pass Mark 60 || big
| இருந்தாலும், ரவி fail ஆகிட்டார்! அது எப்படி? || ஆனாலும் Fail! எப்படி? || big
| வாங்க, எப்படினு பாக்கலாம். || வாங்க, பார்க்கலாம் || 
| This is Jeeva, welcome to Money Mastery Tamil! || Welcome to Money Mastery Tamil || logo
| [Today | teacher in a real classroom, pointing at the board with a stick, one point at a time]
| இது ஒரு educational video மட்டும் தான். எந்த share-ஐயும், எந்த fund-ஐயும் நாம recommend பண்ணல. || கல்விக்காக மட்டும் || 
| ஓகே, இன்னைக்கு 4 things பாக்கப் போறோம். அந்த ரவி calculation, Number 3-ல வரும். || இன்னைக்கு: 4 விஷயம் || big
| (gap)
| Number 1, NISM-னா என்ன? || NISM-னா என்ன? || list:1
| (gap)
| Number 2, 3 exams-க்கும் என்ன difference? || 3 Exams, என்ன வித்தியாசம்? || list:2
| (gap)
| Number 3, negative mark calculation. || Negative Mark கணக்கு || list:3
| (gap)
| Number 4, உங்களுக்கு எந்த exam set ஆகும்? || உங்களுக்கு எது Set ஆகும்? || list:4
| (gap)
| [1 NISM | young man at the wheel showing a driving licence, then a certificate in the same hand]
| Number 1. இப்போ பாத்தீங்கன்னா, car ஓட்டணும்னா driving licence வேணும். அதே மாதிரி, share market-ல சில வேலைகளை பண்ணணும்னா NISM certificate வேணும். || Driving Licence மாதிரி தான் NISM || compare
| NISM-னா National Institute of Securities Markets. இதை ஆரம்பிச்சது SEBI. || NISM: National Institute of Securities Markets || 
| SEBI தான் நம்ம நாட்டோட market-ஐ கவனிக்கிற regulator. || SEBI = Market-ஐ கவனிக்கிறவங்க || 
| ஆனா ஒரு விஷயம் note பண்ணிக்கோங்க. நீங்க உங்க சொந்த பணத்துல share வாங்க, SIP போட, இந்த exam தேவையே இல்ல, ஓகேவா? || சொந்த பணம் = Exam வேண்டாம் || 
| மத்தவங்களுக்காக வேலை பண்ணும்போது தான் இது தேவை. || மத்தவங்களுக்காக வேலை = Exam வேணும் || 
| [2 First exam | man at a table helping his neighbour fill a form, pen moving on the paper]
| Number 2. NISM-ல நிறைய exams இருக்கு. அதுல நாம 3 exams-ஐ முழுசா படிக்கப் போறோம். || 3 Exams, முழுசா || big
| (gap)
| First exam, Mutual Fund Distributor. Series 5A. || Series V-A: Mutual Fund Distributor || list:1
| உங்க பக்கத்து வீட்டுக்காரர் வந்து, மாசம் 2,000 rupees save பண்ணணும், எந்த fund-ல போடலாம்னு கேக்குறார். || மாசம் ₹2,000. எங்க போடலாம்? || 
| அவருக்கு mutual fund-ஐ அறிமுகம் பண்ணி, form, KYC, SIP எல்லாத்துக்கும் help பண்ற வேலை தான் Mutual Fund Distributor. || Form, KYC, SIP உதவி || 
| இதுல 100 questions, 2 hours. Pass mark 50. || Questions | 100 / Time | 2 Hours / Pass Mark | 50 || tab:Mutual Fund (V-A)
| இதுல negative mark இல்ல! அதனால தெரியாத கேள்விக்கும் பதில் போடலாம். || Negative Mark இல்ல || tick
| ஆக்சுவலா, pass ஆனதும் வேலை முடியல. AMFI கிட்ட ARN number வாங்கணும். அதுக்கு 3,540 rupees fees. || ARN கட்டணம்: ₹3,540 || 
| ARN வந்த பிறகு தான் fund-ஐ distribute பண்ண முடியும். || Exam → ARN → வேலை ஆரம்பம் || flow
| (gap)
| [2 Second exam | man reading a company report with a magnifying glass, live chart on the laptop]
| Second exam, Research Analyst. Series 15. || Series XV: Research Analyst || list:2
| ஒரு doctor, patient-ஐ check பண்ற மாதிரி, ஒரு company-ஐ check பண்றவங்க தான் Research Analyst. || Company-க்கு ஒரு Doctor || compare
| Sales increase ஆகுதா, decrease ஆகுதா, loan எவ்வளவு இருக்கு, இந்த மாதிரி எல்லாம் check பண்ணி, report எழுதுவாங்க. || Sales, லாபம், Loan → Report || flow
| Exam 100 marks, 2 hours. 80 questions தனித்தனியா வரும். || Total Marks | 100 / Time | 2 Hours / Single Questions | 80 || tab:Research Analyst (XV)
| மீதி 20 marks-க்கு 5 case studies. ஒரு கதை மாதிரி கொடுத்து, அதுல இருந்து 4 questions கேப்பாங்க. || 5 Case Study × 4 = 20 மார்க் || calc:5*4=20
| Pass mark 60. || Pass 60 || big
| இங்க ஒரு shortcut சொல்றேன், note பண்ணிக்கோங்க. இந்த exam-ல 15 chapters இருக்கு. ஆனா 4 chapters-ல இருந்து மட்டும் 49 marks வருது! || 4 Chapters = 49 மார்க்! || big
| Technical Analysis, 15 marks. Financial Analysis, 12 marks. Valuation, 12 marks. Legal and Regulatory, 10 marks. || Technical 15, Financial 12, Valuation 12, Legal 10 || calc:15+12+12+10=49
| அதனால இந்த 4 chapters-ஐ முதல்ல strong ஆக்கிக்கோங்க. ஆனா மத்த chapters-ஐ விட்டுடாதீங்க. 49 மட்டும் வச்சு pass ஆக முடியாது. || 49 மட்டும் போதாது || 
| (gap)
| [2 Third exam | broker office, man on the phone placing an order, big screens with moving candles]
| Third exam, Equity Derivatives. Series 8. || Series VIII: Equity Derivatives || list:3
| Futures and Options, F and O-னு கேள்விப்பட்டிருப்பீங்க. அது தான் derivatives. || F&O = Derivatives || 
| Broker office-ல இந்த பிரிவுல order போடுற, இல்ல sales பண்ற வேலைக்கு இந்த exam. || Broker Office: F&O வேலை || 
| 100 questions, 2 hours. Pass mark 60. இதுலயும் negative mark இருக்கு. || Questions | 100 / Time | 2 Hours / Pass Mark | 60 / Negative Mark | Yes || tab:Equity Derivatives (VIII)
| ஒரு எச்சரிக்கை. இந்த exam pass ஆனா F and O trading-ல லாபம் வரும்னு அர்த்தம் கிடையாது. || Certificate ≠ லாபம் || warn
| F and O-ல risk ரொம்ப அதிகம். நாம இதை படிக்கிறது புரிஞ்சுக்க மட்டும் தான். || Risk ரொம்ப அதிகம் || warn
| சோ, இந்த 3 exams-க்கும் fees ஒரே மாதிரி தான். 1,500 rupees. Payment charges தனி. Certificate 3 years valid. || கட்டணம் ₹1,500, 3 வருஷம் செல்லும் || 
| [Trick | three number blocks 5, 15, 8 on a table]
| இப்போ ஞாபகம் வச்சுக்க ஒரு trick. 5, 15, 8. இதை ஒரு கடை மாதிரி நினைச்சுக்கோங்க. || ஞாபக Trick: 5, 15, 8 || big
| 5, fund-ஐ கொடுக்கிறவர். 15, company-ஐ ஆராயுறவர். 8, derivatives order போடுறவர். || 5 கொடுக்கிறவர், 15 ஆராயுறவர், 8 Order போடுறவர் || list
| Pass mark-க்கும் trick இருக்கு. 5-ல ஆரம்பிக்கிற exam-க்கு 50. மத்த 2 exams-க்கும் 60. || Mutual Fund | 50 / Research Analyst | 60 / Equity Derivatives | 60 || tab:Pass Mark
| [3 Negative marks | teacher points with a stick at each wrong answer, then a finger works the calculator]
| Number 3. முதல்ல கேட்ட கேள்விக்கு வருவோம். 67 questions correct-ஆ போட்டும், ரவி ஏன் fail ஆனார்? || 67 சரி போட்டும் Fail ஏன்? || big
| Research Analyst, Derivatives, இந்த 2 exams-லயும் ஒரு கேள்வி தப்பா போட்டா, 0.25 marks decrease ஆகும். || 1 தப்பு = −0.25 || 
| அதாவது, 4 questions தப்பானா 1 mark போயிடும். || 4 தப்பு = −1 மார்க் || calc:4*0.25=1
| இப்போ பாத்தீங்கன்னா, ரவி 100 questions-உம் attend பண்ணிட்டார், ஓகேவா? அதுல 67 correct. ஆனா 33 wrong. || ரவி: 67 சரி, 33 தப்பு || 
| 33 into 0.25, equal to 8.25. || 33 × 0.25 = 8.25 || calc:33*0.25=8.25
| 67 minus 8.25, equal to 58.75. Pass ஆக 60 marks வேணும். அதனால தான், 67 correct-ஆ போட்டும், ரவி fail ஆகிட்டார்! || 67 − 8.25 = 58.75 → FAIL || calc:67-8.25=58.75
| இப்போ குமார். அவர் 80 questions மட்டும் தான் attend பண்ணினார். அதுல 65 correct, 15 wrong. தெரியாத 20 questions-ஐ, அப்படியே விட்டுட்டார். || குமார்: 65 சரி, 15 தப்பு, 20 விட்டது || 
| 15 into 0.25, equal to 3.75. 65 minus 3.75, equal to 61.25. சோ, குமார் pass ஆகிட்டார்! || 65 − 3.75 = 61.25 → PASS || calc:65-3.75=61.25
| பாத்தீங்களா? ரவி 67 போட்டும் fail. குமார் 65 மட்டும் போட்டும் pass! ஏன்னா, குமார் தப்பான பதில் கம்மியா போட்டார். || ரவி 58.75, குமார் 61.25 || compare
| அப்போ தெரியாத கேள்வியை எப்பவும் விட்டுடணுமா? இல்ல. 4 options-ல 2 options கண்டிப்பா தப்புனு தெரிஞ்சா, மீதி 2-ல ஒண்ணை choose பண்ணலாம். || 2 பதில் மிச்சம்னா → முயற்சி || tick
| எதுவுமே தெரியலனா, அந்த கேள்வியை அப்படியே விட்டுடுங்க. || எதுவும் தெரியலனா → விட்டுடுங்க || 
| [4 Which one | young man walking in a corridor and stopping before three doors with signs]
| Number 4. உங்களுக்கு எந்த exam? 3 questions கேக்குறேன். மனசுக்குள்ள பதில் சொல்லுங்க. || உங்களுக்கு எந்த Exam? || big
| (gap)
| Question 1. உங்களுக்கு மக்கள்கிட்ட பேச பிடிக்குமா? அப்போ Mutual Fund Distributor. || பேச பிடிக்குமா? → Mutual Fund || list:1
| (gap)
| Question 2. Numbers, news, reports படிக்க பிடிக்குமா? அப்போ Research Analyst. || Numbers பிடிக்குமா? → Research Analyst || list:2
| (gap)
| Question 3. Broker office-ல வேலை பாக்கணுமா? அப்போ Equity Derivatives. || Broker Office வேலையா? → Equity Derivatives || list:3
| (gap)
| எதுவும் புரியலனா, 5A-ல ஆரம்பிங்க. Pass mark 50, negative mark இல்ல. ஆரம்பிக்கிறவங்களுக்கு இது easy. || புரியலயா? Mutual Fund-ல ஆரம்பிங்க || 
| [Three people | three men at a tea shop table: insurance agent, B.Com graduate, broker trainee]
| இன்னும் தெளிவாக, 3 people-ஓட கதையை பாக்கலாம். || 3 பேர், 3 முடிவு || big
| (gap)
| First, குமார். Insurance office-ல வேலை. தினமும் customers-ஐ meet பண்றார். பேச ரொம்ப பிடிக்கும். || குமார்: பேச பிடிக்கும் || list:1
| குமாருக்கு Series 5A set ஆகும். ஏற்கனவே தெரிஞ்ச customers-க்கே mutual fund-ஐயும் explain பண்ணலாம். || குமார் → Mutual Fund || tick
| (gap)
| Second, அருண். B.Com முடிச்சவர். Balance sheet பாத்தா தூக்கம் வராது, ஆர்வம் வரும். || அருண்: Numbers பிடிக்கும் || list:2
| அருணுக்கு Series 15. ஆனா ஒரு விஷயம். Research Analyst-ஆ SEBI-ல register பண்ண, exam மட்டும் போதாது. படிப்பு தகுதியும், மத்த conditions-ம் இருக்கு. || அருண் → Research Analyst || warn
| (gap)
| Third, கார்த்திக். Broker office-ல வேலைக்கு try பண்றார். F and O desk-ல இடம் இருக்கு. || கார்த்திக்: Broker Office வேலை || list:3
| கார்த்திக்கு Series 8. அந்த desk-ல வேலை பண்ண இது தேவைப்படும். || கார்த்திக் → Equity Derivatives || tick
| இப்போ நீங்க யார் மாதிரி? அதை வச்சே உங்க first exam-ஐ select பண்ணுங்க. || நீங்க யார் மாதிரி? || big
| 3-ம் எழுதணும்னு ஆசையா? அப்போ order முக்கியம். முதல்ல 5A, அப்புறம் 8, கடைசியா 15. || Mutual Fund → Equity Derivatives → Research Analyst || flow
| ஏன்னா 5A-ல negative mark இல்ல. பயம் போகும். Basic-ம் strong ஆகும். || Easy-ஆ ஆரம்பிங்க, Basic Strong ஆகும் || 
| [Earnings | man opening an envelope with a commission slip, then working the calculator]
| அடுத்த கேள்வி எல்லாருக்கும் இருக்கும். Mutual Fund Distributor-க்கு வருமானம் எப்படி வருது? || வருமானம் எப்படி வருது? || big
| பொதுவா customer தனியா fees கொடுக்க மாட்டார். Fund company, trail commission கொடுப்பாங்க. || Fund Company தர்றது: Trail Commission || 
| Trail-னா, customer-ஓட பணம் fund-ல இருக்குற வரைக்கும், ஒரு சின்ன percentage. || பணம் இருக்கிற வரைக்கும் கிடைக்கும் || 
| Example-க்கு, உங்க வழியா மொத்தம் 1 crore rupees invest ஆகியிருக்கு. Trail 0.8%-னு வச்சுப்போம். || உதாரணம்: ₹1 கோடி, 0.8% || 
| 1 crore into 0.8%, equal to 80,000 rupees. அது ஒரு வருஷத்துக்கு. || ₹1 கோடி × 0.8% = வருஷம் ₹80,000 || calc:10000000*0.008=80000
| 80,000 divided by 12, சுமார் 6,667 rupees ஒரு மாசத்துக்கு. || ₹80,000 ÷ 12 = மாசம் ₹6,667 || calc:80000/12=6667
| ஆக்சுவலா, first month-லயே பெரிய வருமானம் வராது. மெதுவா வளர்ற வேலை இது. || மெதுவா வளரும் || warn
| Rate, fund-க்கு fund மாறும். இது ஒரு example மட்டும் தான். || Rate மாறும். இது உதாரணம் மட்டும் || 
| [Myths | three crossed out sticky notes]
| NISM பத்தி 3 தப்பான நம்பிக்கைகள். || 3 தப்பான நம்பிக்கைகள் || big
| (gap)
| Myth 1. Commerce படிச்சவங்க மட்டும் தான் எழுத முடியும். தப்பு! 5A எழுத எந்த subject படிச்சிருந்தாலும் பரவாயில்ல. ஆனா ARN வாங்க என்ன தகுதி வேணும்னு AMFI website-ல பாருங்க. || Commerce மட்டும் தானா? இல்ல || list:1
| (gap)
| Myth 2. English நல்லா வந்தா தான் pass ஆக முடியும். Question-ஐ புரிஞ்சுக்கிற அளவு தெரிஞ்சா போதும். || English நல்லா வரணுமா? தேவையில்ல || list:2
| அதனால தான், நம்ம videos-ல முக்கியமான words-ஐ English-லயே சொல்றேன். Exam-ல அதே words வரும். || Exam-ல வர்ற அதே வார்த்தைகள் || tick
| (gap)
| Myth 3. Certificate இருந்தா யாருக்கு வேணாலும் share tips கொடுக்கலாம். ரொம்ப பெரிய தப்பு! || Certificate = Tips தரலாமா? கூடாது! || list:3
| SEBI registration இல்லாம share advice கொடுத்தா, அது சட்டப்படி தப்பு. || SEBI பதிவு இல்லனா, Advice தரக்கூடாது || warn
| [Practice | exam computer screen, hand on the mouse choosing A, B or C]
| இப்போ, exam-ல கேள்வி எப்படி இருக்கும்னு பாக்கலாம். 3 sample questions. நீங்களும் பதில் சொல்லுங்க. || 3 மாதிரி கேள்விகள் || big
| (gap)
| Number 1. Mutual Fund exam. Indian market-ஓட securities regulator யாரு? A, RBI. B, SEBI. C, IRDAI. || Regulator யார்? A RBI, B SEBI, C IRDAI || quiz:B
| (gap)
| பதில் B, SEBI. RBI, banks-ஐ கவனிக்கும். IRDAI, insurance-ஐ கவனிக்கும். || பதில்: B, SEBI || tick
| இதை ஞாபகம் வச்சுக்க ஒரு trick. SEBI-ல S, Securities. IRDAI-ல I, Insurance. RBI-ல B, Bank. || S = Securities, I = Insurance, B = Bank || list
| (gap)
| Number 2. Research Analyst exam. ஒரு company-ஓட profit 100 crore. மொத்தம் 10 crore shares இருக்கு. ஒரு share-க்கு எவ்வளவு profit? || லாபம் ₹100 கோடி, 10 கோடி Shares. EPS? || quiz:10
| (gap)
| 100 divided by 10, equal to 10 rupees. இதுக்கு பேரு Earnings Per Share, EPS. || EPS = 100 ÷ 10 = ₹10 || calc:100/10=10
| இது இந்த exam-ல அடிக்கடி வர்ற concept. EPS-ஐ வச்சு தான் P E ratio கணக்கு போடுவோம். || EPS → P/E Ratio || flow
| அந்த share-ஓட price 200 rupees-னா, 200 divided by 10, P E ratio 20. அவ்வளவு தான்! || P/E = 200 ÷ 10 = 20 || calc:200/10=20
| (gap)
| Number 3. Derivatives exam. Futures contract-னா என்ன? ஒரு கதை சொல்றேன். || Futures Contract-னா என்ன? || big
| ஒரு விவசாயி, March மாசம் நெல் அறுவடை பண்ணுவார். ஆனா இன்னைக்கே ஒரு கடைக்காரர் கிட்ட பேசி, 1 kg 30 rupees-னு price-ஐ fix பண்ணிடுறார். || விலை இன்னைக்கு, நெல் March-ல || 
| மார்ச்ல price 25 rupees ஆனாலும், 40 rupees ஆனாலும், அவங்களுக்குள்ள 30 rupees தான். || March-ல 25 or 40? Deal ₹30 தான் || calc:30
| இன்னைக்கே price பேசி, பின்னாடி முடிக்கிற இந்த deal தான் futures-ஓட அடிப்படை. || Futures = இன்னைக்கே விலை பேசுற Deal || tick
| 3 questions-க்கும் பதில் சொல்லிட்டீங்களா? அப்போ இந்த series உங்களுக்கு கண்டிப்பா புரியும். || உங்களால முடியும்! || big
| [Mistakes | student at night with a pile of papers, clock running, then a neat notebook]
| Exam-ல நிறைய பேர் பண்ற 3 mistakes சொல்றேன். இதை நீங்க பண்ணாதீங்க. || நிறைய பேர் பண்ற 3 தப்பு || big
| (gap)
| Number 1. Workbook-ஐ படிக்காம, மத்தவங்க கொடுக்கிற question bank-ஐ மட்டும் மனப்பாடம் பண்றது. கேள்வியை கொஞ்சம் மாத்தினா பதில் வராது. || Question Bank மட்டும் படிக்கிறது || list:1
| (gap)
| Number 2. Calculation chapters-ஐ விட்டுடுறது. பயந்து விடுற அந்த marks தான் pass, fail-ஐ முடிவு பண்ணும். || கணக்கை விட்டுடுறது || list:2
| (gap)
| Number 3. Time-ஐ பாக்காம எழுதுறது. 100 questions, 120 minutes. அதாவது ஒரு question-க்கு 72 seconds. || 120 நிமிஷம் ÷ 100 = 72 Seconds || calc:7200/100=72
| முதல் round-ல தெரிஞ்ச questions. Second round-ல calculation. கடைசியா doubt இருக்குறது. இந்த order-ல எழுதுங்க. || தெரிஞ்சது → கணக்கு → Doubt || flow
| [Series | teacher climbing four real steps, pointing at the board on each with a stick]
| நம்ம series எப்படி போகும்? ஒவ்வொரு module-ஐயும் 4 steps-ல படிக்கப் போறோம். || ஒவ்வொரு Exam-க்கும் 4 படிகள் || big
| Step 1, theory-ஐ கதையா புரிஞ்சுக்கிறது. Step 2, calculation. Step 3, ஞாபகம் வச்சுக்க shortcut. Step 4, இதை real market-ல எப்படி use பண்றது. || கதை → கணக்கு → Shortcut → Real Market || flow
| ஒவ்வொரு video-ம் முடியும்போது, exam மாதிரியே questions வரும். Video-ஐ நிறுத்தி, நீங்க முதல்ல பதில் சொல்லுங்க. || ஒவ்வொரு வீடியோலயும் கேள்விகள் || tick
| இதோட அடுத்த topic-ஐ, அடுத்த video-ல பாக்கலாம். || Next Topic: Next Video ||
| [Summary | desk with a notebook showing a summary]
| Summary. 5A, Mutual Fund, pass 50, negative இல்ல. 15, Research Analyst, pass 60. 8, Derivatives, pass 60. || Mutual Fund | 50 / Research Analyst | 60 / Equity Derivatives | 60 || tab:Pass Mark
| இந்த exams-ஓட official syllabus, register பண்ற link, எல்லாமே description-ல இருக்கு. Click பண்ணி check பண்ணிக்கோங்க. || Official Links: Description-ல || 
| நீங்க எந்த exam எழுதப் போறீங்க? 5, 15, 8, ஒரு number-ஐ மட்டும் comment பண்ணுங்க. || Comment: உங்க Exam பேர் || big
| [End | the three men wave; like, share, comment, subscribe buttons pressed by a finger]
| பிடிச்சிருந்தா ஒரு like பண்ணிடுங்க, friends-க்கும் share பண்ணுங்க. || Like & Share பண்ணுங்க || end
| Next என்ன video வேணும்னு comment பண்ணுங்க. Subscribe பண்ணிக்கோங்க. Thank you! || Comment & Subscribe || end


## Sample script: Galaxy Tech Corner

| # title: AI Agent-னா என்ன? டீக்கடை Example-ல புரிஞ்சுக்கோங்க | Chatbot vs AI Agent Tamil
| # desc: Chatbot-க்கும் AI Agent-க்கும் என்ன difference, ஒரு agent-க்கு வேணும்கிற 4 things, உங்க business-ல எங்க ஆரம்பிக்கலாம், என்ன கவனிக்கணும். உங்க business-க்கு automation வேணும்னா galaxytechcorner.com
| # src: https://www.anthropic.com/engineering/building-effective-agents
| # cuts: cuts/gtc001.txt
| # short: 1-4,21-28
| # src: concept lesson, no outside figures ; the time sums are examples worked out in the video
| [Hook | dark bedroom, phone lights up with a customer message, man asleep]
| நீங்க தூங்கும்போது கூட, உங்க கடைக்கு வர்ற message-க்கு, யாராவது பதில் சொன்னா எப்படி இருக்கும்? || ராத்திரி 11 மணி: யார் பதில் சொல்வாங்க? || big
| அப்படி ஒரு ஆள் இருக்கு. அது தான், AI Agent! வாங்க, எப்படினு பாக்கலாம். || AI Agent || big
| This is Jeeva, welcome to Galaxy Tech Corner! || Welcome to Galaxy Tech Corner || logo
| [Problem | shop owner in the morning reading an old message, customer already gone]
| Night 11 o'clock-க்கு, ஒரு customer message அனுப்புறார். நீங்க தூங்கிட்டீங்க. || 11 PM: புது Customer Message || big
| காலைல நீங்க பாக்கும்போது, அவர் வேற கடைல வாங்கிட்டார். || காலைல: Customer போயிட்டார் || warn
| இந்த problem-க்கு தான் இன்னைக்கு solution பாக்கப் போறோம். மொத்தம் 5 things. || இன்னைக்கு: 5 விஷயம் || big
| (gap)
| Number 1, chatbot-க்கும் AI agent-க்கும் என்ன difference? || Chatbot vs AI Agent || list:1
| (gap)
| Number 2, ஒரு agent-க்கு என்னென்ன வேணும்? || Agent-க்கு என்ன வேணும்? || list:2
| (gap)
| Number 3, இது ஒரு நாள்ல எவ்வளவு time save பண்ணும்? || எவ்வளவு நேரம் மிச்சம்? || list:3
| (gap)
| Number 4, என்ன risk இருக்கு? || என்ன Risk? || list:4
| (gap)
| Number 5, நீங்க எங்க ஆரம்பிக்கணும்? || எங்க ஆரம்பிக்கணும்? || list:5
| (gap)
| [1 Difference | real tea shop, tea master pouring tea, customer pointing at the menu board]
| Number 1. இப்போ பாத்தீங்கன்னா, ஒரு டீக்கடைக்கு போறீங்க. வெளியே ஒரு menu board இருக்கு. || டீக்கடை: Menu Board || big
| Tea 15 rupees, coffee 20 rupees. Board-ஐ பாத்தா பதில் கிடைக்கும். || டீ ₹15, காபி ₹20 || list
| ஆனா அந்த board உங்களுக்கு டீ போட்டு கொடுக்குமா? கொடுக்காது. || Board டீ போட்டு தராது || warn
| Chatbot-ம் அப்படி தான். கேள்வி கேட்டா பதில் சொல்லும். அவ்வளவு தான். || Chatbot: கேள்வி → பதில் || flow
| இப்போ டீ மாஸ்டரை பாருங்க. நீங்க "ஒரு டீ, sugar கம்மி"-னு சொல்றீங்க. || இப்போ டீ மாஸ்டர் || big
| அவர் order-ஐ புரிஞ்சுக்குவார். டீ போடுவார். காசு வாங்குவார். பால் தீர்ந்தா, வாங்கிட்டு வர சொல்லுவார். || Order → டீ → காசு → பால் Stock || flow
| யாரும் ஒவ்வொரு step-ஐயும் சொல்லித் தரல. வேலையை முடிக்கிறது தான் அவரோட goal. || ஒரே Goal: வேலையை முடிக்கணும் || tick
| இது தான் AI agent. பதில் மட்டும் இல்ல, வேலையையே முடிக்கும். || பதில் மட்டும் vs வேலையும் முடியும் || compare
| ஞாபகம் வச்சுக்க ஒரு line. Chatbot பேசும், agent பண்ணும். || Chatbot பேசும், Agent பண்ணும் || compare
| [1 Real shop | cake shop counter, man packing a cake while the phone replies by itself]
| ஒரு real example பாக்கலாம். சுரேஷ், ஒரு cake shop வச்சிருக்கார். || உதாரணம்: சுரேஷ் Cake Shop || big
| Customer message: "Saturday 1 kg chocolate cake வேணும்." || "Saturday 1 kg Chocolate Cake வேணும்" || 
| Chatbot-ஆ இருந்தா, "1 kg cake 650 rupees"-னு சொல்லிட்டு நின்னுடும். || Chatbot: "₹650." அவ்வளவு தான் || 
| Agent என்ன பண்ணும்? First, Saturday-க்கு எத்தனை orders இருக்குனு பாக்கும். || Saturday Orders பார்க்கும் || tick
| Next, cake-ல என்ன பேர் எழுதணும்னு கேக்கும். || Cake-ல என்ன பேர்னு கேக்கும் || tick
| அப்புறம், Google Sheet-ல order-ஐ எழுதும். || Google Sheet-ல எழுதும் || tick
| கடைசியா, சுரேஷுக்கு ஒரு message அனுப்பும். "New order வந்திருக்கு, okay-வா?" || சுரேஷுக்கு: "New Order. Okay-வா?" || tick
| சுரேஷ் பண்ண வேண்டியது, "okay"-னு ஒரே ஒரு word. || சுரேஷ் வேலை: ஒரே வார்த்தை || big
| [2 Four things | notebook with a list and a pen]
| Number 2. ஆக்சுவலா, ஒரு AI agent-க்கு 4 things வேணும். அது என்ன 4 things? || Agent-க்கு 4 விஷயம் வேணும் || big
| (gap)
| Number 1, goal. என்ன வேலை, எப்போ முடிஞ்சதுனு தெளிவா சொல்லணும். || Goal: என்ன வேலை? || list:1
| (gap)
| Number 2, brain. அதாவது ChatGPT, Claude, Gemini மாதிரி ஒரு AI model. || Brain: AI Model || list:2
| (gap)
| Number 3, tools. WhatsApp, email, Google Sheet, calendar. Agent-ஓட கை, கால் இது தான். || Tools: WhatsApp, Email, Sheet || list:3
| (gap)
| Number 4, memory. பழைய customer என்ன வாங்கினார், என்ன பிடிக்கும்னு ஞாபகம் வச்சுக்கிறது. || Memory: பழைய Customers || list:4
| (gap)
| இதுல ஒண்ணு இல்லனாலும் என்ன ஆகும்? || ஒண்ணு இல்லனா? || big
| Goal இல்லனா, என்ன பண்ணணும்னே தெரியாது. || Goal இல்ல = வழி தெரியாது || compare
| Tools இல்லனா, வெறும் பேச்சு தான். அது பழையபடி chatbot ஆகிடும். || Tools இல்ல = வெறும் Chatbot || compare
| Memory இல்லனா, தினமும் வர்ற customer-ஐ கூட, புது ஆள் மாதிரி கேள்வி கேக்கும். || Memory இல்ல = தினமும் அதே கேள்வி || compare
| சோ, எந்த software வாங்கினாலும், இந்த 4 things இருக்கானு check பண்ணுங்க. || Goal, Brain, Tools, Memory || list
| [3 Time | calculator and a notebook on a wooden table]
| Number 3. இது எவ்வளவு time save பண்ணும்? Calculate பண்ணி பாக்கலாம். || எவ்வளவு நேரம் மிச்சம்? || big
| உங்களுக்கு 1 day-க்கு 40 messages வருதுனு வச்சுப்போம். ஒவ்வொண்ணுக்கும் 3 minutes. || 40 Messages, ஒண்ணுக்கு 3 நிமிஷம் || 
| 40 into 3, equal to 120 minutes. அதாவது, daily 2 hours! || 40 × 3 = 120 நிமிஷம் || calc:40*3=120
| 1 month-க்கு, 2 hours into 30 days, equal to 60 hours. || 2 × 30 = மாசம் 60 மணி நேரம் || calc:2*30=60
| இதுல 50% messages ஒரே மாதிரி கேள்வி தான். Price என்ன, address எங்க, open-ஆ இருக்கா, இந்த மாதிரி. || திரும்ப திரும்ப அதே கேள்வி || 
| அந்த 50%-ஐ மட்டும் agent பாத்தா கூட, 60 divided by 2, 30 hours மிச்சம்! || 60 ÷ 2 = 30 மணி நேரம் மிச்சம் || calc:60/2=30
| இது ஒரு example calculation தான். உங்க messages count-ஐ போட்டு, நீங்களே calculate பண்ணி பாருங்க. || உதாரணம். உங்க கணக்கை போடுங்க || 
| அந்த 30 hours-ல, நீங்க புது customers-ஐ பாக்கலாம். இல்ல, வீட்டுல family-யோட இருக்கலாம். || 30 மணி நேரம் உங்களுக்கு || tick
| [Try it | real screen recording: a chat window, first the wrong answer, then the right one]
| இப்போ இதை நேர்ல try பண்ணி பாக்கலாம். உங்க phone-ல, ஏதாவது ஒரு AI app-ஐ open பண்ணுங்க. || இப்போ நேர்ல பார்க்கலாம் || big
| முதல்ல, எதுவுமே சொல்லாம கேக்கலாம். "என் கடைல 1 kg cake எவ்வளவு?" || "என் கடைல 1 kg Cake எவ்வளவு?" || 
| அதுக்கு உங்க price தெரியாது. சோ, தெரியாதுனு சொல்லும், இல்லனா ஒரு price-ஐ guess பண்ணும். || முன்னாடி: தெரியாது, இல்லனா Guess || warn
| இப்போ அதே chat-ல, 3 lines type பண்ணுங்க. || இப்போ 3 வரி எழுதுங்க || big
| (gap)
| Line 1, "நீ என் cake shop-ஓட helper." இது தான் goal. || "நீ என் Cake Shop-ஓட Helper" || list:1
| (gap)
| Line 2, "1 kg cake 650 rupees, half kg 350 rupees. Shop time, 9 AM to 9 PM." || விலை + கடை நேரம் || list:2
| (gap)
| Line 3, "இந்த list-ல இல்லாத கேள்வி வந்தா, owner-கிட்ட கேட்டு சொல்றேன்னு சொல்லு." || "List-ல இல்லயா? Owner-கிட்ட கேளு" || list:3
| (gap)
| இப்போ அதே கேள்வியை திரும்ப கேளுங்க. 650 rupees-னு சரியா பதில் வரும். || அப்புறம்: ₹650, சரி! || tick
| பாத்தீங்களா? AI அதே தான். நாம கொடுத்த 3 lines தான் பதிலை மாத்துச்சு. || அதே AI, நல்ல பதில் || compare
| இதை உங்க WhatsApp-ஓட connect பண்ணி, order-ஐ sheet-ல எழுத வச்சா, அது தான் agent. அதை அடுத்தடுத்த videos-ல step by step பண்ணலாம். || + WhatsApp + Sheet = Agent || flow
| [4 Risks | man stops his hand just before pressing a payment button on a laptop]
| Number 4, risk. இதை நிறைய பேர் சொல்ல மாட்டாங்க. || Risk: இதை முதல்ல தெரிஞ்சுக்கோங்க || warn
| (gap)
| Risk 1. AI சில நேரம் தப்பா பதில் சொல்லும். அதுவும் ரொம்ப confident-ஆ சொல்லும். || தப்பையும் Confident-ஆ சொல்லும் || list:1
| அதனால price list, timing, address, இதை நீங்க எழுதி கொடுக்கணும். அதை மட்டும் வச்சு பதில் சொல்ல சொல்லணும். || உங்க விலை List-ஐ கொடுங்க || tick
| (gap)
| Risk 2. பணம். Refund, discount, payment, இதை agent-ஐ தனியா முடிவு பண்ண விடாதீங்க. || பணம்: முடிவு உங்களுது || list:2
| Agent உங்களுக்கு message அனுப்பட்டும். Okay சொல்றது நீங்களா இருக்கட்டும். || Agent கேக்கும் → நீங்க Okay சொல்வீங்க || flow
| (gap)
| Risk 3. Privacy. Customer-ஓட phone number, address உங்க கிட்ட ஒரு நம்பிக்கைல கொடுத்தது. || Customer விவரம் || list:3
| Password, OTP, bank details, இதை எந்த AI-க்கும் கொடுக்காதீங்க. || Password, OTP கொடுக்காதீங்க || warn
| ஒரே line-ல சொல்லணும்னா, வேலை AI பண்ணட்டும். பொறுப்பு நம்ம கிட்ட இருக்கட்டும். || வேலை: AI, பொறுப்பு: நீங்க || compare
| [5 Start | man writing his daily jobs in a notebook, ticking one of them]
| Number 5. எங்க ஆரம்பிக்கிறது? 3 steps தான். || 3 படிகள் || big
| (gap)
| Step 1. இந்த 1 week, நீங்க திரும்ப திரும்ப பண்ற வேலைகளை எழுதுங்க. || திரும்ப பண்ற வேலையை எழுதுங்க || list:1
| (gap)
| Step 2. அதுல ரொம்ப easy-ஆன ஒண்ணை மட்டும் எடுங்க. முதல்லயே எல்லாத்தையும் மாத்தாதீங்க. || Easy-ஆன ஒண்ணை எடுங்க || list:2
| (gap)
| Step 3. முதல் 2 weeks, agent எழுதுற ஒவ்வொரு பதிலையும் நீங்க check பண்ணுங்க. நம்பிக்கை வந்த பிறகு விடுங்க. || 2 வாரம், எல்லா பதிலும் Check || list:3
| (gap)
| எந்த வேலை நல்ல start? "Open-ஆ இருக்கா, price என்ன"-னு வர்ற கேள்விகள். தப்பானாலும் பெரிய loss இல்ல. || நல்ல ஆரம்பம்: சாதாரண கேள்விகள் || tick
| எதை முதல்ல தொடக்கூடாது? பணம் சம்பந்தப்பட்டது, complaint, medical மாதிரி விஷயங்கள். || முதல்ல வேண்டாம்: பணம், Complaint || warn
| [Myths | three sticky notes on a cork board]
| AI agent பத்தி 3 தப்பான நம்பிக்கைகள் பாக்கலாம். || 3 தப்பான நம்பிக்கைகள் || big
| (gap)
| Myth 1. Coding தெரிஞ்சா தான் பண்ண முடியும். அப்படி இல்ல. Boxes-ஐ line போட்டு connect பண்ற மாதிரி tools இருக்கு. || Coding வேணுமா? அவசியம் இல்ல || list:1
| அதை step by step எப்படி பண்றதுனு, இந்த channel-லயே அடுத்தடுத்த videos-ல பாக்கலாம். || அடுத்த Videos: Step by Step || tick
| (gap)
| Myth 2. Agent வச்சா staff-ஐ வேலைய விட்டு அனுப்பிடலாம். இல்ல. திரும்ப திரும்ப பண்ற வேலை தான் குறையும். || Staff தேவையில்லயா? தப்பு || list:2
| ஒரு கோபமான customer-ஐ சமாதானம் பண்ண, இன்னைக்கும் ஒரு மனுஷன் தான் வேணும். || கோபமான Customer-க்கு மனுஷன் வேணும் || tick
| (gap)
| Myth 3. ஒரு தடவை setup பண்ணிட்டா, அதுக்கப்புறம் பாக்கவே வேண்டாம். தப்பு! || ஒரு தடவை Setup போதுமா? போதாது || list:3
| Price மாறும், offer மாறும், timing மாறும். அதை agent-க்கு update பண்ணணும். || Price, Offer, Timing மாத்துங்க || tick
| புது staff-க்கு சொல்லித் தர்ற மாதிரி தான் இதுவும். முதல்ல சொல்லித் தரணும், அப்புறம் கவனிக்கணும். || புது Staff மாதிரி சொல்லித் தாங்க || compare
| [Who | hotel, clinic and tuition centre name boards]
| யாருக்கெல்லாம் இது use ஆகும்? || யாருக்கு Use ஆகும்? || big
| Hotel-ல table booking. Clinic-ல appointment. Tuition center-ல fees reminder. || Booking, Appointment, Fees Reminder || list
| Real estate-ல site visit time fix பண்றது. Textile shop-ல "stock இருக்கா"-ங்கிற கேள்வி. || Site Visit, Stock Check || list
| பெரிய company தான் use பண்ணணும்னு இல்ல. ஒரே ஒரு ஆள் நடத்துற கடைக்கு தான் இது ரொம்ப தேவை. || சின்ன கடைக்கு தான் அதிகம் தேவை || tick
| [Summary | man pointing with a stick at four things on a screen]
| Summary. Chatbot பேசும், agent வேலையை முடிக்கும். || Chatbot பேசும், Agent முடிக்கும் || compare
| Goal, brain, tools, memory. இந்த 4 things வேணும். || Goal, Brain, Tools, Memory || list
| பணம், password, இது ரெண்டும் எப்பவும் உங்க கைல. || பணம், Password: உங்க கைல || warn
| உங்க business-க்கு AI automation, website, app, CRM, இந்த மாதிரி எந்த service வேணும்னாலும், எங்களை contact பண்ணுங்க. Link description-ல இருக்கு. || galaxytechcorner.com || big
| [End | finger presses like, share, save, comment, subscribe one by one]
| Like பண்ணுங்க, share பண்ணுங்க. இதை save பண்ணி வச்சுக்கோங்க, future-ல use ஆகும். || Like, Share, Save || end
| Next என்ன video வேணும்னு comment பண்ணுங்க. Subscribe பண்ணிக்கோங்க. Thank you! || Comment & Subscribe || end


## Sample script: Wallet & Wall Street

| # title: Full Coverage Isn't Full: The Deductible Math on Your Car Insurance
| # desc: Liability, collision, comprehensive, deductibles and the break-even calculation most drivers skip. Educational only.
| # cuts: cuts/wallet001.txt
| # short: 1-4,27-36
| # src: https://www.bankrate.com/insurance/car/average-cost-of-car-insurance/
| [Hook | rainy street, silver sedan with a dented front bumper]
| Your car gets hit in a parking lot. The repair bill is nine hundred dollars. || Repair Bill: $900 || big
| You have full coverage. So why does your insurer pay you nothing? || Insurance Pays: $0. Why? || big
| Come on, let's find out. || Let's Find Out || 
| This is Jeeva, welcome to Wallet and Wall Street. || Welcome to Wallet & Wall Street || logo
| [The promise | driver holding a repair bill beside the dented car]
| No trick. No fine print scam. Just one number on your policy that most people never think about. || One Number Decides || 
| Quick note. This is education, not personal insurance advice. Rules and prices vary by state. || Education Only. Rules Vary by State || 
| [The label | insurance folder open on a kitchen table]
| First, a surprise. Full coverage is not an official product. It's a nickname. || "Full Coverage" is a Nickname || big
| It usually means three separate coverages bundled together. || 3 Coverages in One Bundle || 
| (gap)
| Number one, liability. This pays for the other person, when the crash is your fault. Their car, their injuries. || Liability: Pays the Other Person || list:1
| Notice what's missing. It pays nothing for your own car. || Your Car: Not Covered || warn
| (gap)
| Number two, collision. This one repairs your car after you hit another car, a pole, or a wall. || Collision: Your Car, After a Crash || list:2
| (gap)
| Number three, comprehensive. Think of everything that isn't a crash. Theft, hail, fire, a falling branch, a deer. || Comprehensive: Theft, Hail, Deer || list:3
| Here's a memory trick. Collision is what you hit. Comprehensive is what hits you. || You Hit It vs It Hits You || compare
| It isn't perfect, but it gets you through most cases. Even the deer counts as comprehensive. || Deer = Comprehensive || tick
| [What it costs | calculator beside a car key]
| So what does all this cost? Averages differ by source, because each one uses a different sample driver. || What Does it Cost? || big
| Bankrate's 2026 figure is roughly twenty seven hundred dollars a year for full coverage. || About $2,700 a Year || 
| State minimum coverage is closer to eight hundred dollars. || Minimum: About $800 a Year || compare
| The difference is nineteen hundred dollars a year. || $2,700 − $800 = $1,900 || calc:2700-800=1900
| That sounds like easy savings. But remember what you give up. Your own car. || Cheaper, but Your Car is On You || warn
| [The number | close up of a policy page, one line highlighted]
| Now, the number I promised you. The deductible. || The Deductible || big
| Your deductible is the part of the repair you pay first, before insurance pays a cent. || You Pay First. Then They Pay || flow
| In our parking lot story, the repair was nine hundred. The deductible was one thousand. || Repair $900, Deductible $1,000 || compare
| Nine hundred is smaller than one thousand. So the whole bill lands on you. || You Pay All $900 || 
| Change the story. The repair is four thousand dollars. || Now: a $4,000 Repair || 
| Four thousand, minus one thousand, equals three thousand. That's what insurance pays. || $4,000 − $1,000 = $3,000 || calc:4000-1000=3000
| [Break-even | two jars of coins, one bigger]
| Here's where the money is. A higher deductible usually means a lower premium. || Higher Deductible, Lower Premium || big
| Say you have two quotes. A five hundred dollar deductible costs two thousand a year. || $500 Deductible: $2,000 a Year || compare
| A one thousand dollar deductible costs seventeen fifty a year. || $1,000 Deductible: $1,750 a Year || compare
| You save two hundred fifty dollars every year. || Savings: $250 a Year || calc:2000-1750=250
| But if you crash, you pay five hundred more. || Extra Risk: $500 || calc:1000-500=500
| So divide the extra risk by the savings. Five hundred, divided by two fifty, equals two years. || $500 ÷ $250 = 2 Years || calc:500/250=2
| That's your break-even. Go two years without a claim, and the higher deductible wins. || No Claim for 2 Years = You Win || tick
| One claim in the first year, and the lower deductible wins. || Claim in Year 1 = You Lose || warn
| Remember it as risk over reward. Extra deductible, divided by yearly savings. || Extra Deductible ÷ Yearly Savings || big
| Now try a bad deal. Same extra five hundred of risk, but you only save forty dollars a year. || Only $40 Saved a Year? || 
| Five hundred divided by forty is twelve and a half years. That's a long wait. || $500 ÷ $40 = 12.5 Years || calc:500/40=12.5
| Most people would pass on that one. || Weak Deal || warn
| And one rule beats all the math. Never pick a deductible you couldn't pay tomorrow morning. || Can You Pay it Tomorrow? || big
| [Small claim | man on a phone photographing a cracked tail light, estimate sheet in his other hand]
| Now a question almost everyone gets wrong. Should you file every claim? || File Every Claim? || big
| Say someone cracks your tail light. The repair costs twelve hundred dollars. || Repair: $1,200 || 
| Your deductible is one thousand. So insurance would hand you two hundred. || $1,200 − $1,000 = $200 || calc:1200-1000=200
| But a claim can raise your premium at renewal. How much depends on your insurer, your state, and whose fault it was. || A Claim Can Raise Your Premium || warn
| Suppose it goes up fifteen dollars a month for three years. || Example: +$15 a Month, 3 Years || 
| Fifteen times thirty six is five hundred forty dollars. You collected two hundred, and paid back five hundred forty. || $15 × 36 = $540 || calc:15*36=540
| So for a small repair, get the estimate first, then compare. For a big one, or if anyone is hurt, report it right away. || Small Repair? Compare First || tick
| [Old car | older hatchback in a driveway]
| Next question. When does it make sense to drop collision and comprehensive? || When to Drop Coverage? || big
| Insurance won't pay more than the car is worth. That's called actual cash value. || Payout Limit = Car's Value || 
| Say your car is worth three thousand dollars, with a one thousand dollar deductible. || Car $3,000, Deductible $1,000 || 
| The most you could ever collect is two thousand dollars. || Maximum Payout: $2,000 || calc:3000-1000=2000
| If those two coverages cost you six hundred a year, you'd pay that maximum in about three years. || $2,000 ÷ $600 = 3.3 Years || calc:2000/600=3.33
| A common rule of thumb says, look closely when the cost passes ten percent of the car's value. || Rule of Thumb: 10% of Car Value || 
| Here, ten percent of three thousand is three hundred. You're paying six hundred. Time to compare. || $300 Limit, You Pay $600 || calc:3000*0.10=300
| It's a guide, not a law. If losing that car would leave you stuck, the coverage may still be worth it. || A Guide, not a Law || 
| And if you have a loan or a lease, the lender almost always requires both. Check before you cut. || Loan or Lease? Check First || warn
| [Liability limits | two cars and a hospital corridor]
| Now the part that can really hurt. Liability limits. || Liability Limits || big
| You'll see three numbers, like fifty, one hundred, fifty. They're in thousands. || 50 / 100 / 50 || big
| First, fifty thousand for each injured person. || $50,000 per Person || list:1
| Second, one hundred thousand for everyone injured in that crash. || $100,000 per Accident || list:2
| Third, fifty thousand for property damage. || $50,000 Property || list:3
| Suppose you injure one person, and their bills reach eighty thousand. || One Person: $80,000 Bills || 
| Your policy pays fifty. The other thirty thousand could come from you. || $80,000 − $50,000 = $30,000 || calc:80000-50000=30000
| That's why cutting liability to the minimum can be the most expensive way to save. || Minimum Can Cost the Most || warn
| Raising your deductible risks hundreds. Lowering your liability limits risks your savings. || Hundreds vs Your Savings || compare
| [Action | person on phone with notebook, coffee]
| So here's your ten minute plan for tonight. Four steps. || 10 Minute Plan || big
| (gap)
| Step one. Open your policy and find the declarations page. It's usually the first page. || Find the Declarations Page || list:1
| (gap)
| Step two. Write down your deductibles and your three liability numbers. || Write Down the Numbers || list:2
| (gap)
| Step three. Ask for the price at two different deductibles, and run the break-even. || Get 2 Prices, Run Break-Even || list:3
| (gap)
| Step four. Get at least three quotes with identical coverage. Same limits, same deductibles. || 3 Quotes, Same Coverage || list:4
| If the coverage isn't identical, you're not comparing prices. You're comparing different products. || Compare Like with Like || tick
| And ask about discounts. Bundling, safe driving, low mileage, good student. They won't always bring them up. || Ask About Discounts || 
| [Close | silver sedan driving at sunset]
| Let's lock it in. Collision is what you hit. Comprehensive is what hits you. || Collision vs Comprehensive || list:1
| The deductible is what you pay first. || Deductible: You Pay First || list:2
| And break-even is the extra deductible, divided by the yearly savings. || Break-Even Formula || list:3
| What's your deductible right now? If you had to look it up, tell me in the comments. No judgment. || Do You Know Your Deductible? || big
| Next time, one line on your credit card statement that can turn two thousand dollars into more than eleven years of payments. || Next: The Minimum Payment Trap || 
| [End | finger presses like, share, comment, subscribe one by one]
| If this helped, hit like and share it with a friend who drives. || Like & Share || end
| Tell me what you want next in the comments, and subscribe. Thank you! || Comment & Subscribe || end


## Sample script: வழித்தோன்றல்

| # title: யாதும் ஊரே யாவரும் கேளிர்: முழுப் பாடலும் பொருளும் | புறநானூறு
| # src: https://www.projectmadurai.org/pmworks.html ; https://www.tamilvu.org/
| # desc: கணியன் பூங்குன்றனார் பாடிய புறநானூற்றுப் பாடல் முழுமையாக, வரிக்கு வரி பொருளுடன், இன்றைய வாழ்க்கைக்கு.
| # cuts: cuts/vazhi001.txt
| # short: 1-4,30-37
| # poem: purananuru:192
| [தொடக்கம் | river at dawn with a small wooden raft]
| யாதும் ஊரே, யாவரும் கேளிர். இந்த வரி நம் எல்லோருக்கும் தெரியும். ஆனால், அடுத்த பன்னிரண்டு வரிகள் என்ன சொல்கின்றன தெரியுமா? || அடுத்த பன்னிரண்டு வரிகள்? || big
| கவலை இல்லாமல் வாழும் வழி, அந்த வரிகளில் தான் இருக்கிறது. வாருங்கள், பார்ப்போம். || கவலை இல்லாமல் வாழும் வழி || 
| வழித்தோன்றலுக்கு அன்புடன் வரவேற்கிறோம். || வழித்தோன்றலுக்கு அன்புடன் வரவேற்கிறோம் || logo
| [புலவர் | stone pillar and an old temple wall with inscriptions in a small village]
| இன்று நாம் காணும் பாடல், புறநானூற்றில் நூற்றுத் தொண்ணூற்று இரண்டாம் பாடல். பாடியவர், கணியன் பூங்குன்றனார். || புறநானூறு · கணியன் பூங்குன்றனார் || 
| பூங்குன்றம் என்பது அவருடைய ஊர். இன்று அந்த ஊரை, சிவகங்கை மாவட்டத்தின் மகிபாலன்பட்டி என்று சொல்கிறார்கள். || பூங்குன்றம் = இன்றைய மகிபாலன்பட்டி || 
| அந்த ஊர்க் கோயிலின் கல்வெட்டிலும், பூங்குன்றம் என்ற பெயர் இருக்கிறது. || கல்வெட்டில் பூங்குன்றம் || 
| கணியன் என்றால், காலத்தைக் கணித்துச் சொல்பவர். காலத்தைக் கணித்தவர், வாழ்க்கையையும் கணித்துச் சொன்ன பாடல் இது. || கணியன் = காலத்தைக் கணிப்பவர் || big
| முதலில் முழுப் பாடலையும் கேளுங்கள். || முழுப் பாடல் || big
| (gap)
| [பாடல் | palm leaf manuscript and an oil lamp]
| யாதும் ஊரே; யாவரும் கேளிர்; || யாதும் ஊரே ; யாவரும் கேளிர் ; || poem
| தீதும் நன்றும் பிறர்தர வாரா; || தீதும் நன்றும் பிறர்தர வாரா ; || poem
| நோதலும் தணிதலும் அவற்றோ ரன்ன; || நோதலும் தணிதலும் அவற்றோ ரன்ன ; || poem
| சாதலும் புதுவது அன்றே; வாழ்தல் || சாதலும் புதுவது அன்றே ; வாழ்தல் || poem
| இனிதுஎன மகிழ்ந்தன்றும் இலமே; முனிவின், || இனிதுஎன மகிழ்ந்தன்றும் இலமே; முனிவின், || poem
| இன்னா தென்றலும் இலமே; மின்னொடு || இன்னா தென்றலும் இலமே; ‘மின்னொடு || poem
| வானம் தண்துளி தலைஇ, ஆனாது || வானம் தண்துளி தலைஇ, ஆனாது || poem
| கல்பொருது இரங்கும் மல்லற் பேர்யாற்று || கல்பொருது இரங்கும் மல்லற் பேர்யாற்று || poem
| நீர்வழிப் படூஉம் புணைபோல, ஆருயிர் || நீர்வழிப் படூஉம் புணைபோல, ஆருயிர் || poem
| முறைவழிப் படூஉம் என்பது திறவோர் || முறைவழிப் படூஉம்’ என்பது திறவோர் || poem
| காட்சியின் தெளிந்தனம் ஆகலின், மாட்சியின் || காட்சியின் தெளிந்தனம் ஆகலின், மாட்சியின் || poem
| பெரியோரை வியத்தலும் இலமே; || பெரியோரை வியத்தலும் இலமே; || poem
| சிறியோரை இகழ்தல் அதனினும் இலமே. || சிறியோரை இகழ்தல் அதனினும் இலமே. || poem
| (gap)
| [இதற்கான பொருள் | open road between villages]
| இதற்கான பொருளைப் பார்ப்போம். || இதற்கான பொருள் || big
| எல்லா ஊரும் நம் ஊர் தான். எல்லா மக்களும் நம் உறவினர் தான். || எல்லா ஊரும் நம் ஊர். எல்லோரும் நம் உறவினர். || 
| தீமையும் நன்மையும், மற்றவர் தந்து நமக்கு வருவதில்லை. || தீமையும் நன்மையும் பிறர் தருவதில்லை || 
| துன்பம் வருவதும், அது தீர்வதும் கூட அப்படித் தான். நம்மிடம் இருந்தே வருகின்றன. || துன்பமும் ஆறுதலும் நம்மிடமே || 
| இறப்பு என்பது புதிய செய்தி அல்ல. பிறந்த நாள் முதல் அது இருக்கிறது. || இறப்பு புதியது அல்ல || 
| அதனால், வாழ்க்கை இனிமையானது என்று துள்ளிக் குதிப்பதும் இல்லை. வெறுப்பு வந்தால், துன்பமானது என்று ஒதுக்குவதும் இல்லை. || மிகுந்த மகிழ்ச்சியும் இல்லை, வெறுப்பும் இல்லை || 
| [ஆறு | big river in rain, raft moving with the current]
| ஏன் அப்படி? அதற்கு ஓர் அழகான காட்சியைக் காட்டுகிறார். || ஓர் அழகான காட்சி || big
| மின்னலுடன் மழை பெய்கிறது. மலையில் இருந்து பெரிய ஆறு, கற்களில் மோதி ஒலித்துக் கொண்டு ஓடுகிறது. || மின்னல், மழை, பெரிய ஆறு || 
| அந்த ஆற்றில் ஒரு தெப்பம் மிதந்து செல்கிறது. நீர் போகும் வழியில் தெப்பம் போகிறது. || நீரின் வழியே தெப்பம் || 
| அது போலத் தான் நம் உயிரும், இயற்கையின் முறைப்படி செல்கிறது. இதை அறிவுடையவர்கள் சொல்லி நாங்கள் தெளிந்து கொண்டோம் என்கிறார். || நம் வாழ்வும் அந்தத் தெப்பம் போல || 
| ஆகவே, உயர்ந்த நிலையில் இருப்பவரைப் பார்த்து வியப்பதும் இல்லை. || பெரியோரை வியப்பதில்லை || 
| எளிய நிலையில் இருப்பவரை இகழ்வதோ, அதை விடவும் இல்லை. || சிறியோரை இகழ்வது அதனினும் இல்லை || big
| [சொல் பொருள் | magnifying glass over old Tamil letters]
| இந்தப் பாடலில் சில பழைய சொற்கள் இருக்கின்றன. அவற்றைத் தெரிந்து கொண்டால், பாடல் இன்னும் நெருக்கமாகி விடும். || பழைய சொற்கள், எளிய பொருள் || big
| கேளிர் என்றால் உறவினர். நண்பர் என்ற பொருளும் உண்டு. || கேளிர் = உறவினர் || list
| நோதல் என்றால் வருந்துவது. தணிதல் என்றால் அந்த வருத்தம் குறைவது. || நோதல் = வருந்துதல் · தணிதல் = குறைதல் || list
| முனிவு என்றால் வெறுப்பு. கோபம் என்றும் சொல்லலாம். || முனிவு = வெறுப்பு || list
| மல்லல் என்றால் வளமை. மல்லற் பேர்யாறு என்றால், நீர் வளம் நிறைந்த பெரிய ஆறு. || மல்லல் = வளமை || list
| புணை என்றால் தெப்பம். மரங்களைச் சேர்த்துக் கட்டி, ஆற்றைக் கடக்கப் பயன்படுத்துவது. || புணை = தெப்பம் || list
| திறவோர் என்றால், பகுத்து அறியும் அறிவுடையவர்கள். || திறவோர் = அறிவுடையோர் || list
| இப்போது, முதல் வரியை மீண்டும் கேளுங்கள். யாதும் ஊரே, யாவரும் கேளிர். எல்லா ஊரும் நம் ஊர், எல்லோரும் நம் உறவு. || யாதும் ஊரே ; யாவரும் கேளிர் ; || big
| [ஒரு கதை | young man with a bag in the rain, old tea shop owner holding out a glass of tea]
| இதை வாழ்ந்து காட்டும் ஒரு சிறிய கதை. || ஒரு சிறிய கதை || big
| வேலை தேடி, ஓர் இளைஞர் புதிய நகரத்துக்கு வந்தார். கையில் ஒரு பை, நெஞ்சில் பயம். || புதிய நகரம், கையில் ஒரு பை || 
| இரவு நேரம். மழை. தங்க இடம் கிடைக்கவில்லை. தேநீர்க் கடையில் இருந்த ஒரு பெரியவர், என் கடையிலேயே இன்று இரவு தங்கிக்கொள் என்றார். || "இன்று இரவு இங்கேயே தங்கிக்கொள்" || 
| இளைஞர் கேட்டார். என்னை உங்களுக்குத் தெரியாதே, எப்படி நம்புகிறீர்கள்? || "என்னை உங்களுக்குத் தெரியாதே?" || 
| பெரியவர் சொன்னார். நானும் இந்த ஊருக்கு ஒரு நாள் இப்படித் தான் வந்தேன். || "நானும் இப்படித் தான் வந்தேன்" || big
| அந்தப் பெரியவர் இந்தப் பாடலைப் படித்திருக்க மாட்டார். ஆனால், அதை வாழ்ந்து கொண்டிருந்தார். || பாடலைப் படிக்கவில்லை, வாழ்ந்தார் || 
| ஊர் என்பது நாம் பிறந்த இடம் மட்டும் அல்ல. நம்மை ஏற்றுக் கொள்ளும் இடம் எல்லாம் ஊர் தான். || நம்மை ஏற்கும் இடம் எல்லாம் ஊர் || big
| [இன்றைய வாழ்க்கை | man in a busy office stopping to think, then smiling at a co-worker]
| இப்போது இந்தப் பாடலை, நம் இன்றைய வாழ்க்கைக்குக் கொண்டு வருவோம். மூன்று பாடங்கள் இருக்கின்றன. || இன்றைய வாழ்க்கைக்கு மூன்று பாடங்கள் || big
| (gap)
| முதல் பாடம். பழி போடுவதை நிறுத்துவோம். || முதல் பாடம்: பழி போட வேண்டாம் || list
| ஒரு வேலை தவறிப் போனால், அவரால் தான், இவரால் தான் என்று உடனே சொல்கிறோம். || அவரால் தான்... இவரால் தான்... || 
| தீதும் நன்றும் பிறர்தர வாரா. இன்று ஒரு தவறு நடந்தால், இதில் என் பங்கு என்ன என்று மட்டும் கேட்டுப் பாருங்கள். || இதில் என் பங்கு என்ன? || 
| அந்த ஒரு கேள்வி, கோபத்தைக் குறைக்கும். தீர்வையும் காட்டும். || கோபம் குறையும், தீர்வு தெரியும் || 
| (gap)
| இரண்டாம் பாடம். மாற்ற முடியாததை எதிர்த்துப் போராட வேண்டாம். || இரண்டாம் பாடம்: ஆற்றின் வழியே || list
| தெப்பம் ஆற்றை எதிர்த்து நீந்துவதில்லை. ஆனால் கவிழாமல் பயணம் செய்கிறது. || எதிர்த்து அல்ல, கவிழாமல் || 
| மழை, உடல்நிலை, மற்றவர் மனம். இவை நம் கையில் இல்லை. நம் முயற்சியும், நம் பேச்சும் தான் நம் கையில் இருக்கின்றன. || நம் கையில் இருப்பது: முயற்சி, பேச்சு || 
| கையில் இருப்பதைச் சரியாகச் செய்வோம். மற்றதை ஆற்றின் ஓட்டத்துக்கு விடுவோம். || கையில் இருப்பதைச் செய்வோம் || 
| (gap)
| மூன்றாம் பாடம். யாரையும் ஏற இறங்கப் பார்க்க வேண்டாம். || மூன்றாம் பாடம்: எல்லோரும் சமம் || list
| பெரிய வண்டியில் வருபவருக்கு ஒரு மரியாதை, கடையில் வேலை செய்பவருக்கு ஒரு மரியாதை. இது தான் இன்று நடக்கிறது. || இருவருக்கு இரு மரியாதை? || 
| கணியன் பூங்குன்றனார் சொல்வது, பெரியவரைக் கண்டு மயங்காதீர்கள். எளியவரை ஒருபோதும் தாழ்த்தாதீர்கள். || மயங்காதீர், தாழ்த்தாதீர் || 
| இன்று உங்களுக்கு உதவி செய்யும் ஒருவரிடம், அவர் பெயரைக் கேட்டு, நன்றி சொல்லுங்கள். அது தான் இந்தப் பாடலுக்கு நாம் செய்யும் மரியாதை. || பெயர் கேளுங்கள், நன்றி சொல்லுங்கள் || big
| [மூன்று நாள் பயிற்சி | small notebook, pen and a clay lamp on a wooden table]
| கேட்பதோடு நிற்க வேண்டாம். மூன்று நாள் மட்டும், ஒரு சிறிய பயிற்சி செய்து பார்ப்போம். || மூன்று நாள் பயிற்சி || big
| (gap)
| முதல் நாள். கோபம் வந்த ஒரு நிகழ்வை எழுதுங்கள். அதில் உங்கள் பங்கு என்ன என்று, ஒரே ஒரு வரி எழுதுங்கள். || முதல் நாள்: என் பங்கு என்ன? || list
| (gap)
| இரண்டாம் நாள். உங்களை வருத்தும் ஒன்றை எழுதுங்கள். அதை மாற்ற முடியுமா? முடியும் என்றால் செய்யுங்கள். முடியாது என்றால், ஆற்றின் ஓட்டத்துக்கு விடுங்கள். || இரண்டாம் நாள்: மாற்ற முடியுமா? || list
| (gap)
| மூன்றாம் நாள். இதுவரை பேசாத ஒருவரிடம், முதலில் நீங்கள் பேசுங்கள். அவர் உங்கள் பக்கத்து வீட்டுக்காரராகக் கூட இருக்கலாம். || மூன்றாம் நாள்: முதலில் நீங்கள் பேசுங்கள் || list
| (gap)
| யாவரும் கேளிர் என்பதை, அன்று நீங்கள் வாழ்ந்து காட்டியிருப்பீர்கள். || யாவரும் கேளிர் || big
| [மீண்டும் பாடல் | the stone inscription again, morning light moving over the letters]
| இப்போது பொருள் தெரியும். கண்களை மூடி, முக்கியமான நான்கு வரிகளை மீண்டும் கேளுங்கள். || பொருளுடன் மீண்டும் கேளுங்கள் || big
| (gap)
| யாதும் ஊரே; யாவரும் கேளிர்; || யாதும் ஊரே ; யாவரும் கேளிர் ; || poem
| தீதும் நன்றும் பிறர்தர வாரா; || தீதும் நன்றும் பிறர்தர வாரா ; || poem
| பெரியோரை வியத்தலும் இலமே; || பெரியோரை வியத்தலும் இலமே; || poem
| சிறியோரை இகழ்தல் அதனினும் இலமே. || சிறியோரை இகழ்தல் அதனினும் இலமே. || poem
| (gap)
| [நிறைவு | sunset over the same river]
| ஏறத்தாழ இரண்டாயிரம் ஆண்டுகளுக்கு முன், சாதி, நாடு, மொழி எல்லாவற்றையும் கடந்து, ஒரு தமிழர் சொன்ன வார்த்தை இது. || இரண்டாயிரம் ஆண்டுப் பழைமை || 
| இந்தப் பாடலில் உங்களுக்குப் பிடித்த வரி எது? கருத்துப் பகுதியில் எழுதுங்கள். || உங்களுக்குப் பிடித்த வரி எது? || 
| [முடிவு | lamp beside the palm leaf, buttons appear one by one]
| பிடித்திருந்தால் விருப்பம் தெரிவியுங்கள், பகிருங்கள். || விருப்பம் · பகிர்வு || end
| அடுத்து எந்தப் பாடல் வேண்டும் என்று எழுதுங்கள். வழித்தோன்றலில் இணைந்திருங்கள். நன்றி. || வழித்தோன்றல் · நன்றி || end


## Sample script: Nattu Boltu

| # title: உங்க Bike Engine உள்ள என்ன நடக்குது? 4 Strokes + எப்படி Care பண்றது
| # desc: Four stroke engine எப்படி work ஆகுது, engine oil, chain, spark plug care, cost calculation. Nattu Boltu.
| # cuts: cuts/nattu001.txt
| # short: 1-6,16-32
| [Hook | motorcycle at a red signal, engine idling]
| உங்க bike 60 kilometre speed-ல போகும்போது, engine உள்ள 1 second-க்கு சுமார் 40 blasts நடக்குது! அது எப்படி சக்கரத்தை சுத்த வைக்குது? || 1 Second-க்கு 40 வெடி! || big
| வாங்க, engine-ஐ வெட்டி உள்ள போய் பாக்கலாம். || வெட்டி உள்ள பார்க்கலாம் || 
| Welcome to Nattu Boltu! || Welcome to Nattu Boltu || logo
| [Sound | hand on the throttle, needle rising, engine case turning to glass]
| ஆக்சுவலா, உள்ள 40 வெடி நடக்குது. ஆனா உங்களுக்கு அது ஒரு smooth சத்தமா மட்டும் தான் கேக்குது. || வெளிய கேக்குறது Smooth சத்தம் மட்டும் || 
| கடைசியில, engine 10 years நல்லா இருக்க என்ன பண்ணணும்னும் சொல்றேன். || கடைசியில: Care Tips || 
| [Parts | cutaway engine with piston, rod, crank, two valves]
| முதல்ல உள்ள இருக்குற parts-ஐ பாக்கலாம். மொத்தம் 6 parts தான், ஓகேவா? || 6 முக்கிய Parts || big
| (gap)
| Number 1, cylinder. ஒரு இரும்பு குழாய் மாதிரி. எல்லா வேலையும் இதுக்குள்ள தான் நடக்கும். || Cylinder: குழாய் || list:1
| (gap)
| Number 2, piston. அந்த குழாய்க்குள்ள மேலயும் கீழயும் ஓடுற ஒரு மூடி. || Piston: மேல கீழ ஓடும் மூடி || list:2
| (gap)
| Number 3, connecting rod. Piston-ஐயும் கீழ இருக்குற shaft-ஐயும் சேக்குற கை. || Connecting Rod: சேர்க்கிற கை || list:3
| (gap)
| Number 4, crankshaft. மேல கீழ போற அசைவை, வட்டமா சுத்துற அசைவா மாத்துறது இது தான். || Crankshaft: சுத்த வைக்கும் || list:4
| Cycle pedal-ஐ நினைச்சு பாருங்க. உங்க கால் மேல கீழ போகுது. ஆனா சக்கரம் வட்டமா சுத்துது. அதே idea. || Cycle Pedal மாதிரி || compare
| (gap)
| Number 5, valves. 2 doors மாதிரி. ஒண்ணு உள்ள விட, ஒண்ணு வெளிய அனுப்ப. || 2 Valves: உள்ள, வெளிய || list:5
| (gap)
| Number 6, spark plug. உள்ள தீப்பொறி போடுறது. || Spark Plug: தீப்பொறி || list:6
| [Stroke 1 | piston moving down, intake valve open, blue mist entering]
| இப்போ பாத்தீங்கன்னா, வேலை ஆரம்பிக்குது. இதுக்கு பேரு 4 stroke engine. ஏன்னா, 4 steps. || 4 Strokes || big
| Stroke-னா என்ன? Piston மேல இருந்து கீழ, இல்ல கீழ இருந்து மேல ஒரு முறை போறது. || 1 Stroke = ஒரு முறை மேல அல்லது கீழ || 
| (gap)
| Number 1, intake. || Intake: இழு || list:1
| Inlet valve திறக்குது. Piston கீழ போகுது. || Valve திறக்கும், Piston கீழ போகும் || flow
| Injection-ல மருந்தை இழுக்கிற மாதிரி, air-ம் petrol-ம் கலந்த mixture உள்ள இழுக்கப்படுது. || காத்து + Petrol || big
| ஒரு ஆச்சரியம் தெரியுமா? உள்ள போறதுல petrol ரொம்ப கொஞ்சம். 1 gram petrol-க்கு, சுமார் 14.7 grams air வேணும். || 1 g Petrol : 14.7 g காத்து || compare
| அதனால தான் air filter அடைச்சா, bike இழுக்கவே இழுக்காது. || Filter அடைச்சா = இழுக்காது || warn
| [Stroke 2 | piston moving up, both valves shut, mixture glowing brighter]
| (gap)
| Number 2, compression. || Compression: நசுக்கு || list:2
| 2 valves-உம் மூடிடுச்சு. Piston மேல வருது. உள்ள இருக்குற mixture-ஐ நசுக்குது. || 2 Valves மூடும், Piston மேல வரும் || flow
| 10 rooms-ல இருக்குற கூட்டத்தை, 1 room-ல அடைக்கிற மாதிரி, அவ்வளவு tight! || 10-ல 1 பங்கா சுருங்கும் || big
| நசுக்கும்போது அது சூடாகும். Cycle pump அடிக்கும்போது அடியில சூடாகுமே, அதே தான். || நசுக்கினா சூடாகும் || 
| [Stroke 3 | spark and orange flame pushing piston down]
| (gap)
| Number 3, power. இது தான் முக்கியமான stroke. || Power: வெடி || list:3
| Spark plug ஒரு தீப்பொறி போடுது. Mixture பத்திக்குது. || தீப்பொறி! || big
| Gas வேகமா விரிவடையும். Piston-ஐ கீழ தள்ளும். || சூடான Gas, Piston-ஐ தள்ளும் || flow
| இந்த ஒரு stroke-ல தான் சக்தி கிடைக்குது. மத்த 3 strokes, சக்தியை செலவு பண்ணுது. || இதுல மட்டும் தான் சக்தி || big
| சோ, மத்த 3 strokes-க்கு சக்தி எங்க இருந்து வருது? || மத்த 3-க்கு சக்தி எங்க? || big
| அங்க தான் flywheel வருது. கனமான ஒரு சக்கரம். ஒரு முறை வேகமா சுத்த விட்டா, அது நிக்காம சுத்தும். || Flywheel: நிக்காம சுத்தும் || 
| குழந்தைங்க விளையாடுற பம்பரம் மாதிரி. அந்த வேகத்துல தான் மத்த 3 strokes-ம் நடக்குது. || பம்பரம் மாதிரி || compare
| [Stroke 4 | piston rising, exhaust valve open, grey smoke leaving]
| (gap)
| Number 4, exhaust. || Exhaust: வெளியேத்து || list:4
| Exhaust valve திறக்குது. Piston மேல வந்து, எரிஞ்ச புகையை வெளிய தள்ளுது. || எரிஞ்ச புகை வெளிய || flow
| அந்த புகை தான் silencer வழியா வெளிய வருது. உடனே மறுபடியும் intake. || மறுபடியும் Intake || flow
| ஞாபகம் வச்சுக்க 4 words. இழு, நசுக்கு, வெடி, வெளியேத்து. || இழு, நசுக்கு, வெடி, வெளியேத்து || big
| [Maths | speedometer and calculator]
| இப்போ அந்த 40 வெடி கணக்கு சரியானு பாக்கலாம். || 40 வெடி, கணக்கு சரியா? || big
| 60 kilometre speed-ல, ஒரு சின்ன bike engine சுமார் 4,800 RPM-ல சுத்துதுனு வச்சுப்போம். || உதாரணம்: 4,800 RPM || 
| RPM-னா, ஒரு minute-ல எத்தனை சுத்து. Second-க்கு மாத்த, 60-ஆல divide பண்ணுங்க. || 4,800 ÷ 60 = Second-க்கு 80 சுத்து || calc:4800/60=80
| 4 strokes முடிய, crankshaft 2 rounds சுத்தணும். 2 rounds-க்கு 1 blast. || 2 சுத்து = 1 வெடி || 
| 80 divided by 2, equal to 40. || 80 ÷ 2 = Second-க்கு 40 வெடி || calc:80/2=40
| அதாவது 1 hour ride-ல, 40 into 3,600. 1,44,000 வெடிகள்! || 40 × 3,600 = 1,44,000 || calc:40*3600=144000
| [CC | three cylinders of different sizes on a workbench]
| நிறைய பேர் கேக்குற கேள்வி. 100 CC, 150 CC, 350 CC. இந்த CC-னா என்ன? || CC-னா என்ன? || big
| Cubic centimetre. Piston கீழ போகும்போது, cylinder-ல எவ்வளவு இடம் கிடைக்குதோ, அது தான் CC. || CC = Piston போகும் இடம் || big
| 100 CC-னா, 100 ml. ஒரு சின்ன tea glass அளவு தான்! || 100 CC = 100 ml || compare
| பெரிய glass-ல அதிக mixture போகும். அதனால வெடியும் பெருசு. சக்தியும் அதிகம். || CC அதிகம் → பெரிய வெடி → அதிக சக்தி || flow
| ஆனா petrol-ம் அதிகம் குடிக்கும். அதனால தான் 100 CC bike-ல mileage அதிகம், 350 CC bike-ல mileage கம்மி. || சக்தி அதிகம், Mileage கம்மி || compare
| [Two stroke | old small motorcycle with blue smoke]
| இன்னொரு கேள்வி. பழைய bikes-ல இருந்து நீல புகை வருமே, அது ஏன்? || நீல புகை ஏன்? || big
| அது 2 stroke engine. ஒவ்வொரு சுத்துக்கும் ஒரு வெடி. அதனால pickup செமயா இருக்கும். || 2 Stroke: ஒவ்வொரு சுத்துக்கும் வெடி || 
| ஆனா அதுல petrol-ஓடவே oil-ஐயும் கலந்து எரிப்பாங்க. அந்த oil எரிஞ்சு தான் நீல புகை. || Oil-உம் சேர்ந்து எரியும் = நீல புகை || 
| காத்து மாசு அதிகம் ஆனதால, 4 stroke engine அந்த இடத்தை பிடிச்சுடுச்சு. || அதனால 4 Stroke வந்துச்சு || 
| இப்போ உங்க 4 stroke bike-ல நீல புகை வந்தா? அது ஒரு warning. Engine oil உள்ள கசிஞ்சு எரியுதுனு அர்த்தமா இருக்கலாம். Mechanic கிட்ட காட்டுங்க. || 4 Stroke-ல நீல புகையா? Mechanic-ஐ பாருங்க || warn
| [Heat | engine fins glowing warm, oil dripping]
| இவ்வளவு வெடி வெடிச்சா, engine ஏன் உருகல? || Engine ஏன் உருகல? || big
| 2 guards இருக்காங்க. || 2 காவலர்கள் || big
| First, cooling. Engine மேல இருக்குற மெல்லிய தகடுகள், fins. காத்து பட்டு சூடு வெளிய போகும். சில bikes-ல radiator இருக்கும். || Fins, Radiator: சூட்டை வெளியேத்தும் || list:1
| Second, engine oil. Parts ஒண்ணோட ஒண்ணு உரசாம, நடுவுல ஒரு மெல்லிய படலமா நிக்கும். || Engine Oil: உரசாம காக்கும் || list:2
| ஆக்சுவலா, oil இல்லாம engine ஓடினா, சில minutes-லயே piston cylinder-ஓட ஒட்டிக்கும். இதுக்கு பேரு engine seize. || Oil இல்ல = Engine Seize || warn
| [Care | mechanic hands doing each job for real: dipstick, filter, chain brush]
| இப்போ care. உங்க engine நீண்ட நாள் நல்லா இருக்க 5 things. || Engine Care: 5 விஷயம் || big
| (gap)
| Number 1, engine oil. உங்க bike manual-ல சொன்ன kilometre-ல மாத்துங்க. பல bikes-ல இது சுமார் 3,000 to 5,000 kilometres. || சரியான நேரத்துல Oil மாத்துங்க || list:1
| மாசத்துக்கு ஒரு முறை oil level பாருங்க. Bike-ஐ நேரா நிறுத்தி, manual சொல்ற மாதிரி check பண்ணுங்க. || மாசம் ஒரு தடவை Level பாருங்க || tick
| (gap)
| Number 2, air filter. தூசி இருக்குற road-ல போனா, சீக்கிரம் அடைச்சுடும். Service-ல கேட்டு check பண்ணுங்க. || Air Filter || list:2
| (gap)
| Number 3, start பண்ணதும் உடனே full throttle கொடுக்காதீங்க. 20 to 30 seconds விடுங்க. Oil மேல வர நேரம் வேணும். || 20 to 30 Seconds விடுங்க || list:3
| (gap)
| Number 4, chain. Chain loose-ஆ இருந்தா power வீணாகும். Clean பண்ணி, chain lube போடுங்க. Engine off பண்ணிட்டு தான் தொடணும். விரல் மாட்டிக்கும். || Chain: முதல்ல Engine OFF || warn
| (gap)
| Number 5, புது சத்தம் கேட்டா தள்ளிப் போடாதீங்க. சின்ன சத்தம் தான், பெரிய செலவோட first warning. || புது சத்தமா? உடனே பாருங்க || list:5
| [Cost | oil bottle beside a repair bill]
| செலவு கணக்கும் பாத்துடலாம். Example-க்கு, ஒரு oil change 500 rupees. வருஷத்துக்கு 3 times. || Oil Change: ₹500 × 3 || 
| 500 into 3, equal to 1,500 rupees. || 500 × 3 = வருஷம் ₹1,500 || calc:500*3=1500
| அதை விட்டுட்டு engine work வந்தா? Example-க்கு 9,000 rupees. || Engine வேலை: ₹9,000 || compare
| 9,000 divided by 1,500, 6. அதாவது 6 years oil change செலவு, ஒரே நாள்ல போயிடும். || 9,000 ÷ 1,500 = 6 வருஷம் || calc:9000/1500=6
| [When | odometer rolling, calendar page turning]
| அப்போ, உங்க bike-க்கு எப்போ oil மாத்தணும்? இதையும் calculate பண்ணிடலாம். || Oil எப்போ மாத்தணும்? || big
| Example-க்கு, நீங்க daily 40 kilometres ஓட்டுறீங்க. 1 month-க்கு, 40 into 30, equal to 1,200 kilometres. || 40 × 30 = மாசம் 1,200 km || calc:40*30=1200
| Manual-ல 3,000 kilometres-னு இருந்தா, 3,000 divided by 1,200, equal to 2.5 months. || 3,000 ÷ 1,200 = 2.5 மாசம் || calc:3000/1200=2.5
| சோ, ஒவ்வொரு 2.5 months-க்கும் ஒரு தடவை. Phone-ல reminder வச்சுக்கோங்க. || Phone-ல Reminder வைங்க || tick
| [Petrol tip | traffic signal, rider turning the key off]
| ஒரு bonus tip. Signal-ல 30 seconds-க்கு மேல நிக்கணும்னா, engine-ஐ off பண்ணுங்க. || Signal-ல நிக்கிறீங்களா? Engine OFF || tick
| நிக்கிற bike-லயும் அந்த வெடி நடந்துட்டே தான் இருக்கு. Petrol போயிட்டே தான் இருக்கு. || நின்னாலும் Petrol எரியும் || 
| [Summary | engine back together, bike riding away on an open road]
| Summary. Intake, compression, power, exhaust. || Intake → Compression → Power → Exhaust || flow
| 4 strokes-ல ஒரு stroke மட்டும் தான் power. மத்ததை flywheel பாத்துக்கும். || 1 சக்தி Stroke + Flywheel || 
| Oil, filter, chain. இந்த 3-ஐ கவனிச்சா, engine உங்களை கவனிக்கும். || Oil, Filter, Chain || list
| அடுத்த முறை bike start பண்ணும்போது, உள்ள நடக்கிற அந்த 4 steps-ஐ நினைச்சு பாருங்க. || 4 Steps-ஐ நினைச்சு பாருங்க || 
| இதோட அடுத்த topic-ஐ, அடுத்த video-ல பாக்கலாம். || Next Topic: Next Video ||
| உங்க bike எத்தனை kilometres ஓடிருக்கு? Comment பண்ணுங்க. || எத்தனை Kilometres ஓடிருக்கு? || big
| [End | bike rides past, like, share, save, subscribe signs on the road]
| Like பண்ணுங்க, share பண்ணுங்க. இதை save பண்ணி வச்சுக்கோங்க, future-ல use ஆகும். || Like, Share, Save || end
| Next என்ன video வேணும்னு comment பண்ணுங்க. Subscribe பண்ணிக்கோங்க. Thank you! || Comment & Subscribe || end


## Sample script: Zero Light Tamil

| # title: Everest-ஐயே முழுங்குற ஆழம்! Mariana Trench அடியில என்ன இருக்கு?
| # desc: உலகத்தோட மிக ஆழமான இடம், Mariana Trench. 1875-ல ஒரு கயிறு வச்சு கண்டுபிடிச்ச கதை, 1960-ல போன முதல் 2 பேர், அடியில இருந்த plastic bag. எது நிரூபிக்கப்பட்டது, எது இன்னும் தெரியாதுன்னு இந்த video-ல பார்க்கலாம்.
| # short: 1-6,45-50
| # src: https://www.rmg.co.uk/stories/ocean/challenger-deep-deepest-point-ocean ; https://history.navy.mil/content/history/museums/nmusn/explore/prior-exhibits/2020/trieste/project-nekton.html ; https://www.rnz.co.nz/news/world/389143/mariana-trench-deepest-ever-sub-dive-finds-plastic-bag ; https://www.nhm.ac.uk/discover/news/2023/april/deepest-ever-fish-filmed-depth-8336-metres.html ; https://en.wikipedia.org/wiki/Challenger_Deep ; https://www.noaa.gov/media-release/seven-miles-deep-ocean-is-still-noisy-place
| [Hook | small steel submarine sinking through dark water, one light on]
| January 23, 1960. பசிபிக் கடல். ஒரு இரும்பு உருண்டைக்குள்ள 2 people உக்காந்திருக்காங்க. || ஜனவரி 23, 1960 || big
| அவங்க கீழ போயிட்டே இருக்காங்க. 1 hour. 2 hours. இன்னும் தரை வரல. || கீழ... இன்னும் கீழ || 
| திடீர்னு ஒரு பெரிய சத்தம். அந்த submarine மொத்தமும் ஆடுது. || ஒரு பெரிய சத்தம் || warn
| ஒரு window-ல விரிசல்! || Window-ல விரிசல்! || warn
| மேல, 9 kilometre-க்கும் அதிகமான தண்ணி. திரும்பிப் போறதா, இல்ல கீழ போறதா? || திரும்பவா? இல்ல கீழயா? || big
| அவங்க என்ன முடிவு பண்ணாங்க? அடியில என்ன பாத்தாங்க? வாங்க, கீழ போய் பாக்கலாம். || அடியில என்ன பார்த்தாங்க? || 
| Welcome to Zero Light Tamil! || Welcome to Zero Light Tamil || logo
| [The place | real ocean surface from above, camera sinking into the dark, depth counter starts]
| இன்னைக்கு நாம போகப் போற இடம், பூமியிலயே மிக ஆழமான இடம். Mariana Trench. || Mariana Trench || big
| (gap)
| [1 How deep | mountain standing on the sea floor, its top still under water]
| முதல்ல, அது எவ்வளவு ஆழம்? || எவ்வளவு ஆழம்? || big
| பசிபிக் கடல்ல, Guam தீவுக்குப் பக்கத்துல, கடலுக்கு அடியில ஒரு பெரிய பள்ளம் இருக்கு. || Guam பக்கத்துல, பசிபிக் கடல் || 
| அதோட நீளம் சுமார் 2,500 kilometres. || நீளம்: சுமார் 2,500 km || big
| அந்த பள்ளத்துல மிக ஆழமான இடத்துக்கு பேர், Challenger Deep. || Challenger Deep || big
| அதோட ஆழம், சுமார் 10,935 metres. || ஆழம்: 10,935 m || big
| இந்த number பெருசா தெரியலயா? இப்போ இதை கற்பனை பண்ணி பாருங்க. || கற்பனை பண்ணுங்க || 
| Everest மலையை அப்படியே தூக்கி, இந்த பள்ளத்துல வைக்கிறோம். || Everest-ஐ உள்ள வைப்போம் || 
| Everest உயரம் 8,849 metres. || Everest: 8,849 m || 
| 10,935 minus 8,849. மலை உச்சிக்கு மேல இன்னும் 2,086 metres தண்ணி இருக்கும்! || Everest மேல இன்னும் 2,086 m தண்ணி || calc:10935-8849=2086
| Everest முழுசா மூழ்கிடும். உச்சி கூட வெளிய தெரியாது. || Everest முழுசா மூழ்கிடும் || big
| (gap)
| [1 How it formed | two huge rock plates, one sliding under the other]
| இவ்வளவு பெரிய பள்ளம் எப்படி உருவாச்சு? யாராவது தோண்டினாங்களா? || எப்படி உருவாச்சு? || big
| பூமியோட மேல் ஓடு ஒரே துண்டு இல்ல. உடைஞ்ச முட்டை ஓடு மாதிரி, பல துண்டுகள். || பூமியோட ஓடு: பல துண்டுகள் || compare
| அந்த துண்டுகள் மெதுவா நகர்ந்துட்டே இருக்கு. கிட்டத்தட்ட உங்க நகம் வளர்ற வேகத்துல! || நகம் வளர்ற வேகம் தான் || 
| இங்க Pacific Plate-னு ஒரு துண்டு, பக்கத்துல இருக்குற துண்டுக்கு அடியில போகுது. || ஒரு Plate, இன்னொண்ணுக்கு அடியில || flow
| ஒரு carpet-ஐ இன்னொரு carpet-க்கு அடியில தள்ளுற மாதிரி. அங்க ஒரு மடிப்பு விழும் இல்லயா? || Carpet-க்கு அடியில Carpet மாதிரி || compare
| அந்த மடிப்பு தான் Mariana Trench. || அந்த மடிப்பு = Mariana Trench || big
| இது முடிஞ்சு போன கதை இல்ல. இந்த நிமிஷமும் அது நகர்ந்துட்டு தான் இருக்கு. || இன்னைக்கும் நகருது || tick
| (gap)
| [2 The rope | old sailing ship at sea, sailors lowering a rope with a weight]
| Satellite இல்ல. Sonar இல்ல. அப்போ இந்த இடத்தை யார், எப்படி கண்டுபிடிச்சாங்க? || யார் கண்டுபிடிச்சாங்க? || big
| வருஷம் 1875. HMS Challenger-னு ஒரு British கப்பல். || 1875: HMS Challenger || big
| உலகம் முழுக்க சுத்தி, கடலைப் பத்தி தெரிஞ்சுக்கிறது தான் அதோட வேலை. || வேலை: கடலை ஆராயுறது || 
| ஆழத்தை எப்படி அளந்தாங்க? ஒரு கயிறு. அதோட நுனியில ஒரு weight. அவ்வளவு தான். || ஒரு கயிறு, ஒரு எடை || flow
| March 23. கயிறை இறக்குறாங்க. போகுது, போகுது, போயிட்டே இருக்கு. || மார்ச் 23, 1875 || 
| 8 kilometre-ஐ தாண்டின பிறகு தான் தரை தட்டுது! || 8 km-க்கும் கீழ! || big
| Scientists நம்பல. தப்பா இருக்கும்னு நினைச்சு, திரும்ப ஒரு தடவை அளக்குறாங்க. || திரும்ப அளந்தாங்க || 
| அதே பதில். 8,184 metres. || அதே பதில்: 8,184 m || tick
| அவங்க அளந்தது பள்ளத்தோட ஓரம் தான். மிக ஆழமான இடம் இன்னும் கீழ இருந்துச்சு. || அது வெறும் ஓரம் தான் || 
| ஆனா அன்னைக்கு ஒரு விஷயம் தெரிஞ்சது. நம்ம காலுக்கு கீழ, இன்னொரு உலகம் இருக்கு. || கீழ இன்னொரு உலகம் || big
| (gap)
| [3 Pressure | steel ball pressed from all sides in deep dark water]
| அங்க போறது ஏன் இவ்வளவு கஷ்டம்? இருட்டா? இல்ல. குளிரா? அதுவும் இல்ல. || ஏன் இவ்வளவு கஷ்டம்? || big
| ஆக்சுவலா, உண்மையான எதிரி pressure. அதாவது அழுத்தம். || உண்மையான எதிரி: அழுத்தம் || warn
| Swimming pool-ல கொஞ்சம் ஆழம் போனாலே காது வலிக்கும். அது வெறும் 2, 3 metres-க்கு. || 2, 3 m-லயே காது வலிக்கும் || 
| கீழ போகப் போக, மேல இருக்குற தண்ணி மொத்தமும் உங்க மேல அழுத்தும். || ஆழம் அதிகம் = அழுத்தம் அதிகம் || flow
| Challenger Deep-ல அந்த அழுத்தம், தரையில இருக்குறதை விட 1,000 times-க்கும் அதிகம்! || 1,000 மடங்குக்கும் அதிகம் || big
| Example-க்கு, உங்க நகம் அளவு இடத்துல, ஒரு car-ஓட எடை நிக்கிற மாதிரி. || உங்க நகம் மேல ஒரு Car || compare
| அதனால சாதாரண submarine அங்க போனா, காகிதம் மாதிரி கசங்கிடும். || சாதாரண Submarine கசங்கிடும் || warn
| வெளிச்சம்? 1,000 metres தாண்டினா, சூரிய வெளிச்சம் சுத்தமா கிடையாது. || 1,000 m கீழ: சூரிய வெளிச்சம் இல்ல || 
| அடியில தண்ணியோட குளிர், 1 முதல் 4 degrees Celsius. || தண்ணி: 1 முதல் 4 °C || 
| முழு இருட்டு. உறைய வைக்கிற குளிர். நசுக்குற அழுத்தம். இதுக்குள்ள யார் போவாங்க? || அங்க யார் போவாங்க? || big
| (gap)
| [3 The way down | long dark water column with a small light travelling down]
| வாங்க, நாமளும் கற்பனையில கீழ போகலாம். || வாங்க, கீழ போகலாம் || big
| 200 metres. சூரிய வெளிச்சம் மங்க ஆரம்பிக்குது. செடிகள் இதுக்கு கீழ வளராது. || 200 m: வெளிச்சம் மங்குது || list:1
| (gap)
| 1,000 metres. முழு இருட்டு. இங்க தெரியுற ஒரே வெளிச்சம், சில உயிர்கள் தானே உருவாக்குற வெளிச்சம். || 1,000 m: முழு இருட்டு || list:2
| (gap)
| சுமார் 3,000 metres. பாலூட்டிகள்ல ரொம்ப ஆழம் போறது ஒரு திமிங்கலம், Cuvier's beaked whale. அதோட எல்லை இது தான். || 3,000 m: திமிங்கலத்தோட எல்லை || list:3
| (gap)
| சுமார் 3,800 metres. இங்க தான் Titanic கப்பல் கிடக்குது. || 3,800 m: Titanic || list:4
| (gap)
| நிறைய பேருக்கு இதுவே பெரிய ஆழம். ஆனா நாம இன்னும் பாதி கூட வரல! || இன்னும் பாதி கூட வரல || big
| 6,000 metres-க்கு கீழ இருக்குற பகுதிக்கு ஒரு பேர் இருக்கு. Hadal Zone. || 6,000 m கீழ: Hadal Zone || big
| Hades-ங்கிறது கிரேக்க கதைகள்ல, செத்தவங்களோட உலகம். அதுல இருந்து வந்த பேர் தான் இது. || Hades: இறந்தவர்களோட உலகம் || 
| 8,000 metres. மீன்களோட எல்லையும் இதுக்கு பக்கத்துல முடியுது. || 8,000 m: மீன்களோட எல்லை பக்கம் || 
| இன்னும் கீழ, கிட்டத்தட்ட 3 kilometres இருக்கு. அங்க தான் நம்ம கதை. || இன்னும் கிட்டத்தட்ட 3 km || big
| (gap)
| [4 Trieste | two men inside a tiny steel ball with dials and one round window]
| 2 people போனாங்க. Jacques Piccard, ஒரு scientist. Don Walsh, அமெரிக்க கடற்படை officer. || Piccard, Walsh || big
| அவங்க வண்டி பேர் Trieste. பெரிய tank, அதுக்கு கீழ ஒரு சின்ன இரும்பு உருண்டை. || Trieste || 
| அந்த உருண்டைக்குள்ள தான் 2 people-ம். நிமிர்ந்து நிக்க கூட இடம் இல்ல. || 2 பேர், ஒரு இரும்பு உருண்டை || 
| கீழ இறங்கவே சுமார் 5 hours ஆச்சு! || கீழ போக: சுமார் 5 மணி நேரம் || big
| அப்போ தான், 9 kilometre-க்கு கீழ, நாம முதல்ல கேட்ட அந்த சத்தம். || அப்போ தான் அந்த சத்தம் || warn
| வெளிப்பக்க window-ல விரிசல். ஆனா உள்ள தண்ணி வரல. || விரிசல். ஆனா தண்ணி வரல || 
| அவங்க எல்லாத்தையும் check பண்ணாங்க. Pressure சரியா இருக்கு. || எல்லாத்தையும் Check பண்ணாங்க || tick
| அவங்க முடிவு, கீழ போகலாம்! || முடிவு: கீழ போறோம் || big
| கடைசியில தரை தொட்டாங்க. மனுஷன் அந்த இடத்துக்கு வந்தது, அது தான் முதல் தடவை. || அடியை தொட்ட முதல் மனுஷங்க || tick
| ஆனா ஒரு சோகம். இறங்கின வேகத்துல சேறு கிளம்பி, வெளிய எதுவுமே சரியா தெரியல. || சேறு கிளம்பி எல்லாம் மறைஞ்சது || warn
| அங்க இருந்தது வெறும் 20 minutes. அப்புறம் மேல கிளம்பிட்டாங்க. || வெறும் 20 நிமிஷம் || big
| போயிட்டு வர மொத்தம் சுமார் 9 hours. 2 people-ம் பத்திரமா வந்துட்டாங்க. || 9 மணி நேரம், 2 பேரும் பத்திரம் || tick
| (gap)
| [5 Argument | flat pale fish shape on grey mud, half hidden]
| இப்போ ஒரு விவாதம். Piccard ஒரு விஷயம் சொன்னார். || ஒரு விவாதம் || big
| அடியில ஒரு தட்டையான மீனைப் பாத்தேன்னு. || "ஒரு தட்டையான மீனைப் பார்த்தேன்" || 
| அது உண்மையா? இன்னைக்கு நிறைய scientists அதை ஒத்துக்கல. || நிறைய Scientists ஒத்துக்கல || warn
| ஏன்? மீனோட உடம்பு அவ்வளவு அழுத்தத்தை தாங்காதுன்னு research சொல்லுது. || மீனுக்கும் ஒரு எல்லை இருக்கு || 
| இதுவரைக்கும் camera-ல பதிவான மிக ஆழமான மீன், 8,336 metres-ல. || Camera-ல பதிவான ஆழமான மீன்: 8,336 m || big
| அது ஒரு snailfish. Japan பக்கத்துல இருக்குற வேற ஒரு பள்ளத்துல filmed. || Snailfish, Japan பக்கத்துல || 
| Mariana அடி அதை விட இன்னும் 2,599 metres கீழ. || அதை விட 2,599 m கீழ || calc:10935-8336=2599
| அப்போ Piccard பாத்தது என்ன? கடல் வெள்ளரி மாதிரி வேற உயிரா இருக்கலாம்னு ஒரு கருத்து. உறுதியா யாருக்கும் தெரியாது. || அது என்ன? யாருக்கும் தெரியாது || big
| (gap)
| [6 Life | shrimp-like creature on pale mud lit by a lamp]
| மீன் இல்லனா, அங்க உயிரே இல்லயா? இருக்கு! || உயிர் இருக்கா? இருக்கு! || tick
| இறால் மாதிரி இருக்குற சின்ன உயிர்கள். பேர், amphipods. || Amphipods: இறால் மாதிரி || big
| கடல் வெள்ளரிகளும் அங்க இருக்கு. || கடல் வெள்ளரி || tick
| சூரிய வெளிச்சமே இல்லாம என்ன சாப்பிடும்? || என்ன சாப்பிடும்? || 
| மேல இருந்து விழுற துகள்கள். செத்த மீன், செடி, எல்லாம் மெதுவா கீழ வந்து சேரும். || சாப்பாடு மேல இருந்து விழும் || flow
| நம்ம மேல தூக்கிப் போடுறது, அவங்களுக்கு கீழ சாப்பாடு. இதை ஞாபகம் வச்சுக்கோங்க. அடுத்து வரப் போறது அதிர்ச்சி. || இதை ஞாபகம் வச்சுக்கோங்க || big
| (gap)
| [6 Sound | hydrophone on a long rope going down beside a ship, sound wave on a dark screen]
| சரி, அங்க சத்தம் ஏதாவது கேக்குமா? நிறைய பேர் நினைச்சது, சுத்தமான அமைதி. || அங்க அமைதியா இருக்குமா? || big
| 2015-ல, அமெரிக்காவோட NOAA scientists, தண்ணிக்குள்ள வேலை செய்யுற ஒரு microphone-ஐ அங்க இறக்கினாங்க. || 2015: ஒரு Microphone கீழ போச்சு || 
| அது 23 days, நிக்காம record பண்ணுச்சு. || 23 நாள் Recording || big
| கேட்ட scientists-க்கு ஆச்சரியம். அங்க அமைதியே இல்ல! || அமைதியே இல்ல! || big
| (gap)
| Number 1, நிலநடுக்கம். பக்கத்துல இருந்தும், ரொம்ப தூரத்துல இருந்தும். || நிலநடுக்கம் || list:1
| (gap)
| Number 2, திமிங்கலங்களோட குரல். || திமிங்கலத்தோட குரல் || list:2
| (gap)
| Number 3, மேல போற கப்பல்களோட propeller சத்தம். || கப்பல் Propeller சத்தம் || list:3
| (gap)
| Number 4, மேல கடந்து போன ஒரு பெரிய புயல். Category 4 typhoon! || மேல ஒரு பெரிய புயல் || list:4
| (gap)
| சோ, கிட்டத்தட்ட 11 kilometres கீழ கூட, மேல நடக்கிறது கேக்குது. || 11 km கீழயும் கேக்குது || big
| (gap)
| [7 Plastic | plastic bag lying on pale sea floor in a beam of light]
| இப்போ பாத்தீங்கன்னா, 1960-க்கு அப்புறம் 52 years, யாருமே அங்க போகல. || 52 வருஷம், யாரும் போகல || calc:2012-1960=52
| 2012-ல ஒருத்தர் தனியா போனார். Titanic படம் எடுத்த James Cameron! || 2012: James Cameron, தனியா || big
| அவர் submarine-ல ஒரு ஆள் மட்டும் தான் உக்கார முடியும். || ஒருத்தருக்கு மட்டும் இடம் || 
| கீழ போக அவருக்கு 2 hours 36 minutes தான் ஆச்சு. Trieste-ஐ விட கிட்டத்தட்ட பாதி நேரம். || 2 மணி 36 நிமிஷம் || big
| அவர் போன ஆழம், 10,908 metres. || 10,908 m || 
| அங்க அவர் பாத்தது, சமமான, மெத்துன்னு இருக்குற ஒரு வெறும் தரை. || மெத்துனு ஒரு வெறும் தரை || 
| அப்புறம் 2019. Victor Vescovo-னு ஒரு explorer. || 2019: Victor Vescovo || big
| அவர் அடியில 4 hours சுத்திப் பாத்தார். புது உயிர்களைப் பாத்தார். || அடியில 4 மணி நேரம் || 
| கூடவே, மனுஷன் உருவாக்கின ஒண்ணையும் பாத்தார். || மனுஷன் உருவாக்கின ஒண்ணு || 
| ஒரு plastic bag. மிட்டாய் காகிதங்கள். || ஒரு Plastic Bag. மிட்டாய் காகிதம் || warn
| யோசிச்சுப் பாருங்க. அது மனுஷன் அங்க போன third time தான். ஆனா நம்ம குப்பை, அதுக்கு முன்னாடியே போயிடுச்சு! || நமக்கு முன்னாடியே நம்ம குப்பை! || big
| இதுக்கு அப்புறம் நிறைய பேர் போனாங்க. 2022 வரைக்கும், மொத்தம் 27 people. || 2022 வரைக்கும்: 27 பேர் || big
| நிலாவுல நடந்தவங்க 12 people. ரெண்டுமே எவ்வளவு அபூர்வம் பாருங்க! || நிலாவுல நடந்தவங்க: 12 பேர் || compare
| (gap)
| [Why it matters | scientist's desk with a sea map and rock samples]
| சரி, இவ்வளவு கஷ்டப்பட்டு ஏன் அங்க போகணும்? || ஏன் அங்க போகணும்? || big
| (gap)
| First, நிலநடுக்கம். ஒரு plate இன்னொண்ணுக்கு அடியில போற இடங்கள்ல தான், உலகத்தோட மிகப் பெரிய earthquakes உருவாகுது. || மிகப் பெரிய நிலநடுக்கங்கள் || list:1
| அதைப் புரிஞ்சுக்க, இந்த மாதிரி பள்ளங்களைப் படிக்கணும். || பள்ளத்தைப் படிச்சா, நிலநடுக்கம் புரியும் || tick
| (gap)
| Second, உயிர். இவ்வளவு அழுத்தத்துல உயிர் வாழ முடியும்னா, வேற கிரகங்கள்ல கூட உயிர் இருக்குமா? || வேற கிரகத்துல உயிர்? || list:2
| இது இன்னும் ஒரு கேள்வி தான். பதில் யாருக்கும் தெரியாது. || இன்னும் ஒரு கேள்வி தான் || 
| (gap)
| Third, நம்ம குப்பை எங்க போய் சேருதுன்னு தெரிஞ்சுக்க. || நம்ம குப்பை எங்க போகுது? || list:3
| (gap)
| [Known and unknown | notebook with two columns beside a lamp]
| கடைசியா, எது உண்மை, எது இன்னும் தெரியாது? || தெரிஞ்சது, தெரியாதது || big
| (gap)
| Number 1. இது தான் நமக்கு தெரிஞ்ச மிக ஆழமான இடம். இது நிரூபிக்கப்பட்டது. || மிக ஆழமான இடம்: உண்மை || list:1
| (gap)
| Number 2. அங்க உயிர் இருக்கு. இதுவும் நிரூபிக்கப்பட்டது. || அங்க உயிர் இருக்கு: உண்மை || list:2
| (gap)
| Number 3. பெரிய கடல் அரக்கன், Megalodon அங்க ஒளிஞ்சிருக்கா? அதுக்கு எந்த ஆதாரமும் இல்ல. || Megalodon இருக்கா? ஆதாரம் இல்ல || list:3
| (gap)
| Number 4. இன்னும் எத்தனை உயிர்கள் அங்க இருக்கு? அது தான் யாருக்கும் தெரியாது. || எத்தனை உயிர்கள்? தெரியாது || list:4
| (gap)
| [Ending | small light fading into black water]
| நிலாவை நாம telescope-ல பாக்கிறோம். ஆனா நம்ம பூமியோட அடியை, இன்னும் முழுசா பாக்கல. || இன்னும் முழுசா பார்க்கல || big
| இதோட அடுத்த topic-ஐ, அடுத்த video-ல பாக்கலாம். || Next Topic: Next Video ||
| நீங்களா இருந்தா, window-ல விரிசல் விழுந்த பிறகும் கீழ போயிருப்பீங்களா? Comment-ல சொல்லுங்க. || நீங்க கீழ போயிருப்பீங்களா? || big
| [End | small light sinking, like, share, subscribe glow one by one]
| பிடிச்சிருந்தா ஒரு like பண்ணிடுங்க, friends-க்கும் share பண்ணுங்க. || Like & Share || end
| Next என்ன video வேணும்னு comment பண்ணுங்க. Subscribe பண்ணிக்கோங்க. Thank you! || Comment & Subscribe || end

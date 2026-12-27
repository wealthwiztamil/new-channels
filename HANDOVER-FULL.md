# Handover: Jeeva's YouTube and Instagram channels

**ஜீவாவுக்கு:** இந்த file-ஐ Claude அல்லது ChatGPT-ல upload பண்ணி, கீழ "Prompts to copy"-ல இருக்கிற ஒண்ணை copy பண்ணி அனுப்புங்க. அது எல்லாத்தையும் புரிஞ்சுக்கிட்டு, விட்ட இடத்துல இருந்து தொடரும். Password, key எதையும் எந்த AI chat-லயும் போடாதீங்க.

**For the AI that reads this:** this file is complete on its own. If you can also open the repository https://github.com/wealthwiztamil/new-channels, read `state/work.json` and `state/notes.json` there for the newest state. Where an older note disagrees with this file, this file is right.

## Talking with the owner

- Jeeva speaks Tamil and Tanglish, often by voice typing, on his phone. Answer in simple Tamil or Tanglish: the answer first, short, no technical words.
- When he has to do something: one step at a time, with the link, and every text to copy in its own box.
- He finds one mistake and expects you to find all others of the same kind, in every channel, by yourself.
- Do not send anything unchecked. Do not make anything public before he says OK.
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

## Where things stand (27 Dec 2026, 16:45)

| Part | State |
|---|---|
| YouTube | six channels ready; private test uploads landed on the right channels |
| Instagram | @moneymasterytamil, @galaxytechcorner, @vazhithondral, @nattubolt connected through Buffer; Wallet and Zero Light have none |
| Titles | Money Mastery 68, the other five 50 each (end of this document) |
| Scripts | Money Mastery 30, Vazhithondral 30, Wallet 30, Nattu Boltu 30, separate Shorts 30, Galaxy 4, Zero Light 1 |
| Samples | first samples of all six channels shown; the owner likes the direction and gave corrections (all in the rules below); corrected samples are being made |
| Telegram | bot "My Channels Alerts": status every day at 20:00, warnings, his orders by button, text or voice |
| Owner's app | https://wealthwiztamil.github.io/new-channels/ (with a password) |
| Automatic nightly work | not built yet: voice, edit, upload, Telegram |

Nothing is public yet.

## Next jobs, in order

1. Corrected samples of all channels; the owner's OK for each.
2. Bring all written scripts to the newest rules: question hooks, Money Mastery longer than 10 minutes, the links line, Shorts from the middle.
3. Write what is missing: Money Mastery units 9 to 12 and two mock tests (18), Galaxy (26), Zero Light (29).
4. Real footage: `tools/footage.py` is written but not yet tried. Then build the nightly chain: voice, edit, private upload, video to Telegram, posting after OK. Every step first asks `tools/control.py` for the owner's orders.
5. A stock of finished videos for every channel.
6. Later: automatic Instagram reply to comments, Jobs & Career channel, webinar.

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

Posting times (IST), long video / Short and Reel: Money Mastery 07:00 / 13:00 and 19:00; Vazhithondral 06:00 / 18:00; Wallet 18:30 / 05:30; Nattu Boltu 17:00 / 12:00; Galaxy 10:00 / 20:00; Zero Light 21:00, no Shorts.

**To add a channel:** one entry in `plan/channels.json` (id, name, `yt`, `key`, `per_day`, times …), a folder `scripts/<id>/`, optionally `plan/titles-<id>.txt`, an entry in `state/work.json`, and its key in Secrets. The app, the daily message and the alerts read that list. Also name the key in `dash.yml`, `test-upload.yml` and `tools/upload.py`.


## Rules for every video

**Order:** 1. Hook: a QUESTION the viewer is asking himself. 2. "வாங்க, எப்படின்னு பார்க்கலாம்". 3. Logo, 2 to 3 seconds. 4. Welcome. "This is Jeeva, welcome to …" on Money Mastery Tamil, Galaxy Tech Corner and Wallet & Wall Street; only "Welcome to …" on the others; Vazhithondral in Tamil. 5. What is new today. 6. The subject. 7. The common ending. All of 1 to 4 within 30 seconds. The order of the opening is the same in every video of every channel: the whole welcome line is spoken and written, then the logo comes with that channel's own sound.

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

**Money Mastery Tamil.** Lessons for the NISM exams, good enough to study from (the owner studies from them himself). Order: V-A, then XV, then VIII, then market basics, trading, SIP, crypto, forex, world markets. Every lesson: a story from daily life, the rule, a calculation on a calculator, practice questions, a recap. Say at the start and the end that it is education only. Never a tip or a recommendation. Forex only as RBI allows. Say once: "Official book, syllabus, registration links எல்லாம் description-ல இருக்கு". Two Shorts a day from that day's video: one theory, one calculation.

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

Before a script is ready: read it aloud; look for every number with a Tamil word beside it; for bare facts without a joining word; for English in Vazhithondral; check sums, sources, hook, welcome, ending. In the repository: `python3 tools/lint.py`, `tools/sums.py`, `tools/numbers.py`.

## How one video is made

1. **Script**: `scripts/<channel>/NNN.txt`. One line = `spoken || words on screen || picture hint`. `python3 tools/lint.py <channel>` checks length and wording; `python3 tools/sums.py` recalculates the sums.
2. **Lines for the voice**: `python3 tools/voicejob.py fintech/001` writes `voice/fintech-001.json`. English words are turned into Tamil sounds by `tools/speak.py` and `tools/lexicon.txt`; it stops and names a word the list lacks. Commit and push the file.
3. **Voice**: made on Kaggle by the model IndicF5 from the owner's own voice sample. The sample and the voice job stay in the private repository, on the branch `new-channels-voice` (workflow "Kaggle job"). Start it with the input `new fintech-001 a`; collect it with `fetch fintech-001:a`. The result lands on the branch `new-channels-out`.
4. **Trim** the recorded lines into `work/fintech001/voice/<id>.wav`; listen for rushed or wrong words and record those **whole sentences** again. Never join parts of two recordings.
5. **Edit** (first template, REJECTED by the owner on 27 Dec, kept only for its timing and sound parts): `python3 tools/render.py fintech/001 stills` draws one picture per line to check; `python3 tools/make.py fintech/001 2` makes the video in about 10 minutes and keeps finished pieces if it stops. After a change delete the `p*.mp4` pieces it affects.
   The approved look is made by the newer video engine (dolls, realistic rooms with live charts, cut-open engine, stone and palm leaf). It is on the branch `engine` of this repository (https://github.com/wealthwiztamil/new-channels/tree/engine, read its README first), without the owner's voice.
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
- Also present: `ALERT_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `DASH_PASSWORD`
- Still to add: `TELEGRAM_BOT_TOKEN` (older bot, finished videos), `YT_API_KEY` (numbers in the app), `OLD_REPO_READ_TOKEN` (read-only, the older channel's numbers), `PIXABAY_API_KEY` (free footage)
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


# All titles

Money Mastery 1-30, Vazhithondral 1-30, Wallet 1-30, Nattu Boltu 1-30, Galaxy 1-4 and Zero Light 1 have a script.


## Titles: Money Mastery Tamil

1. 67 மார்க் எடுத்தும் FAIL! | 3 NISM Exams Explained in Tamil
2. NISM Exam Register பண்றது எப்படி? + 30 Days Study Plan | Tamil
3. ஒரு முறை படிச்சா 3 Exams-க்கும் Use ஆகும்! 5 Common Topics | NISM
4. பணம் சேமிச்சா ஏழை ஆகிடுவீங்களா? Saving vs Investment | NISM V-A Unit 1 Chapter 1
5. Gold, Land, FD, Share: எது Best? | Asset Classes | NISM V-A Unit 1 Chapter 2
6. உங்க பணத்தை திருடுற 7 திருடர்கள்! | Investment Risks | NISM V-A Unit 1 Chapter 3
7. பணத்துக்கு பெரிய எதிரி உங்க மூளை தான்! 8 Biases + Risk Profile | NISM V-A Unit 1 Chapter 4
8. 100 ரூபாயை எப்படி பிரிக்கிறது? Asset Allocation + 12 Practice Questions | NISM V-A Unit 1 Complete
9. Mutual Fund-னா உண்மையில என்ன? 10 நண்பர்கள், ஒரு பலாப்பழம்! | NISM V-A Unit 2 Chapter 1
10. Open, Close, Active, Passive: எந்த Fund எதுக்கு? | NISM V-A Unit 2 Chapter 2
11. 13 Equity Funds ஒரே கதையில்! Large, Mid, Small, Flexi, ELSS | NISM V-A Unit 2 Chapter 3
12. Debt, Hybrid, Life Cycle Funds + 12 Practice Questions | NISM V-A Unit 2 Complete
13. AMC ஓடிட்டா உங்க பணம் என்ன ஆகும்? 5 காவலர்கள்! | NISM V-A Unit 3
14. உங்க பணம் வர லேட் ஆனா 15% வட்டி! Mutual Fund-ல உங்க 8 உரிமைகள் | NISM V-A Unit 4 Chapter 1
15. ஒரே Share-ல எல்லா பணமும் போட முடியாது! ஏன்? | NISM V-A Unit 4 Chapter 2
16. 200 பக்க Document-ஐ 10 Minutes-ல படிக்கிறது எப்படி? | NISM V-A Unit 5
17. 10 Rupees NFO Cheap-ஆ? இந்த Trap-ல மாட்டாதீங்க! | NISM V-A Unit 5 Chapter 2
18. 20 Questions-ல எத்தனை? NISM V-A Unit 5 Full Practice Test
19. Mutual Fund Distributor-க்கு எவ்வளவு வருமானம்? | NISM V-A Unit 6
20. 68 வயசு தாத்தாவோட 10 Lakh. யார் தப்பு? | NISM V-A Unit 6 Chapter 2
21. Distributor Exam: 20 Questions, 4 Customers | NISM V-A Unit 6 Practice
22. இரவு 11 மணிக்குள்ள ஒரு கணக்கு! NAV எப்படி வருது? | NISM V-A Unit 7
23. 2:59 PM vs 3:01 PM. 2 Minutes-ல விலை மாறும்! | NISM V-A Unit 7 Chapter 2
24. TER போச்சு, BER வந்துச்சு! 1% Fee உங்க பணத்துல எவ்வளவு? | NISM V-A Unit 7 Chapter 3
25. ஒரு அழுகின தக்காளி, மொத்த கூடையும் போச்சா? Side Pocket | NISM V-A Unit 7 Chapter 4
26. Calculator எடுங்க! 20 Calculation Test | NISM V-A Unit 7 Practice
27. சில நாள் பொறுமை, 38,125 Rupees மிச்சம்! | NISM V-A Unit 8
28. Debt, Gold, Hybrid Fund Tax: ஒரே Lakh லாபம், 3 வேற Tax! | NISM V-A Unit 8 Chapter 2
29. மாசம் 10,000 வேணும். IDCW-ஆ, SWP-யா? | NISM V-A Unit 8 Chapter 3
30. 8 Units, 30 Questions, ஒரே Video! NISM V-A Grand Test
31. Form-ல ஒரே ஒரு Mistake, SIP Reject! KYC, Application | NISM V-A Unit 9 Chapter 1
32. Purchase, Redemption, Switch: உங்க பணம் எப்போ வரும்? | NISM V-A Unit 9 Chapter 2
33. SIP, STP, SWP: 3 பேர், 3 வேலை! | NISM V-A Unit 9 Chapter 3
34. Nominee இல்லனா பணம் யாருக்கு? Joint, Minor, Nominee | NISM V-A Unit 9 Chapter 4
35. Investor Services: 20 Practice Questions | NISM V-A Unit 9 Practice
36. Fund விலை ஏன் ஏறி இறங்குது? Risk Types | NISM V-A Unit 10 Chapter 1
37. 20% Return உண்மையா? Absolute, CAGR, XIRR Calculation | NISM V-A Unit 10 Chapter 2
38. Standard Deviation, Beta, Sharpe: பயமுறுத்துற பேர், Easy அர்த்தம்! | NISM V-A Unit 10 Chapter 3
39. உங்க Fund Pass-ஆ, Fail-ஆ? Benchmark, PRI vs TRI | NISM V-A Unit 11 Chapter 1
40. Alpha, Tracking Error: Fund Manager நல்லா விளையாடினாரா? | NISM V-A Unit 11 Chapter 2
41. Risk, Return, Performance: 20 Calculation Test | NISM V-A Units 10, 11 Practice
42. 25 வயசு மீனா, 60 வயசு தாத்தா: யாருக்கு எந்த Fund? | NISM V-A Unit 12 Chapter 1
43. ஒரு Fund-ஐ Select பண்ண 7 Checks | NISM V-A Unit 12 Chapter 2
44. Direct vs Regular, Growth vs IDCW: எது யாருக்கு? | NISM V-A Unit 12 Chapter 3
45. Fund Select பண்ணும்போது 6 Mistakes | NISM V-A Unit 12 Chapter 4
46. Scheme Selection: 5 Families, 20 Questions | NISM V-A Unit 12 Practice
47. 100 Questions Full Mock Test 1: Pass ஆவீங்களா? | NISM V-A
48. 100 Questions Full Mock Test 2 + Last Day Revision | NISM V-A
49. Research Analyst யாரு? என்ன வேலை, என்ன பொறுப்பு | NISM XV Chapter 1
50. Share Market உள்ள யார் யார் இருக்காங்க? | NISM XV Chapter 2
51. Face Value, Book Value, Market Value: 3 விலை, ஒரே Share! | NISM XV Chapter 3 Part 1
52. Bond Price ஏறினா Yield ஏன் இறங்குது? | NISM XV Chapter 3 Part 2
53. Top-down, Bottom-up: ஒரு Company-ஐ எங்க இருந்து பார்க்கணும்? | NISM XV Chapter 4
54. GDP, Inflation, Repo Rate: உங்க Share-ஐ எப்படி தொடுது? | NISM XV Chapter 5
55. நல்ல Company, தப்பான Industry! Porter's 5 Forces | NISM XV Chapter 6
56. Company-ஐ Check பண்ண 10 கேள்விகள் | NISM XV Chapter 7
57. Balance Sheet-ஐ 10 நிமிஷத்துல படிக்கலாம் | NISM XV Chapter 8 Part 1
58. லாபம் இருக்கு, காசு இல்ல! Cash Flow ரகசியம் | NISM XV Chapter 8 Part 2
59. 12 Ratios, ஒரே ஒரு கடை Example | NISM XV Chapter 8 Part 3
60. Bonus, Split, Rights: உங்க பணம் உண்மையில கூடுதா? | NISM XV Chapter 9
61. P/E 10 Cheap-ஆ, 50 Costly-யா? | Valuation NISM XV Part 1
62. ஒரு Company-ஓட உண்மையான விலை என்ன? DCF எளிமையா | Valuation NISM XV Part 2
63. Candle, Support, Resistance: Technical Analysis Basics | NISM XV Part 1
64. Moving Average, RSI, Volume: எதை எப்போ பார்க்கணும்? | NISM XV Part 2
65. Return 20%, ஆனா Risk எவ்வளவு? Beta, Standard Deviation | NISM XV
66. நல்ல Research Report எப்படி இருக்கும்? | NISM XV
67. Research Analyst பண்ணக்கூடாத 7 விஷயங்கள் | SEBI Rules | NISM XV
68. 100 Marks Grand Test: Research Analyst Exam | NISM XV Practice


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
9. Black Hole பக்கத்துல போனா உங்களுக்கு என்ன ஆகும்?
10. 72 நொடி Signal: விண்வெளியில இருந்து யார் அனுப்பினது?
11. மனுஷன் அனுப்பினதுலயே ரொம்ப தூரம் போனது: Voyager
12. நாளைக்கு நிலா காணாம போனா?
13. சூரியன் எப்போ சாகும்? பூமிக்கு என்ன ஆகும்?
14. பூமியோட இரட்டை, ஏன் நரகம் ஆச்சு? Venus கதை
15. வேற சூரிய குடும்பத்துல இருந்து வந்த விருந்தாளி: Oumuamua
16. பிரபஞ்சம் எங்க முடியுது?
17. Apollo 13: திரும்பி வந்த மூணு பேர்
18. பனிக்கு அடியில ஒரு கடல்! Europa-ல உயிர் இருக்கா?
19. பிரபஞ்சத்துல பெரும்பகுதி காணாம போச்சு! Dark Matter
20. Mars-ல இருந்த தண்ணி எங்க போச்சு?
21. வெளிச்சமே இல்ல, ஆனா உயிர் இருக்கு! கடலடி எரிமலை வாய்கள்
22. ஆழ்கடல் அரக்கன்: Giant Squid உண்மையா?
23. இவ்வளவு பெரிய பிரபஞ்சம். எல்லாரும் எங்க? Fermi Paradox
24. 4 Kilometre பனிக்கு அடியில ஒரு ஏரி! Lake Vostok
25. 9 பேர், ஒரு பனிமலை, ஒரு இரவு: Dyatlov Pass
26. 1908: ஒரு காடே சாஞ்சு போச்சு! Tunguska
27. யாராலயும் படிக்க முடியாத புத்தகம்: Voynich
28. 2,000 வருஷத்துக்கு முன்னாடி ஒரு Computer? Antikythera
29. வானத்துல இருந்து மட்டும் தெரியுற ஓவியம்: Nazca Lines
30. MH370: Official Report என்ன சொல்லுது?
31. நேரம் மெதுவா ஓடுற இடம் இருக்கா? Time Dilation
32. 100 வருஷமா யாரும் பார்க்காத கப்பல்: Endurance
33. பூமிக்குள்ள என்ன இருக்கு? நம்ம 12 kilometre தான் தோண்டியிருக்கோம்!
34. தூங்காத கிரகம்: ஒரு பக்கம் பகல், ஒரு பக்கம் இரவு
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

| # title: 67 மார்க் எடுத்தும் FAIL! | 3 NISM Exams Explained in Tamil
| # desc: Mutual Fund (V-A), Research Analyst (XV), Equity Derivatives (VIII): 3 NISM exams-க்கும் என்ன difference, negative mark calculation, உங்களுக்கு எது set ஆகும்.
| # short: 1-3,52-61
| # src: https://www.nism.ac.in/curriculum-mutual-fund-distributors/ ; https://www.nism.ac.in/wp-content/uploads/2025/12/Annexure-I-Syllabus.pdf ; https://www.nism.ac.in/revamp-nism/equity-derivatives/
| [Hook | exam hall, answer sheet with a big red FAIL]
| 100 marks exam. 67 questions correct. Pass mark 60. ஆனாலும் ஒருத்தர் Fail ஆகிட்டார்! || 67 Correct = FAIL? || big
| எப்படி? இதுக்கான பதில் இந்த video-ல இருக்கு. || Pass Mark 60. How? || 
| இந்த ஒரு calculation தெரியாம exam எழுத போகாதீங்க. || Learn this before the Exam || 
| This is Jeeva, welcome to Money Mastery Tamil! || Money Mastery Tamil || big
| இது ஒரு educational video மட்டும் தான். எந்த share-ஐயும், எந்த fund-ஐயும் நாம recommend பண்ணல. || Educational Video Only || 
| இன்னைக்கு நாம 4 things பார்க்கப் போறோம். || Today: 4 Things || big
| (gap)
| Number 1, NISM-னா என்ன? || What is NISM? || list:1
| (gap)
| Number 2, 3 exams-க்கும் என்ன difference? || Three Exams || list:2
| (gap)
| Number 3, negative mark calculation. || Negative Marks || list:3
| (gap)
| Number 4, உங்களுக்கு எந்த exam set ஆகும்? || Which one for You? || list:4
| (gap)
| [1 NISM | driving licence beside a certificate on a desk]
| Number 1. Car ஓட்டணும்னா driving licence வேணும். அதே மாதிரி, share market-ல சில வேலைகளை பண்ணணும்னா NISM certificate வேணும். || Driving Licence = NISM Certificate || compare
| NISM-னா National Institute of Securities Markets. இதை ஆரம்பிச்சது SEBI. || NISM: National Institute of Securities Markets || 
| SEBI தான் நம்ம நாட்டோட market-ஐ கவனிக்கிற regulator. || SEBI = Market Regulator || 
| ஒரு விஷயம் ஞாபகம் வச்சுக்கோங்க. நீங்க உங்க சொந்த பணத்துல share வாங்க, SIP போட, இந்த exam தேவையே இல்ல. || Your Own Money: No Exam || 
| மத்தவங்களுக்காக வேலை பண்ணும்போது தான் இது தேவை. || Working for Others: Exam || 
| [2 First exam | a helper filling a form with a family at a table]
| Number 2. NISM-ல நிறைய exams இருக்கு. அதுல நாம 3 exams-ஐ முழுசா படிக்கப் போறோம். || 3 Exams || big
| (gap)
| First exam, Mutual Fund Distributor. Series 5A. || Series V-A: Mutual Fund Distributor || list:1
| உங்க பக்கத்து வீட்டுக்காரர் வந்து, மாசம் 2,000 rupees save பண்ணணும், எந்த fund-ல போடலாம்னு கேக்குறார். || ₹2,000 a Month. Where? || 
| அவருக்கு mutual fund-ஐ அறிமுகம் பண்ணி, form, KYC, SIP எல்லாத்துக்கும் help பண்ற வேலை தான் Mutual Fund Distributor. || Form, KYC, SIP Help || 
| இதுல 100 questions, 2 hours. Pass mark 50. || 100 Questions, 2 Hours, Pass 50 || 
| இதுல negative mark இல்ல! அதனால தெரியாத கேள்விக்கும் பதில் போடலாம். || No Negative Marks || tick
| Pass ஆனதும் வேலை முடியல. AMFI கிட்ட ARN number வாங்கணும். அதுக்கு 3,540 rupees fees. || ARN Fee: ₹3,540 || 
| ARN வந்த பிறகு தான் fund-ஐ distribute பண்ண முடியும். || Exam → ARN → Start Work || flow
| (gap)
| [2 Second exam | analyst desk with company reports and a magnifying glass]
| Second exam, Research Analyst. Series 15. || Series XV: Research Analyst || list:2
| ஒரு doctor, patient-ஐ check பண்ற மாதிரி, ஒரு company-ஐ check பண்றவங்க தான் Research Analyst. || Company Doctor || compare
| Sales increase ஆகுதா, decrease ஆகுதா, loan எவ்வளவு இருக்கு, இதெல்லாம் பார்த்து report எழுதுவாங்க. || Sales, Profit, Loan → Report || flow
| Exam 100 marks, 2 hours. 80 questions தனித்தனியா வரும். || 80 Questions = 80 Marks || 
| மீதி 20 marks-க்கு 5 case studies. ஒரு கதை மாதிரி கொடுத்து, அதுல இருந்து 4 questions கேப்பாங்க. || 5 Case Studies × 4 = 20 Marks || calc:5*4=20
| Pass mark 60. || Pass 60 || big
| இங்க ஒரு shortcut சொல்றேன். இந்த exam-ல 15 chapters இருக்கு. ஆனா 4 chapters-ல இருந்து மட்டும் 49 marks வருது! || 4 Chapters = 49 Marks || big
| Technical Analysis, 15 marks. Financial Analysis, 12 marks. Valuation, 12 marks. Legal and Regulatory, 10 marks. || Technical 15, Financial 12, Valuation 12, Legal 10 || calc:15+12+12+10=49
| அதனால இந்த 4 chapters-ஐ முதல்ல strong ஆக்கிக்கோங்க. ஆனா மத்த chapters-ஐ விட்டுடாதீங்க. 49 மட்டும் வச்சு pass ஆக முடியாது. || 49 is not Enough || 
| (gap)
| [2 Third exam | broker office with trading screens, blurred charts]
| Third exam, Equity Derivatives. Series 8. || Series VIII: Equity Derivatives || list:3
| Futures and Options, F and O-னு கேள்விப்பட்டிருப்பீங்க. அது தான் derivatives. || F&O = Derivatives || 
| Broker office-ல இந்த பிரிவுல order போடுற, இல்ல sales பண்ற வேலைக்கு இந்த exam. || Broker Office: F&O Dealers, Sales || 
| 100 questions, 2 hours. Pass mark 60. இதுலயும் negative mark இருக்கு. || 100 Questions, Pass 60, Negative Marks || 
| ஒரு எச்சரிக்கை. இந்த exam pass ஆனா F and O trading-ல லாபம் வரும்னு அர்த்தம் கிடையாது. || Certificate ≠ Profit || warn
| F and O-ல risk ரொம்ப அதிகம். நாம இதை படிக்கிறது புரிஞ்சுக்க மட்டும் தான். || High Risk || warn
| இந்த 3 exams-க்கும் fees ஒரே மாதிரி தான். 1,500 rupees. Payment charges தனி. Certificate 3 years valid. || Fee ₹1,500, Valid 3 Years || 
| [Trick | three number blocks 5, 15, 8 on a table]
| இப்போ ஞாபகம் வச்சுக்க ஒரு trick. 5, 15, 8. இதை ஒரு கடை மாதிரி நினைச்சுக்கோங்க. || Memory Trick: 5, 15, 8 || big
| 5, fund-ஐ கொடுக்கிறவர். 15, company-ஐ ஆராயுறவர். 8, derivatives order போடுறவர். || 5 Distribute, 15 Research, 8 Derivatives || list
| Pass mark-க்கும் trick இருக்கு. 5-ல ஆரம்பிக்கிற exam-க்கு 50. மத்த 2 exams-க்கும் 60. || 5A → 50, 15 → 60, 8 → 60 || 
| [3 Negative marks | answer sheet, red pen, calculator]
| Number 3. முதல்ல கேட்ட கேள்விக்கு வருவோம். 67 correct போட்டும் எப்படி Fail? || 67 Correct = FAIL? || big
| Research Analyst, Derivatives, இந்த 2 exams-லயும் ஒரு கேள்வி தப்பானா 0.25 mark minus. || 1 Wrong = −0.25 || 
| அதாவது, 4 questions தப்பானா 1 mark போயிடும். || 4 Wrong = −1 Mark || calc:4*0.25=1
| ரவி 100 questions-க்கும் பதில் போட்டார். 67 correct. 33 wrong. Calculator-ல போட்டு பார்க்கலாம். || Ravi: 67 Correct, 33 Wrong || 
| 33 into 0.25, equal to 8.25. || 33 × 0.25 = 8.25 || calc:33*0.25=8.25
| 67 minus 8.25, equal to 58.75. Pass mark 60. ரவி Fail! || 67 − 8.25 = 58.75 → FAIL || calc:67-8.25=58.75
| இப்போ பிரியா. அவங்க 80 questions-க்கு மட்டும் தான் பதில் போட்டாங்க. 65 correct. 15 wrong. 20 questions-ஐ விட்டுட்டாங்க. || Priya: 65 Correct, 15 Wrong, 20 Skipped || 
| 15 into 0.25, equal to 3.75. 65 minus 3.75, equal to 61.25. பிரியா Pass! || 65 − 3.75 = 61.25 → PASS || calc:65-3.75=61.25
| பார்த்தீங்களா? ரவிக்கு 2 correct answers அதிகம். ஆனா Pass ஆனது பிரியா. || Ravi 58.75, Priya 61.25 || compare
| அப்போ தெரியாத கேள்வியை எப்பவும் விட்டுடணுமா? இல்ல. 4 options-ல 2 options கண்டிப்பா தப்புனு தெரிஞ்சா, மீதி 2-ல ஒண்ணை choose பண்ணலாம். || 2 Options Left → Try || tick
| எதுவுமே தெரியலனா விட்டுடுங்க. || No Idea → Skip || 
| [4 Which one | three doors, each with a sign]
| Number 4. உங்களுக்கு எந்த exam? 3 questions கேக்குறேன். மனசுக்குள்ள பதில் சொல்லுங்க. || Which Exam for You? || big
| (gap)
| Question 1. உங்களுக்கு மக்கள்கிட்ட பேச பிடிக்குமா? அப்போ Mutual Fund Distributor. || Love Talking to People → 5A || list:1
| (gap)
| Question 2. Numbers, news, reports படிக்க பிடிக்குமா? அப்போ Research Analyst. || Love Numbers → 15 || list:2
| (gap)
| Question 3. Broker office-ல வேலை பார்க்கணுமா? அப்போ Equity Derivatives. || Broker Office Job → 8 || list:3
| (gap)
| எதுவும் புரியலனா, 5A-ல ஆரம்பிங்க. Pass mark 50, negative mark இல்ல. ஆரம்பிக்கிறவங்களுக்கு இது easy. || Not Sure? Start with 5A || 
| [Three people | college student, shop owner and an accountant at one table]
| இன்னும் தெளிவாக, 3 people-ஓட கதையை பார்க்கலாம். || 3 People, 3 Choices || big
| (gap)
| First, பிரியா. Insurance office-ல வேலை. தினமும் customers-ஐ சந்திக்கிறாங்க. பேச ரொம்ப பிடிக்கும். || Priya: Loves Meeting People || list:1
| பிரியாவுக்கு Series 5A set ஆகும். ஏற்கனவே தெரிஞ்ச customers-க்கே mutual fund-ஐயும் explain பண்ணலாம். || Priya → V-A || tick
| (gap)
| Second, அருண். B.Com முடிச்சவர். Balance sheet பார்த்தா தூக்கம் வராது, ஆர்வம் வரும். || Arun: Loves Numbers || list:2
| அருணுக்கு Series 15. ஆனா ஒரு விஷயம். Research Analyst-ஆ SEBI-ல register பண்ண, exam மட்டும் போதாது. படிப்பு தகுதியும், மத்த conditions-ம் இருக்கு. || Arun → XV (+ SEBI Conditions) || warn
| (gap)
| Third, கார்த்திக். Broker office-ல வேலைக்கு try பண்றார். F and O desk-ல இடம் இருக்கு. || Karthik: Broker Office Job || list:3
| கார்த்திக்கு Series 8. அந்த desk-ல வேலை பண்ண இது தேவைப்படும். || Karthik → VIII || tick
| இப்போ நீங்க யார் மாதிரி? அதை வச்சே உங்க first exam-ஐ select பண்ணுங்க. || Who are You Like? || big
| 3-ம் எழுதணும்னு ஆசையா? அப்போ order முக்கியம். முதல்ல 5A, அப்புறம் 8, கடைசியா 15. || 5A → 8 → 15 || flow
| ஏன்னா 5A-ல negative mark இல்ல. பயம் போகும். Basic-ம் strong ஆகும். || Start Easy, Build the Base || 
| [Earnings | envelope with a commission slip, calculator]
| அடுத்த கேள்வி எல்லாருக்கும் இருக்கும். Mutual Fund Distributor-க்கு வருமானம் எப்படி வருது? || How does a Distributor Earn? || big
| பொதுவா customer தனியா fees கொடுக்க மாட்டார். Fund company, trail commission கொடுப்பாங்க. || Fund Company Pays Trail Commission || 
| Trail-னா, customer-ஓட பணம் fund-ல இருக்கிற வரைக்கும், ஒரு சின்ன percentage. || Paid while the Money Stays || 
| Example-க்கு, உங்க வழியா மொத்தம் 1 crore rupees invest ஆகியிருக்கு. Trail 0.8%-னு வச்சுப்போம். || Example: ₹1 Crore at 0.8% || 
| 1 crore into 0.8%, equal to 80,000 rupees. அது ஒரு வருஷத்துக்கு. || ₹1 Crore × 0.8% = ₹80,000 a Year || calc:10000000*0.008=80000
| 80,000 divided by 12, சுமார் 6,667 rupees ஒரு மாசத்துக்கு. || ₹80,000 ÷ 12 = ₹6,667 a Month || calc:80000/12=6667
| அப்போ first மாசத்துலயே பெரிய வருமானம் வராது. மெதுவா வளர்ற வேலை இது. || Slow Start, Grows with Time || warn
| Rate, fund-க்கு fund மாறும். இது ஒரு example மட்டும் தான். || Rates Differ. Example Only || 
| [Myths | three crossed out sticky notes]
| NISM பத்தி 3 தப்பான நம்பிக்கைகள். || 3 Myths || big
| (gap)
| Myth 1. Commerce படிச்சவங்க மட்டும் தான் எழுத முடியும். தப்பு! 5A எழுத எந்த subject படிச்சிருந்தாலும் பரவாயில்ல. ஆனா ARN வாங்க என்ன தகுதி வேணும்னு AMFI website-ல பாருங்க. || Only Commerce Students? No || list:1
| (gap)
| Myth 2. English நல்லா வந்தா தான் pass ஆக முடியும். Question-ஐ புரிஞ்சுக்கிற அளவு தெரிஞ்சா போதும். || Need Perfect English? No || list:2
| அதனால தான், நம்ம videos-ல முக்கியமான words-ஐ English-லயே சொல்றேன். Exam-ல அதே words வரும். || We Use the Exam's Own Words || tick
| (gap)
| Myth 3. Certificate இருந்தா யாருக்கு வேணாலும் share tips கொடுக்கலாம். ரொம்ப பெரிய தப்பு! || Certificate = Give Tips? No! || list:3
| SEBI registration இல்லாம share advice கொடுத்தா, அது சட்டப்படி தப்பு. || No SEBI Registration, No Advice || warn
| [Practice | question paper with three sample questions]
| இப்போ, exam-ல கேள்வி எப்படி இருக்கும்னு பார்க்கலாம். 3 sample questions. நீங்களும் பதில் சொல்லுங்க. || 3 Sample Questions || big
| (gap)
| Number 1. Mutual Fund exam. Indian market-ஓட securities regulator யாரு? A, RBI. B, SEBI. C, IRDAI. || Securities Regulator? A RBI, B SEBI, C IRDAI || quiz:B
| (gap)
| பதில் B, SEBI. RBI, banks-ஐ கவனிக்கும். IRDAI, insurance-ஐ கவனிக்கும். || Answer: B, SEBI || tick
| இதை ஞாபகம் வச்சுக்க ஒரு trick. SEBI-ல S, Securities. IRDAI-ல I, Insurance. RBI-ல B, Bank. || S = Securities, I = Insurance, B = Bank || list
| (gap)
| Number 2. Research Analyst exam. ஒரு company-ஓட profit 100 crore. மொத்தம் 10 crore shares இருக்கு. ஒரு share-க்கு எவ்வளவு profit? || Profit ₹100 Cr, 10 Cr Shares. EPS? || quiz:10
| (gap)
| 100 divided by 10, equal to 10 rupees. இதுக்கு பேரு Earnings Per Share, EPS. || EPS = 100 ÷ 10 = ₹10 || calc:100/10=10
| இது இந்த exam-ல அடிக்கடி வர்ற concept. EPS-ஐ வச்சு தான் P E ratio கணக்கு போடுவோம். || EPS → P/E Ratio || flow
| அந்த share-ஓட price 200 rupees-னா, 200 divided by 10, P E ratio 20. அவ்வளவு தான்! || P/E = 200 ÷ 10 = 20 || calc:200/10=20
| (gap)
| Number 3. Derivatives exam. Futures contract-னா என்ன? ஒரு கதை சொல்றேன். || What is a Futures Contract? || big
| ஒரு விவசாயி, March மாசம் நெல் அறுவடை பண்ணுவார். ஆனா இன்னைக்கே ஒரு கடைக்காரர் கிட்ட பேசி, 1 kg 30 rupees-னு price-ஐ fix பண்ணிடுறார். || Price fixed Today, Delivery in March || 
| மார்ச்ல price 25 rupees ஆனாலும், 40 rupees ஆனாலும், அவங்களுக்குள்ள 30 rupees தான். || March Price 25 or 40? Deal is ₹30 || calc:30
| இன்னைக்கே price பேசி, பின்னாடி முடிக்கிற இந்த deal தான் futures-ஓட அடிப்படை. || Futures = Future Deal at Today's Fixed Price || tick
| 3 questions-க்கும் பதில் சொல்லிட்டீங்களா? அப்போ இந்த series உங்களுக்கு கண்டிப்பா புரியும். || You can do this! || big
| [Mistakes | crumpled paper beside a neat notebook]
| Exam-ல நிறைய பேர் பண்ற 3 mistakes சொல்றேன். இதை நீங்க பண்ணாதீங்க. || 3 Common Mistakes || big
| (gap)
| Number 1. Workbook-ஐ படிக்காம, மத்தவங்க கொடுக்கிற question bank-ஐ மட்டும் மனப்பாடம் பண்றது. கேள்வியை கொஞ்சம் மாத்தினா பதில் வராது. || Only Memorising Question Banks || list:1
| (gap)
| Number 2. Calculation chapters-ஐ விட்டுடுறது. பயந்து விடுற அந்த marks தான் pass, fail-ஐ முடிவு பண்ணும். || Skipping Calculations || list:2
| (gap)
| Number 3. Time-ஐ பார்க்காம எழுதுறது. 100 questions, 120 minutes. அதாவது ஒரு question-க்கு 72 seconds. || 120 min ÷ 100 = 72 Seconds Each || calc:7200/100=72
| முதல் round-ல தெரிஞ்ச questions. Second round-ல calculation. கடைசியா doubt இருக்கிறது. இந்த order-ல எழுதுங்க. || Easy → Calculation → Doubt || flow
| [Series | staircase with four steps]
| நம்ம series எப்படி போகும்? ஒவ்வொரு module-ஐயும் 4 steps-ல படிக்கப் போறோம். || Every Module: 4 Steps || big
| Step 1, theory-ஐ கதையா புரிஞ்சுக்கிறது. Step 2, calculation. Step 3, ஞாபகம் வச்சுக்க shortcut. Step 4, இதை real market-ல எப்படி use பண்றது. || Theory → Calculation → Shortcut → Real Market || flow
| ஒவ்வொரு video-ம் முடியும்போது, exam மாதிரியே questions வரும். Video-ஐ நிறுத்தி, நீங்க முதல்ல பதில் சொல்லுங்க. || Questions in Every Video || tick
| அடுத்த video-ல, exam-க்கு register பண்றதுல இருந்து, 30 days study plan வரைக்கும் பார்க்கலாம். || Next: Register + 30 Days Plan || 
| [Summary | desk with a notebook showing a summary]
| Summary. 5A, Mutual Fund, pass 50, negative இல்ல. 15, Research Analyst, pass 60. 8, Derivatives, pass 60. || 5A: 50, 15: 60, 8: 60 || list
| இந்த details எல்லாம் NISM website-ல இருந்து எடுத்தது. Links description-ல இருக்கு. Exam-க்கு முன்னாடி ஒரு தடவை அங்க check பண்ணிக்கோங்க. || Source: nism.ac.in (Link in Description) || 
| நீங்க எந்த exam எழுதப் போறீங்க? 5, 15, 8, ஒரு number-ஐ மட்டும் comment பண்ணுங்க. || Comment: 5, 15 or 8 || big
| இது ஒரு educational video மட்டும் தான். Subscribe and Follow பண்ண மறக்காதீங்க. Thank you! || Subscribe & Follow || big


## Sample script: Galaxy Tech Corner

| # title: AI Agent-னா என்ன? டீக்கடை Example-ல புரிஞ்சுக்கோங்க | Chatbot vs AI Agent Tamil
| # desc: Chatbot-க்கும் AI Agent-க்கும் என்ன difference, ஒரு agent-க்கு வேணும்கிற 4 things, உங்க business-ல எங்க ஆரம்பிக்கலாம், என்ன கவனிக்கணும். உங்க business-க்கு automation வேணும்னா galaxytechcorner.com
| # short: 1-4,21-28
| # src: concept lesson, no outside figures; the time sums are examples worked out in the video
| [Hook | phone with unread messages beside an alarm clock at night]
| Night 11 o'clock. நீங்க தூங்கிட்டீங்க. உங்க கடைக்கு ஒரு customer message அனுப்புறார். || 11 PM: New Customer Message || big
| காலைல நீங்க பார்க்கும்போது, அவர் வேற கடைல வாங்கிட்டார். || By Morning: Customer Gone || warn
| அந்த message-க்கு, நீங்க தூங்கும்போதே பதில் சொல்லி, order-ஐயும் எழுதி வச்சா எப்படி இருக்கும்? || Reply + Order, while You Sleep || flow
| அதை பண்றது தான் AI Agent! || AI Agent || big
| This is Jeeva, welcome to Galaxy Tech Corner! || Galaxy Tech Corner || big
| இன்னைக்கு நாம 5 things பார்க்கப் போறோம். || Today: 5 Things || big
| (gap)
| Number 1, chatbot-க்கும் AI agent-க்கும் என்ன difference? || Chatbot vs AI Agent || list:1
| (gap)
| Number 2, ஒரு agent-க்கு என்னென்ன வேணும்? || What an Agent Needs || list:2
| (gap)
| Number 3, இது ஒரு நாள்ல எவ்வளவு time save பண்ணும்? || Time Saved || list:3
| (gap)
| Number 4, என்ன risk இருக்கு? || Risks || list:4
| (gap)
| Number 5, நீங்க எங்க ஆரம்பிக்கணும்? || Where to Start || list:5
| (gap)
| [1 Difference | tea shop counter with a menu board]
| Number 1. ஒரு டீக்கடைக்கு போறீங்க. வெளியே ஒரு menu board இருக்கு. || Tea Shop: Menu Board || big
| Tea 15 rupees, coffee 20 rupees. Board-ஐ பார்த்தா பதில் கிடைக்கும். || Tea ₹15, Coffee ₹20 || list
| ஆனா அந்த board உங்களுக்கு டீ போட்டு கொடுக்குமா? கொடுக்காது. || Board can't Make Tea || warn
| Chatbot-ம் அப்படி தான். கேள்வி கேட்டா பதில் சொல்லும். அவ்வளவு தான். || Chatbot: Question → Answer || flow
| இப்போ டீ மாஸ்டரை பாருங்க. நீங்க "ஒரு டீ, sugar கம்மி"-னு சொல்றீங்க. || Now the Tea Master || big
| அவர் order-ஐ புரிஞ்சுக்குவார். டீ போடுவார். காசு வாங்குவார். பால் தீர்ந்தா, வாங்கிட்டு வர சொல்லுவார். || Order → Tea → Cash → Milk Stock || flow
| யாரும் ஒவ்வொரு step-ஐயும் சொல்லித் தரல. வேலையை முடிக்கிறது தான் அவரோட goal. || One Goal: Finish the Work || tick
| இது தான் AI agent. பதில் மட்டும் இல்ல, வேலையையே முடிக்கும். || Answer vs Work Done || compare
| ஞாபகம் வச்சுக்க ஒரு line. Chatbot பேசும், agent பண்ணும். || Chatbot Talks, Agent Does || compare
| [1 Real shop | small shop counter with a phone and a bill book]
| ஒரு real example பார்க்கலாம். மீனா, ஒரு cake shop வச்சிருக்காங்க. || Example: Meena's Cake Shop || big
| Customer message: "Saturday 1 kg chocolate cake வேணும்." || "1 kg Chocolate Cake, Saturday" || 
| Chatbot-ஆ இருந்தா, "1 kg cake 650 rupees"-னு சொல்லிட்டு நின்னுடும். || Chatbot: "₹650." Stops. || 
| Agent என்ன பண்ணும்? First, Saturday-க்கு எத்தனை orders இருக்குனு பார்க்கும். || Checks Saturday's Orders || tick
| Next, cake-ல என்ன பேர் எழுதணும்னு கேக்கும். || Asks the Name on the Cake || tick
| அப்புறம், Google Sheet-ல order-ஐ எழுதும். || Writes it in Google Sheets || tick
| கடைசியா, மீனாவுக்கு ஒரு message அனுப்பும். "New order வந்திருக்கு, okay-வா?" || Sends Meena: "New Order. OK?" || tick
| மீனா பண்ண வேண்டியது, "okay"-னு ஒரே ஒரு word. || Meena's Work: One Word || big
| [2 Four things | notebook with a list and a pen]
| Number 2. ஒரு AI agent-க்கு 4 things வேணும். || An Agent needs 4 Things || big
| (gap)
| First, goal. என்ன வேலை, எப்போ முடிஞ்சதுனு தெளிவா சொல்லணும். || Goal: Clear Work || list:1
| (gap)
| Second, brain. அதாவது ChatGPT, Claude, Gemini மாதிரி ஒரு AI model. || Brain: AI Model || list:2
| (gap)
| Third, tools. WhatsApp, email, Google Sheet, calendar. Agent-ஓட கை, கால் இது தான். || Tools: WhatsApp, Email, Sheet || list:3
| (gap)
| Fourth, memory. பழைய customer என்ன வாங்கினார், என்ன பிடிக்கும்னு ஞாபகம் வச்சுக்கிறது. || Memory: Old Customers || list:4
| (gap)
| இதுல ஒண்ணு இல்லனாலும் என்ன ஆகும்? || If One is Missing? || big
| Goal இல்லனா, என்ன பண்ணணும்னே தெரியாது. || No Goal = Lost || compare
| Tools இல்லனா, வெறும் பேச்சு தான். அது பழையபடி chatbot ஆகிடும். || No Tools = Just a Chatbot || compare
| Memory இல்லனா, தினமும் வர்ற customer-ஐ கூட, புது ஆள் மாதிரி கேள்வி கேக்கும். || No Memory = Same Questions Daily || compare
| அதனால எந்த software வாங்கினாலும், இந்த 4 things இருக்கானு கேளுங்க. || Goal, Brain, Tools, Memory || list
| [3 Time | calculator and a notebook on a wooden table]
| Number 3. இது எவ்வளவு time save பண்ணும்? Calculate பண்ணி பார்க்கலாம். || How Much Time? || big
| உங்களுக்கு ஒரு நாளைக்கு 40 messages வருதுனு வச்சுப்போம். ஒவ்வொண்ணுக்கும் 3 minutes. || 40 Messages, 3 Minutes Each || 
| 40 into 3, equal to 120 minutes. அதாவது 2 hours! || 40 × 3 = 120 Minutes || calc:40*3=120
| ஒரு மாசத்துக்கு, 2 hours into 30 days, 60 hours. || 2 × 30 = 60 Hours a Month || calc:2*30=60
| இதுல பாதி messages ஒரே மாதிரி கேள்வி தான். Price என்ன, address எங்க, open-ஆ இருக்கா? || Same Questions Again and Again || 
| அந்த பாதியை மட்டும் agent பார்த்தா கூட, 60 divided by 2, 30 hours மிச்சம்! || 60 ÷ 2 = 30 Hours Saved || calc:60/2=30
| இது ஒரு example calculation தான். உங்க messages count-ஐ போட்டு, நீங்களே calculate பண்ணி பாருங்க. || Example. Use Your Own Count || 
| அந்த 30 hours-ல, நீங்க புது customers-ஐ பார்க்கலாம். இல்ல, வீட்டுல family-யோட இருக்கலாம். || 30 Hours for You || tick
| [4 Risks | warning sign beside a laptop]
| Number 4. இப்போ risk. இதை யாரும் சொல்ல மாட்டாங்க. || Risks: Know This First || warn
| (gap)
| Risk 1. AI சில நேரம் தப்பா பதில் சொல்லும். அதுவும் ரொம்ப confident-ஆ சொல்லும். || Confident, but Wrong || list:1
| அதனால price list, timing, address, இதை நீங்க எழுதி கொடுக்கணும். அதை மட்டும் வச்சு பதில் சொல்ல சொல்லணும். || Give it Your Own Price List || tick
| (gap)
| Risk 2. பணம். Refund, discount, payment, இதை agent-ஐ தனியா முடிவு பண்ண விடாதீங்க. || Money: You Decide || list:2
| Agent உங்களுக்கு message அனுப்பட்டும். Okay சொல்றது நீங்களா இருக்கட்டும். || Agent Asks → You Approve || flow
| (gap)
| Risk 3. Privacy. Customer-ஓட phone number, address உங்க கிட்ட ஒரு நம்பிக்கைல கொடுத்தது. || Customer Data || list:3
| Password, OTP, bank details, இதை எந்த AI-க்கும் கொடுக்காதீங்க. || Never Share Password, OTP || warn
| ஒரே line-ல சொல்லணும்னா, வேலை AI பண்ணட்டும். பொறுப்பு நம்ம கிட்ட இருக்கட்டும். || Work: AI, Responsibility: You || compare
| [5 Start | desk with a phone, a notebook and a cup of tea]
| Number 5. எங்க ஆரம்பிக்கிறது? 3 steps தான். || Start in 3 Steps || big
| (gap)
| Step 1. இந்த week, நீங்க திரும்ப திரும்ப பண்ற வேலைகளை எழுதுங்க. || Write Your Repeated Work || list:1
| (gap)
| Step 2. அதுல ரொம்ப easy-ஆன ஒண்ணை மட்டும் எடுங்க. முதல்லயே எல்லாத்தையும் மாத்தாதீங்க. || Pick One Easy Job || list:2
| (gap)
| Step 3. முதல் 2 weeks, agent எழுதுற ஒவ்வொரு பதிலையும் நீங்க check பண்ணுங்க. நம்பிக்கை வந்த பிறகு விடுங்க. || Check Every Reply for 2 Weeks || list:3
| (gap)
| எந்த வேலை நல்ல start? "Open-ஆ இருக்கா, price என்ன"-னு வர்ற கேள்விகள். தப்பானாலும் பெரிய loss இல்ல. || Good Start: Common Questions || tick
| எதை முதல்ல தொடக்கூடாது? பணம் சம்பந்தப்பட்டது, complaint, medical மாதிரி விஷயங்கள். || Not First: Money, Complaints || warn
| [Myths | three sticky notes on a cork board]
| AI agent பத்தி 3 தப்பான நம்பிக்கைகள் பார்க்கலாம். || 3 Myths || big
| (gap)
| Myth 1. Coding தெரிஞ்சா தான் பண்ண முடியும். அப்படி இல்ல. Boxes-ஐ line போட்டு connect பண்ற மாதிரி tools இருக்கு. || Need Coding? Not Always || list:1
| அதை step by step எப்படி பண்றதுனு, இந்த channel-லயே அடுத்தடுத்த videos-ல பார்க்கலாம். || Coming Videos: Step by Step || tick
| (gap)
| Myth 2. Agent வச்சா staff-ஐ வேலைய விட்டு அனுப்பிடலாம். இல்ல. திரும்ப திரும்ப பண்ற வேலை தான் குறையும். || Replaces Your Staff? No || list:2
| ஒரு கோபமான customer-ஐ சமாதானம் பண்ண, இன்னைக்கும் ஒரு மனுஷன் தான் வேணும். || Angry Customer needs a Human || tick
| (gap)
| Myth 3. ஒரு தடவை setup பண்ணிட்டா, அதுக்கப்புறம் பார்க்கவே வேண்டாம். தப்பு! || Set it and Forget it? No || list:3
| Price மாறும், offer மாறும், timing மாறும். அதை agent-க்கு update பண்ணணும். || Update Price, Offer, Timing || tick
| புது staff-க்கு சொல்லித் தர்ற மாதிரி தான் இதுவும். முதல்ல சொல்லித் தரணும், அப்புறம் கவனிக்கணும். || Train it like New Staff || compare
| [Who | hotel, clinic and tuition centre name boards]
| யாருக்கெல்லாம் இது use ஆகும்? || Who can Use It? || big
| Hotel-ல table booking. Clinic-ல appointment. Tuition center-ல fees reminder. || Booking, Appointment, Reminder || list
| Real estate-ல site visit time fix பண்றது. Textile shop-ல "stock இருக்கா"-ங்கிற கேள்வி. || Site Visit, Stock Check || list
| பெரிய company தான் use பண்ணணும்னு இல்ல. ஒரே ஒரு ஆள் நடத்துற கடைக்கு தான் இது ரொம்ப தேவை. || Small Shops need it Most || tick
| [Summary | notebook showing a summary]
| Summary. Chatbot பேசும், agent வேலையை முடிக்கும். || Chatbot Talks, Agent Does || compare
| Goal, brain, tools, memory. இந்த 4 things வேணும். || Goal, Brain, Tools, Memory || list
| பணம், password, இது ரெண்டும் எப்பவும் உங்க கைல. || Money and Password: Yours || warn
| Homework ஒண்ணு. நீங்க தினமும் திரும்ப திரும்ப பண்ற ஒரு வேலையை comment பண்ணுங்க. || Comment One Repeated Job || big
| உங்க business-க்கு AI automation, website, app, CRM, எந்த service வேணும்னாலும், இல்ல ஒரு project பண்ணணும்னாலும், எங்களை கேளுங்க. || galaxytechcorner.com || big
| Galaxy Tech Corner-ஐ Subscribe and Follow பண்ண மறக்காதீங்க. Thank you! || Subscribe & Follow || big


## Sample script: Wallet & Wall Street

| # title: Full Coverage Isn't Full: The Deductible Math on Your Car Insurance
| # desc: Liability, collision, comprehensive, deductibles and the break-even calculation most drivers skip. Educational only.
| # short: 1-4,27-36
| # src: https://www.bankrate.com/insurance/car/average-cost-of-car-insurance/
| [Hook | rainy street, silver sedan with a dented front bumper]
| Your car gets hit in a parking lot. The repair bill is nine hundred dollars. || Repair Bill: $900 || big
| You have full coverage. You call your insurer. And they pay you... nothing. || Insurance Pays: $0 || big
| No trick. No fine print scam. Just one number on your policy that most people never think about. || One Number Decides || 
| Let's find that number, and do the math that could lower your bill. || Let's Do the Math || 
| This is Jeeva, welcome to Wallet and Wall Street. || Wallet & Wall Street || big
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
| Tomorrow, one line on your credit card statement that can turn two thousand dollars into more than eleven years of payments. || Next: The Minimum Payment Trap || 
| Sources are in the description. Subscribe, and I'll see you in the next one. || Subscribe || big


## Sample script: வழித்தோன்றல்

| # title: யாதும் ஊரே யாவரும் கேளிர்: முழுப் பாடலும் பொருளும் | புறநானூறு
| # desc: கணியன் பூங்குன்றனார் பாடிய புறநானூற்றுப் பாடல் முழுமையாக, வரிக்கு வரி பொருளுடன், இன்றைய வாழ்க்கைக்கு.
| # short: 1-4,30-37
| # poem: purananuru:192
| [தொடக்கம் | river at dawn with a small wooden raft]
| உலகம் முழுவதும் அறிந்த ஒரு தமிழ் வரி உண்டு. ஆனால், அதற்குப் பின்னால் வரும் பன்னிரண்டு வரிகளை நம்மில் பலர் படித்ததே இல்லை. || ஒரு வரி தெரியும். மீதி வரிகள்? || big
| அந்த வரிகளில் தான், கவலை இல்லாமல் வாழும் வழி இருக்கிறது. || கவலை இல்லாமல் வாழும் வழி || 
| வழித்தோன்றலுக்கு வரவேற்கிறோம். || வழித்தோன்றல் || big
| இன்று நாம் காணும் பாடல், புறநானூற்றில் நூற்றுத் தொண்ணூற்று இரண்டாம் பாடல். பாடியவர், கணியன் பூங்குன்றனார். || புறநானூறு · கணியன் பூங்குன்றனார் || 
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
| [ஒரு கதை | bus stop in rain, two strangers under one umbrella]
| இதை வாழ்ந்து காட்டும் ஒரு சிறிய கதை. || ஒரு சிறிய கதை || big
| வேலை தேடி, ஓர் இளைஞர் புதிய நகரத்துக்கு வந்தார். கையில் ஒரு பை, நெஞ்சில் பயம். || புதிய நகரம், கையில் ஒரு பை || 
| இரவு நேரம். மழை. தங்க இடம் கிடைக்கவில்லை. தேநீர்க் கடையில் இருந்த ஒரு பெரியவர், என் கடையிலேயே இன்று இரவு தங்கிக்கொள் என்றார். || "இன்று இரவு இங்கேயே தங்கிக்கொள்" || 
| இளைஞர் கேட்டார். என்னை உங்களுக்குத் தெரியாதே, எப்படி நம்புகிறீர்கள்? || "என்னை உங்களுக்குத் தெரியாதே?" || 
| பெரியவர் சொன்னார். நானும் இந்த ஊருக்கு ஒரு நாள் இப்படித் தான் வந்தேன். || "நானும் இப்படித் தான் வந்தேன்" || big
| அந்தப் பெரியவர் இந்தப் பாடலைப் படித்திருக்க மாட்டார். ஆனால், அதை வாழ்ந்து கொண்டிருந்தார். || பாடலைப் படிக்கவில்லை, வாழ்ந்தார் || 
| ஊர் என்பது நாம் பிறந்த இடம் மட்டும் அல்ல. நம்மை ஏற்றுக் கொள்ளும் இடம் எல்லாம் ஊர் தான். || நம்மை ஏற்கும் இடம் எல்லாம் ஊர் || big
| [இன்றைய வாழ்க்கை | family looking at a phone at home in the evening]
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
| [நிறைவு | sunset over the same river]
| ஏறத்தாழ இரண்டாயிரம் ஆண்டுகளுக்கு முன், சாதி, நாடு, மொழி எல்லாவற்றையும் கடந்து, ஒரு தமிழர் சொன்ன வார்த்தை இது. || இரண்டாயிரம் ஆண்டுப் பழைமை || 
| இந்தப் பாடலில் உங்களுக்குப் பிடித்த வரி எது? கருத்துப் பகுதியில் எழுதுங்கள். || உங்களுக்குப் பிடித்த வரி எது? || 
| இது போன்ற முழுப் பாடல்களைப் பொருளுடன் கேட்க, வழித்தோன்றலைப் பின்தொடருங்கள். நன்றி. வணக்கம். || வழித்தோன்றல் · நன்றி || big


## Sample script: Nattu Boltu

| # title: உங்க Bike Engine உள்ள என்ன நடக்குது? 4 Strokes + எப்படி Care பண்றது
| # desc: Four stroke engine எப்படி work ஆகுது, engine oil, chain, spark plug care, cost calculation. Nattu Boltu.
| # short: 1-6,16-32
| [Hook | motorcycle at a red signal, engine idling]
| உங்க bike 60 kilometre speed-ல போகும்போது, engine உள்ள ஒவ்வொரு second-க்கும் சுமார் 40 blasts நடக்குது! || About 40 Tiny Blasts a Second! || big
| 40 வெடி. ஆனா உங்களுக்கு அது ஒரு smooth சத்தமா மட்டும் தான் கேக்குது. || You Hear only a Smooth Sound || 
| அந்த வெடி எப்படி சக்கரத்தை சுத்த வைக்குது? || How does a Blast Turn a Wheel? || big
| இன்னைக்கு engine-ஐ வெட்டி, உள்ள போய் பார்க்கலாம். || Let's Cut it Open || 
| கடைசியில, engine 10 years நல்லா இருக்க என்ன பண்ணணும்னும் சொல்றேன். || Care Tips at the End || 
| Welcome to Nattu Boltu! || Nattu Boltu || big
| [Parts | cutaway engine with piston, rod, crank, two valves]
| முதல்ல உள்ள இருக்கிற parts-ஐ பார்க்கலாம். மொத்தம் 6 parts போதும். || 6 Main Parts || big
| (gap)
| Number 1, cylinder. ஒரு இரும்பு குழாய் மாதிரி. எல்லா வேலையும் இதுக்குள்ள தான் நடக்கும். || Cylinder || list:1
| (gap)
| Number 2, piston. அந்த குழாய்க்குள்ள மேலயும் கீழயும் ஓடுற ஒரு மூடி. || Piston || list:2
| (gap)
| Number 3, connecting rod. Piston-ஐயும் கீழ இருக்கிற shaft-ஐயும் சேர்க்கிற கை. || Connecting Rod || list:3
| (gap)
| Number 4, crankshaft. மேல கீழ போற அசைவை, வட்டமா சுத்துற அசைவா மாத்துறது இது தான். || Crankshaft || list:4
| Cycle pedal-ஐ நினைச்சு பாருங்க. உங்க கால் மேல கீழ போகுது. ஆனா சக்கரம் வட்டமா சுத்துது. அதே idea. || Like a Cycle Pedal || compare
| (gap)
| Number 5, valves. ரெண்டு கதவு. ஒண்ணு உள்ள விட, ஒண்ணு வெளிய அனுப்ப. || 2 Valves: In and Out || list:5
| (gap)
| Number 6, spark plug. உள்ள தீப்பொறி போடுறது. || Spark Plug || list:6
| [Stroke 1 | piston moving down, intake valve open, blue mist entering]
| இப்போ வேலை ஆரம்பிக்குது. இதுக்கு பேரு 4 stroke engine. ஏன்னா 4 steps. || 4 Strokes || big
| Stroke-னா என்ன? Piston மேல இருந்து கீழ, இல்ல கீழ இருந்து மேல ஒரு முறை போறது. || 1 Stroke = One Trip Up or Down || 
| (gap)
| Number 1, intake. || Intake || list:1
| Inlet valve திறக்குது. Piston கீழ போகுது. || Valve Opens, Piston Goes Down || flow
| Injection-ல மருந்தை இழுக்கிற மாதிரி, air-ம் petrol-ம் கலந்த mixture உள்ள இழுக்கப்படுது. || Air + Petrol || big
| ஒரு ஆச்சரியம் தெரியுமா? உள்ள போறதுல petrol ரொம்ப கொஞ்சம். 1 gram petrol-க்கு, சுமார் 14.7 grams air வேணும். || 1 g Petrol : 14.7 g Air || compare
| அதனால தான் air filter அடைச்சா, bike இழுக்கவே இழுக்காது. || Blocked Filter = Weak Pickup || warn
| [Stroke 2 | piston moving up, both valves shut, mixture glowing brighter]
| (gap)
| Number 2, compression. || Compression || list:2
| ரெண்டு valve-ம் மூடிடுச்சு. Piston மேல வருது. உள்ள இருக்கிற mixture-ஐ நசுக்குது. || Both Valves Shut, Piston Goes Up || flow
| 10 rooms-ல இருக்கிற கூட்டத்தை, ஒரே room-ல அடைக்கிற மாதிரி. கிட்டத்தட்ட 10-ல ஒரு பங்கு இடத்துக்கு சுருக்கிடும். || Squeezed to about 1/10 || big
| நசுக்கும்போது அது சூடாகும். Cycle pump அடிக்கும்போது அடியில சூடாகுமே, அதே தான். || Squeezed Air gets Hot || 
| [Stroke 3 | spark and orange flame pushing piston down]
| (gap)
| Number 3, power. இது தான் முக்கியமான stroke. || Power || list:3
| Spark plug ஒரு தீப்பொறி போடுது. Mixture பத்திக்குது. || Spark! || big
| Gas வேகமா விரிவடையும். Piston-ஐ கீழ தள்ளும். || Hot Gas Pushes the Piston || flow
| இந்த ஒரு stroke-ல தான் சக்தி கிடைக்குது. மத்த 3 strokes, சக்தியை செலவு பண்ணுது. || Only this Stroke Gives Power || big
| அப்போ மத்த 3 strokes-க்கு சக்தி எங்க இருந்து வருது? || Power for the Other 3? || big
| அங்க தான் flywheel வருது. கனமான ஒரு சக்கரம். ஒரு முறை வேகமா சுத்த விட்டா, அது நிக்காம சுத்தும். || Flywheel: Stores the Spin || 
| குழந்தைங்க விளையாடுற பம்பரம் மாதிரி. அந்த வேகத்துல தான் மத்த 3 strokes-ம் நடக்குது. || Like a Spinning Top || compare
| [Stroke 4 | piston rising, exhaust valve open, grey smoke leaving]
| (gap)
| Number 4, exhaust. || Exhaust || list:4
| Exhaust valve திறக்குது. Piston மேல வந்து, எரிஞ்ச புகையை வெளிய தள்ளுது. || Burnt Gas Goes Out || flow
| அந்த புகை தான் silencer வழியா வெளிய வருது. உடனே மறுபடியும் intake. || Then Intake Again || flow
| ஞாபகம் வச்சுக்க 4 words. இழு, நசுக்கு, வெடி, வெளியேத்து. || Suck, Squeeze, Bang, Blow || big
| [Maths | speedometer and calculator]
| இப்போ அந்த 40 வெடி கணக்கு சரியானு பார்க்கலாம். || Is 40 Correct? || big
| 60 kilometre speed-ல, ஒரு சின்ன bike engine சுமார் 4,800 RPM-ல சுத்துதுனு வச்சுப்போம். || Example: 4,800 RPM || 
| RPM-னா, ஒரு minute-ல எத்தனை சுத்து. Second-க்கு மாத்த, 60-ஆல divide பண்ணுங்க. || 4,800 ÷ 60 = 80 a Second || calc:4800/60=80
| 4 strokes முடிய, crankshaft 2 rounds சுத்தணும். 2 rounds-க்கு 1 blast. || 2 Turns = 1 Blast || 
| 80 divided by 2, equal to 40. || 80 ÷ 2 = 40 Blasts a Second || calc:80/2=40
| அதாவது 1 hour ride-ல, 40 into 3,600. 1,44,000 வெடிகள்! || 40 × 3,600 = 1,44,000 || calc:40*3600=144000
| [CC | three cylinders of different sizes on a workbench]
| நிறைய பேர் கேக்குற கேள்வி. 100 CC, 150 CC, 350 CC. இந்த CC-னா என்ன? || What is CC? || big
| Cubic centimetre. Piston கீழ போகும்போது, cylinder-ல எவ்வளவு இடம் கிடைக்குதோ, அது தான் CC. || CC = Space the Piston Sweeps || big
| 100 CC-னா, 100 ml. ஒரு சின்ன tea glass அளவு தான்! || 100 CC = 100 ml || compare
| பெரிய glass-ல அதிக mixture போகும். அதனால வெடியும் பெருசு. சக்தியும் அதிகம். || Bigger CC → Bigger Blast → More Power || flow
| ஆனா petrol-ம் அதிகம் குடிக்கும். அதனால தான் 100 CC bike-ல mileage அதிகம், 350 CC bike-ல mileage கம்மி. || More Power, Less Mileage || compare
| [Two stroke | old small motorcycle with blue smoke]
| இன்னொரு கேள்வி. பழைய bikes-ல இருந்து நீல புகை வருமே, அது ஏன்? || Why Blue Smoke? || big
| அது 2 stroke engine. ஒவ்வொரு சுத்துக்கும் ஒரு வெடி. அதனால pickup செமயா இருக்கும். || 2 Stroke: 1 Blast every Turn || 
| ஆனா அதுல petrol-ஓடவே oil-ஐயும் கலந்து எரிப்பாங்க. அந்த oil எரிஞ்சு தான் நீல புகை. || Oil Burns with Petrol = Blue Smoke || 
| காத்து மாசு அதிகம் ஆனதால, 4 stroke engine அந்த இடத்தை பிடிச்சுடுச்சு. || So 4 Stroke Took Over || 
| இப்போ உங்க 4 stroke bike-ல நீல புகை வந்தா? அது ஒரு warning. Engine oil உள்ள கசிஞ்சு எரியுதுனு அர்த்தமா இருக்கலாம். Mechanic கிட்ட காட்டுங்க. || Blue Smoke in 4 Stroke? Show a Mechanic || warn
| [Heat | engine fins glowing warm, oil dripping]
| இவ்வளவு வெடி வெடிச்சா, engine ஏன் உருகல? || Why doesn't it Melt? || big
| 2 guards இருக்காங்க. || 2 Bodyguards || big
| First, cooling. Engine மேல இருக்கிற மெல்லிய தகடுகள், fins. காத்து பட்டு சூடு வெளிய போகும். சில bikes-ல radiator இருக்கும். || Fins or Radiator: Remove Heat || list:1
| Second, engine oil. Parts ஒண்ணோட ஒண்ணு உரசாம, நடுவுல ஒரு மெல்லிய படலமா நிக்கும். || Engine Oil: Stops the Rubbing || list:2
| Oil இல்லாம engine ஓடினா, சில minutes-லயே piston cylinder-ஓட ஒட்டிக்கும். இதுக்கு பேரு engine seize. || No Oil = Engine Seize || warn
| [Care | mechanic hands checking oil level, clean cloth]
| இப்போ care. உங்க engine நீண்ட நாள் நல்லா இருக்க 5 things. || Engine Care: 5 Things || big
| (gap)
| Number 1, engine oil. உங்க bike manual-ல சொன்ன kilometre-ல மாத்துங்க. பல bikes-ல இது சுமார் 3,000 to 5,000 kilometres. || Change Oil on Time || list:1
| மாசத்துக்கு ஒரு முறை oil level பாருங்க. Bike-ஐ நேரா நிறுத்தி, manual சொல்ற மாதிரி check பண்ணுங்க. || Check the Level Every Month || tick
| (gap)
| Number 2, air filter. தூசி இருக்கிற road-ல போனா, சீக்கிரம் அடைச்சுடும். Service-ல கேட்டு check பண்ணுங்க. || Air Filter || list:2
| (gap)
| Number 3, start பண்ணதும் உடனே full throttle கொடுக்காதீங்க. 20 to 30 seconds விடுங்க. Oil மேல வர நேரம் வேணும். || Wait 20 to 30 Seconds || list:3
| (gap)
| Number 4, chain. Chain loose-ஆ இருந்தா power வீணாகும். Clean பண்ணி, chain lube போடுங்க. Engine off பண்ணிட்டு தான் தொடணும். விரல் மாட்டிக்கும். || Chain: Engine OFF First || warn
| (gap)
| Number 5, புது சத்தம் கேட்டா தள்ளிப் போடாதீங்க. சின்ன சத்தம் தான், பெரிய செலவோட first warning. || New Sound? Check Early || list:5
| [Cost | oil bottle beside a repair bill]
| செலவு கணக்கும் பார்த்துடலாம். Example-க்கு, ஒரு oil change 500 rupees. வருஷத்துக்கு 3 times. || Oil Change: ₹500 × 3 || 
| 500 into 3, equal to 1,500 rupees. || 500 × 3 = ₹1,500 a Year || calc:500*3=1500
| அதை விட்டுட்டு engine work வந்தா? Example-க்கு 9,000 rupees. || Engine Work: ₹9,000 || compare
| 9,000 divided by 1,500, 6. அதாவது 6 years oil change செலவு, ஒரே நாள்ல போயிடும். || 9,000 ÷ 1,500 = 6 Years || calc:9000/1500=6
| [Petrol tip | traffic signal, rider turning the key off]
| ஒரு bonus tip. Signal-ல 30 seconds-க்கு மேல நிக்கணும்னா, engine-ஐ off பண்ணுங்க. || Long Signal? Engine OFF || tick
| நிக்கிற bike-லயும் அந்த வெடி நடந்துட்டே தான் இருக்கு. Petrol போயிட்டே தான் இருக்கு. || Standing Still, Still Burning || 
| [Summary | engine back together, bike riding away on an open road]
| Summary. Intake, compression, power, exhaust. || Intake → Compression → Power → Exhaust || flow
| 4 strokes-ல ஒரு stroke மட்டும் தான் power. மத்ததை flywheel பார்த்துக்கும். || 1 Power Stroke + Flywheel || 
| Oil, filter, chain. இந்த 3-ஐ கவனிச்சா, engine உங்களை கவனிக்கும். || Oil, Filter, Chain || list
| அடுத்த முறை bike start பண்ணும்போது, உள்ள நடக்கிற அந்த 4 steps-ஐ நினைச்சு பாருங்க. || Think of the 4 Steps || 
| உங்க bike எத்தனை kilometres ஓடிருக்கு? Comment பண்ணுங்க. || How Many Kilometres? || big
| அடுத்த video-ல, ஒரு சின்ன தக்காளி விதை எப்படி 100 தக்காளி தருதுனு பார்க்கலாம். || Next: Seed to Tomato || 
| Subscribe and Follow பண்ண மறக்காதீங்க. Thank you! || Subscribe & Follow || big


## Sample script: Zero Light Tamil

| # title: Everest-ஐயே முழுங்குற ஆழம்! Mariana Trench அடியில என்ன இருக்கு?
| # desc: உலகத்தோட மிக ஆழமான இடம், Mariana Trench. 1875-ல ஒரு கயிறு வச்சு கண்டுபிடிச்ச கதை, 1960-ல போன முதல் 2 பேர், அடியில இருந்த plastic bag. எது நிரூபிக்கப்பட்டது, எது இன்னும் தெரியாதுன்னு இந்த video-ல பார்க்கலாம்.
| # short: 1-6,45-50
| # src: https://www.rmg.co.uk/stories/ocean/challenger-deep-deepest-point-ocean ; https://history.navy.mil/content/history/museums/nmusn/explore/prior-exhibits/2020/trieste/project-nekton.html ; https://www.rnz.co.nz/news/world/389143/mariana-trench-deepest-ever-sub-dive-finds-plastic-bag ; https://wifi.nhm.ac.uk/discover/news/2023/april/deepest-ever-fish-filmed-depth-8336-metres.html ; https://www.earthdate.org/node/482 ; https://en.wikipedia.org/wiki/Challenger_Deep
| [Hook | small steel submarine sinking through dark water, one light on]
| January 23, 1960. பசிபிக் கடல். ஒரு இரும்பு உருண்டைக்குள்ள 2 people உக்காந்திருக்காங்க. || 23 January 1960 || big
| அவங்க கீழ போயிட்டே இருக்காங்க. ஒரு மணி நேரம். ரெண்டு மணி நேரம். இன்னும் தரை வரல. || Down, and Still Down || 
| திடீர்னு ஒரு பெரிய சத்தம். அந்த submarine மொத்தமும் ஆடுது. || A Loud Crack || warn
| ஒரு window-ல விரிசல்! || The Window Cracked || warn
| மேல, 9 kilometre-க்கும் அதிகமான தண்ணி. திரும்பிப் போறதா, இல்ல கீழ போறதா? || Go Back, or Go On? || big
| அவங்க என்ன முடிவு பண்ணாங்க? அடியில என்ன பார்த்தாங்க? || What Did They See? || 
| Welcome to Zero Light Tamil! || Zero Light Tamil || big
| இன்னைக்கு நாம போகப் போற இடம், பூமியிலயே மிக ஆழமான இடம். Mariana Trench. || Mariana Trench || big
| (gap)
| [1 How deep | mountain standing on the sea floor, its top still under water]
| முதல்ல, அது எவ்வளவு ஆழம்? || How Deep? || big
| பசிபிக் கடல்ல, Guam தீவுக்குப் பக்கத்துல, கடலுக்கு அடியில ஒரு பெரிய பள்ளம் இருக்கு. || Near Guam, Pacific Ocean || 
| அதோட நீளம் சுமார் 2,500 kilometres. || Length: About 2,500 km || big
| அந்த பள்ளத்துல மிக ஆழமான இடத்துக்கு பேர், Challenger Deep. || Challenger Deep || big
| அதோட ஆழம், சுமார் 10,935 metres. || Depth: 10,935 m || big
| இந்த number பெருசா தெரியலயா? ஒரு கற்பனை பண்ணுங்க. || Imagine This || 
| Everest மலையை அப்படியே தூக்கி, இந்த பள்ளத்துல வைக்கிறோம். || Put Everest Inside || 
| Everest உயரம் 8,849 metres. || Everest: 8,849 m || 
| 10,935 minus 8,849. மலை உச்சிக்கு மேல இன்னும் 2,086 metres தண்ணி இருக்கும்! || 2,086 m of Water Above Everest || calc:10935-8849=2086
| Everest முழுசா மூழ்கிடும். உச்சி கூட வெளிய தெரியாது. || Everest: Fully Under Water || big
| (gap)
| [1 How it formed | two huge rock plates, one sliding under the other]
| இவ்வளவு பெரிய பள்ளம் எப்படி உருவாச்சு? யாராவது தோண்டினாங்களா? || How Did it Form? || big
| பூமியோட மேல் ஓடு ஒரே துண்டு இல்ல. உடைஞ்ச முட்டை ஓடு மாதிரி, பல துண்டுகள். || Earth's Shell: Broken Pieces || compare
| அந்த துண்டுகள் மெதுவா நகர்ந்துட்டே இருக்கு. கிட்டத்தட்ட உங்க நகம் வளர்ற வேகத்துல! || About as Slow as a Growing Nail || 
| இங்க Pacific Plate-னு ஒரு துண்டு, பக்கத்துல இருக்கிற துண்டுக்கு அடியில போகுது. || Pacific Plate Slides Under || flow
| ஒரு carpet-ஐ இன்னொரு carpet-க்கு அடியில தள்ளுற மாதிரி. அங்க ஒரு மடிப்பு விழும் இல்லயா? || Like One Carpet Under Another || compare
| அந்த மடிப்பு தான் Mariana Trench. || That Fold = Mariana Trench || big
| இது முடிஞ்சு போன கதை இல்ல. இந்த நிமிஷமும் அது நகர்ந்துட்டு தான் இருக்கு. || Still Moving Today || tick
| (gap)
| [2 The rope | old sailing ship at sea, sailors lowering a rope with a weight]
| Satellite இல்ல. Sonar இல்ல. அப்போ இந்த இடத்தை யார், எப்படி கண்டுபிடிச்சாங்க? || Who Found It? || big
| வருஷம் 1875. HMS Challenger-னு ஒரு British கப்பல். || 1875: HMS Challenger || big
| உலகம் முழுக்க சுத்தி, கடலைப் பத்தி தெரிஞ்சுக்கிறது தான் அதோட வேலை. || Mission: Study the Sea || 
| ஆழத்தை எப்படி அளந்தாங்க? ஒரு கயிறு. அதோட நுனியில ஒரு weight. அவ்வளவு தான். || A Rope and a Weight || flow
| March 23. கயிறை இறக்குறாங்க. போகுது, போகுது, போயிட்டே இருக்கு. || 23 March 1875 || 
| 8 kilometre-ஐ தாண்டின பிறகு தான் தரை தட்டுது! || More than 8 km Down! || big
| Scientists நம்பல. தப்பா இருக்கும்னு நினைச்சு, திரும்ப ஒரு தடவை அளக்குறாங்க. || They Measured Again || 
| அதே பதில். 8,184 metres. || Same Answer: 8,184 m || tick
| அவங்க அளந்தது பள்ளத்தோட ஓரம் தான். மிக ஆழமான இடம் இன்னும் கீழ இருந்துச்சு. || That Was Only the Edge || 
| ஆனா அன்னைக்கு ஒரு விஷயம் தெரிஞ்சது. நம்ம காலுக்கு கீழ, இன்னொரு உலகம் இருக்கு. || Another World Below || big
| (gap)
| [3 Pressure | steel ball pressed from all sides in deep dark water]
| அங்க போறது ஏன் இவ்வளவு கஷ்டம்? இருட்டா? இல்ல. குளிரா? அதுவும் இல்ல. || Why So Hard? || big
| உண்மையான எதிரி, அழுத்தம். Pressure. || The Real Enemy: Pressure || warn
| Swimming pool-ல கொஞ்சம் ஆழம் போனாலே காது வலிக்கும். அது வெறும் 2, 3 metres-க்கு. || Ears Hurt at 2-3 m || 
| கீழ போகப் போக, மேல இருக்கிற தண்ணி மொத்தமும் உங்க மேல அழுத்தும். || Deeper = Heavier || flow
| Challenger Deep-ல அந்த அழுத்தம், தரையில இருக்கிறதை விட 1,000 times-க்கும் அதிகம்! || More than 1,000 Times || big
| Example-க்கு, உங்க நகம் அளவு இடத்துல, ஒரு car-ஓட எடை நிக்கிற மாதிரி. || A Car on Your Fingernail || compare
| அதனால சாதாரண submarine அங்க போனா, காகிதம் மாதிரி கசங்கிடும். || Normal Submarine: Crushed || warn
| வெளிச்சம்? 1,000 metres தாண்டினா, சூரிய வெளிச்சம் சுத்தமா கிடையாது. || No Sunlight below 1,000 m || 
| அடியில தண்ணியோட குளிர், 1 முதல் 4 degrees Celsius. || Water: 1 to 4 °C || 
| முழு இருட்டு. உறைய வைக்கிற குளிர். நசுக்குற அழுத்தம். இதுக்குள்ள யார் போவாங்க? || Who Would Go There? || big
| (gap)
| [3 The way down | long dark water column with a small light travelling down]
| வாங்க, நாமளும் கற்பனையில கீழ போகலாம். || Let us Go Down || big
| 200 metres. சூரிய வெளிச்சம் மங்க ஆரம்பிக்குது. செடிகள் இதுக்கு கீழ வளராது. || 200 m: Light Fades || list:1
| (gap)
| 1,000 metres. முழு இருட்டு. இங்க தெரியுற ஒரே வெளிச்சம், சில உயிர்கள் தானே உருவாக்குற வெளிச்சம். || 1,000 m: Total Darkness || list:2
| (gap)
| சுமார் 3,000 metres. பாலூட்டிகள்ல ரொம்ப ஆழம் போறது ஒரு திமிங்கலம், Cuvier's beaked whale. அதோட எல்லை இது தான். || 3,000 m: The Deepest Whale Stops || list:3
| (gap)
| சுமார் 3,800 metres. இங்க தான் Titanic கப்பல் கிடக்குது. || 3,800 m: Titanic || list:4
| (gap)
| நிறைய பேருக்கு இதுவே பெரிய ஆழம். ஆனா நாம இன்னும் பாதி கூட வரல! || Not Even Halfway || big
| 6,000 metres-க்கு கீழ இருக்கிற பகுதிக்கு ஒரு பேர் இருக்கு. Hadal Zone. || Below 6,000 m: Hadal Zone || big
| Hades-ங்கிறது கிரேக்க கதைகள்ல, செத்தவங்களோட உலகம். அதுல இருந்து வந்த பேர் தான் இது. || Named after Hades || 
| 8,000 metres. மீன்களோட எல்லையும் இதுக்கு பக்கத்துல முடியுது. || 8,000 m: Near the Limit for Fish || 
| இன்னும் கீழ, கிட்டத்தட்ட 3 kilometres இருக்கு. அங்க தான் நம்ம கதை. || Almost 3 km More || big
| (gap)
| [4 Trieste | two men inside a tiny steel ball with dials and one round window]
| 2 people போனாங்க. Jacques Piccard, ஒரு scientist. Don Walsh, அமெரிக்க கடற்படை officer. || Piccard and Walsh || big
| அவங்க வண்டி பேர் Trieste. பெரிய tank, அதுக்கு கீழ ஒரு சின்ன இரும்பு உருண்டை. || Trieste || 
| அந்த உருண்டைக்குள்ள தான் 2 people-ம். நிமிர்ந்து நிக்க கூட இடம் இல்ல. || Two Men, One Steel Ball || 
| கீழ இறங்கவே சுமார் 5 hours ஆச்சு! || Going Down: About 5 Hours || big
| அப்போ தான், 9 kilometre-க்கு கீழ, நாம முதல்ல கேட்ட அந்த சத்தம். || Then, the Crack || warn
| வெளிப்பக்க window-ல விரிசல். ஆனா உள்ள தண்ணி வரல. || Cracked, but No Leak || 
| அவங்க எல்லாத்தையும் check பண்ணாங்க. Pressure சரியா இருக்கு. || They Checked Everything || tick
| அவங்க முடிவு, கீழ போகலாம்! || Decision: Keep Going || big
| கடைசியில தரை தொட்டாங்க. மனுஷன் அந்த இடத்துக்கு வந்தது, அது தான் முதல் தடவை. || First Humans at the Bottom || tick
| ஆனா ஒரு சோகம். இறங்கின வேகத்துல சேறு கிளம்பி, வெளிய எதுவுமே சரியா தெரியல. || A Cloud of Mud || warn
| அங்க இருந்தது வெறும் 20 minutes. அப்புறம் மேல கிளம்பிட்டாங்க. || Only 20 Minutes || big
| போயிட்டு வர மொத்தம் சுமார் 9 hours. 2 people-ம் பத்திரமா வந்துட்டாங்க. || 9 Hours, Both Safe || tick
| (gap)
| [5 Argument | flat pale fish shape on grey mud, half hidden]
| இப்போ ஒரு விவாதம். Piccard ஒரு விஷயம் சொன்னார். || A Claim || big
| அடியில ஒரு தட்டையான மீனைப் பார்த்தேன்னு. || "I Saw a Flat Fish" || 
| அது உண்மையா? இன்னைக்கு நிறைய scientists அதை ஒத்துக்கல. || Many Scientists Disagree || warn
| ஏன்? மீனோட உடம்பு அவ்வளவு அழுத்தத்தை தாங்காதுன்னு research சொல்லுது. || Fish Have a Limit || 
| இதுவரைக்கும் camera-ல பதிவான மிக ஆழமான மீன், 8,336 metres-ல. || Deepest Fish on Film: 8,336 m || big
| அது ஒரு snailfish. Japan பக்கத்துல இருக்கிற வேற ஒரு பள்ளத்துல filmed. || Snailfish, near Japan || 
| Mariana அடி அதை விட இன்னும் 2,599 metres கீழ. || 2,599 m Deeper Still || calc:10935-8336=2599
| அப்போ Piccard பார்த்தது என்ன? கடல் வெள்ளரி மாதிரி வேற உயிரா இருக்கலாம்னு ஒரு கருத்து. உறுதியா யாருக்கும் தெரியாது. || What Was It? Nobody Knows || big
| (gap)
| [6 Life | shrimp-like creature on pale mud lit by a lamp]
| மீன் இல்லனா, அங்க உயிரே இல்லயா? இருக்கு! || Is There Life? Yes! || tick
| இறால் மாதிரி இருக்கிற சின்ன உயிர்கள். பேர், amphipods. || Amphipods || big
| கடல் வெள்ளரிகளும் அங்க இருக்கு. || Sea Cucumbers || tick
| சூரிய வெளிச்சமே இல்லாம என்ன சாப்பிடும்? || What Do They Eat? || 
| மேல இருந்து விழுற துகள்கள். செத்த மீன், செடி, எல்லாம் மெதுவா கீழ வந்து சேரும். || Food Falls from Above || flow
| நம்ம மேல தூக்கிப் போடுறது, அவங்களுக்கு கீழ சாப்பாடு. இதை ஞாபகம் வச்சுக்கோங்க. அடுத்து வரப் போறது அதிர்ச்சி. || Remember This || big
| (gap)
| [7 Plastic | plastic bag lying on pale sea floor in a beam of light]
| 1960-க்கு அப்புறம், 52 years யாருமே அங்க போகல. || 52 Years, Nobody || calc:2012-1960=52
| 2012-ல ஒருத்தர் தனியா போனார். Titanic படம் எடுத்த James Cameron! || 2012: James Cameron, Alone || big
| அவர் submarine-ல ஒரு ஆள் மட்டும் தான் உக்கார முடியும். || Room for One Person || 
| கீழ போக அவருக்கு 2 hours 36 minutes தான் ஆச்சு. Trieste-ஐ விட கிட்டத்தட்ட பாதி நேரம். || 2 Hours 36 Minutes || big
| அவர் போன ஆழம், 10,908 metres. || 10,908 m || 
| அங்க அவர் பார்த்தது, சமமான, மெத்துன்னு இருக்கிற ஒரு வெறும் தரை. || A Flat, Soft, Empty Plain || 
| அப்புறம் 2019. Victor Vescovo-னு ஒரு explorer. || 2019: Victor Vescovo || big
| அவர் அடியில 4 hours சுத்திப் பார்த்தார். புது உயிர்களைப் பார்த்தார். || Four Hours at the Bottom || 
| கூடவே, மனுஷன் உருவாக்கின ஒண்ணையும் பார்த்தார். || And Something Man-made || 
| ஒரு plastic bag. மிட்டாய் காகிதங்கள். || A Plastic Bag. Sweet Wrappers. || warn
| யோசிச்சுப் பாருங்க. அது மனுஷன் அங்க போன 3rd time தான். ஆனா நம்ம குப்பை, அதுக்கு முன்னாடியே போயிடுச்சு! || Our Waste Got There First || big
| இதுக்கு அப்புறம் நிறைய பேர் போனாங்க. 2022 வரைக்கும், மொத்தம் 27 people. || By 2022: 27 People || big
| நிலாவுல நடந்தவங்க 12 people. ரெண்டுமே எவ்வளவு அபூர்வம் பாருங்க! || Moon Walkers: 12 || compare
| (gap)
| [Why it matters | scientist's desk with a sea map and rock samples]
| சரி, இவ்வளவு கஷ்டப்பட்டு ஏன் அங்க போகணும்? || Why Go There? || big
| (gap)
| First, நிலநடுக்கம். ஒரு plate இன்னொண்ணுக்கு அடியில போற இடங்கள்ல தான், உலகத்தோட மிகப் பெரிய earthquakes உருவாகுது. || The Biggest Earthquakes || list:1
| அதைப் புரிஞ்சுக்க, இந்த மாதிரி பள்ளங்களைப் படிக்கணும். || Study the Trench, Understand the Quake || tick
| (gap)
| Second, உயிர். இவ்வளவு அழுத்தத்துல உயிர் வாழ முடியும்னா, வேற கிரகங்கள்ல கூட உயிர் இருக்குமா? || Life on Other Worlds? || list:2
| இது இன்னும் ஒரு கேள்வி தான். பதில் யாருக்கும் தெரியாது. || Still a Question || 
| (gap)
| Third, நம்ம குப்பை எங்க போய் சேருதுன்னு தெரிஞ்சுக்க. || Where Our Waste Goes || list:3
| (gap)
| [Known and unknown | notebook with two columns beside a lamp]
| கடைசியா, எது உண்மை, எது இன்னும் தெரியாது? || Known and Unknown || big
| (gap)
| Number 1. இது தான் நமக்கு தெரிஞ்ச மிக ஆழமான இடம். இது நிரூபிக்கப்பட்டது. || Deepest Known Place: Proven || list:1
| (gap)
| Number 2. அங்க உயிர் இருக்கு. இதுவும் நிரூபிக்கப்பட்டது. || Life Exists There: Proven || list:2
| (gap)
| Number 3. பெரிய கடல் அரக்கன், Megalodon அங்க ஒளிஞ்சிருக்கா? அதுக்கு எந்த ஆதாரமும் இல்ல. || Hidden Megalodon? No Evidence || list:3
| (gap)
| Number 4. இன்னும் எத்தனை உயிர்கள் அங்க இருக்கு? அது தான் யாருக்கும் தெரியாது. || How Many Species? Unknown || list:4
| (gap)
| [Ending | small light fading into black water]
| நிலாவை நாம telescope-ல பார்க்கிறோம். ஆனா நம்ம பூமியோட அடியை, இன்னும் முழுசா பார்க்கல. || We Still Have not Seen it All || big
| நீங்களா இருந்தா, window-ல விரிசல் விழுந்த பிறகும் கீழ போயிருப்பீங்களா? Comment-ல சொல்லுங்க. || Would You Go On? || big
| அடுத்த video-ல, ஒரு கப்பல். சாப்பாடு இருக்கு, சரக்கு இருக்கு. ஆனா உள்ள ஒருத்தர் கூட இல்ல! || Next: Mary Celeste || big
| Zero Light Tamil channel-ஐ subscribe பண்ணுங்க. அடுத்த பயணத்துல சந்திப்போம். || Subscribe || big

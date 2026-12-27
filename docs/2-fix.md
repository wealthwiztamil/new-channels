# 2. பிரச்சனை வந்தா, புதுசா மாத்தணும்னா

## முதல்ல இதை பாருங்க

1. Telegram-ல "Jeeva Channel Alert" bot: என்ன நின்னுச்சு, ஏன், என்ன செய்யணும்னு வரும்.
2. App-ல **Alerts**: அதே விவரம்.
3. ரெண்டுலயும் எதுவும் இல்லனா: [GitHub Actions](https://github.com/wealthwiztamil/new-channels/actions). சிவப்பு குறி இருக்கிறது தான் நின்னது. அதை தொட்டு, சிவப்பு வரியை copy பண்ணுங்க.
4. கீழ இருக்கிற "நின்னுட்டா" prompt-ஓட சேர்த்து Claude அல்லது ChatGPT-க்கு அனுப்புங்க.

**Telegram-லயே எதுவும் வரலனா:** bot-ஐ திறந்து `/status` அனுப்புங்க. அஞ்சு நிமிஷத்துல பதில் இல்லனா [Telegram orders](https://github.com/wealthwiztamil/new-channels/actions/workflows/bot.yml) பாருங்க.

## என்ன வந்தா என்ன பண்றது

| என்ன வருது | காரணம் | என்ன பண்ணணும் |
| --- | --- | --- |
| YouTube key நின்னுடுச்சு / `invalid_grant` | சாவி முடிஞ்சது | [OAuth Playground](https://developers.google.com/oauthplayground)-ல அந்த சேனலுக்கு புது refresh token, அதே Secret பேர்ல **Update** |
| Video வரல: voice இன்னும் ஆகல | Kaggle கூட்டம் | 2 மணி நேரம் காத்திருங்க, தானா தொடரும் |
| `Maximum batch GPU session count of 2` | ஒரே நேரத்துல 2 GPU job | எதுவும் வேண்டாம், அடுத்த தடவை ஓடும் |
| `voice store cannot be read` | read-old-repo key முடிஞ்சது | [GitHub tokens](https://github.com/settings/personal-access-tokens) → read-old-repo → Regenerate → `OLD_REPO_READ_TOKEN` Update |
| Reel போகல / Buffer key | Instagram connection பிரிஞ்சது | [Buffer](https://publish.buffer.com/channels) → Reconnect. புது key எடுத்தா பழையது நின்னுடும் |
| Video private-லயே இருக்கு | Google audit | [Audit form](https://support.google.com/youtube/contact/yt_api_form?hl=en) |
| Thumbnail போகல | Phone verify ஆகல | [youtube.com/verify](https://www.youtube.com/verify) |
| `lexicon lacks` | புது English வார்த்தை, குரலுக்கு தெரியல | AI-க்கு சொல்லுங்க: `tools/lexicon.txt`-ல சேர்க்க |
| App எண்கள் பழசு | அடுத்த update 30 நிமிஷத்துல | 2 மணி நேரத்துக்கு மேல ஆனா [App and alerts](https://github.com/wealthwiztamil/new-channels/actions/workflows/dash.yml) பாருங்க |
| Kaggle / GitHub "Run failed" mail | பல நேரம் ஒரு நிமிஷ தடங்கல் | Telegram alert வராத வரைக்கும் எதுவும் வேண்டாம் |

**எல்லா key-உம் ஒரே தடவை check பண்ண:** [Check keys](https://github.com/wealthwiztamil/new-channels/actions/workflows/check.yml) → **Run workflow**. எது works, எது missing-னு வரும். Key வெளிய தெரியாது.

## கடைசி தேதி இருக்கிற keys

| Key | எப்போ பாக்கணும் |
| --- | --- |
| read-old-repo | நீங்க வச்ச தேதிக்கு ஒரு வாரம் முன்னாடி |
| Buffer key | [Buffer API](https://publish.buffer.com/settings/api) page-ல தேதி பாருங்க |
| Claude plan | சுமார் ஜனவரி 10. முடிஞ்சாலும் voice, editing, posting ஓடும். புது script மட்டும் நிக்கும் |

## Telegram-ல இருந்து உத்தரவு

| அனுப்புறது | என்ன நடக்கும் |
| --- | --- |
| `/start` | Menu |
| `/status` | எல்லா சேனல் நிலைமை |
| `/stock` | எத்தனை நாளைக்கு video, script இருக்கு |
| `/alerts` | இப்போ இருக்கிற பிரச்சனை |
| `/settings` | நேரம், நிறுத்தினது |
| `pause nattu` / `resume nattu` | அந்த சேனலை நிறுத்த / ஆரம்பிக்க |
| Video கீழ **OK** | அடுத்த நேரத்துல post |
| Video கீழ **திரும்ப பண்ணு** + காரணம் | Post ஆகாது. Claude அடுத்த தடவை சரி பண்ணும் |
| Voice message | நீங்க பேசுறதை எழுத்தா மாத்தி எடுத்துக்கும் |

உதாரணம்: menu → நேரம் மாத்து → Nattu Boltu → Full video → `5:30 PM`. அடுத்த post-ல இருந்து அந்த நேரம்.

## புதுசா ஒண்ணு மாத்த: copy-paste

நின்னுட்டா:

```
Repo: https://github.com/wealthwiztamil/new-channels. Read HANDOVER.md, PLAN.md and state/work.json first.
This stopped: <Telegram alert அல்லது சிவப்பு வரி, key இல்லாம>.
Find the reason, tell me in simple Tamil, fix it, run ONE test, tell me the result.
Never reset or revoke a key. Do not touch the private repo's main branch.
```

புது script கொடுக்க:

```
Repo: https://github.com/wealthwiztamil/new-channels. Read PLAN.md and scripts/<folder>/001.txt.
My script for <channel>: <இங்க உங்க script>.
Put it into our format as the next free number. Check every fact with an official source. Run tools/lint.py, tools/sums.py, tools/spoken.py and tools/speak.py.
Show me what you changed. Then put its number in state/auto.json so the voice starts tonight.
```

எழுத்து, நிறம், படம் மாத்த:

```
Repo: https://github.com/wealthwiztamil/new-channels, branch engine. Read RULES.md and README first.
Change only this: <என்ன மாத்தணும்>. Channel: <பேர்>.
Show me 3 still pictures before making a video. After my OK, use it in every new video of that channel.
```

என் சொந்த image / logo சேர்க்க:

```
I attach an image. Channel: <பேர்>. Use it for: <எந்த video, எந்த வரி>.
Save it in art/<folder>/ of the public repo only if I made it myself. Show me one still picture first.
```

## வேற Claude account அல்லது வேற AI-ல தொடர

1. App → Files → **Handover** file-ஐ download பண்ணுங்க.
2. புது chat-ல upload பண்ணி, இதை அனுப்புங்க:

```
இந்த document-ஐ முழுசா படி. இது என் YouTube சேனல்களோட முழு விவரம்.
Repo: https://github.com/wealthwiztamil/new-channels. HANDOVER.md, PLAN.md, state/work.json, state/notes.json படி. எதையும் மாத்தாத.
இப்போ என்ன ஓடுது, என்ன முடிஞ்சது, அடுத்த 3 வேலை என்னனு எளிய Tamil-ல சொல்லு. நான் OK சொன்ன பிறகு ஆரம்பி.
```

3. அந்த account-ல GitHub connect பண்ண கேட்கும். **wealthwiztamil** account-ஐ கொடுங்க.
4. Key எதுவும் திரும்ப எடுக்க வேண்டாம். எல்லாம் GitHub-லயே இருக்கு.

## வேற YouTube / GitHub / Kaggle account-க்கு மாத்தணும்னா

| எது மாறுது | என்ன பண்ணணும் |
| --- | --- |
| YouTube சேனல் | புது சேனலுக்கு refresh token எடுத்து, அதே Secret-ஐ Update. `plan/channels.json`-ல சேனல் ID மாத்த AI-க்கு சொல்லுங்க |
| Buffer | புது key-ஐ `BUFFER_API_KEY`-ல Update |
| Kaggle | Phone verify, புது token, குரல் model, sample ரெண்டையும் புது dataset-ஆ போடணும் |
| GitHub | Repo → Settings → Transfer. Secrets கூட வராது, எல்லாம் திரும்ப போடணும். அதனால முடிஞ்சா மாத்தாதீங்க |

## Skill file, analytics

App → Files → **Skill file**. Claude-ல skill-ஆ சேர்த்தா, "என் channel status சொல்லு"னு மட்டும் சொன்னா போதும், அது repo-ஐ தானா படிக்கும். ChatGPT-க்கு Handover file-ஐ கொடுங்க.

எண்களை ஆராய:

```
Repo: https://github.com/wealthwiztamil/new-channels. Read state/history.json and docs/4-report.md.
For each channel, YouTube and Instagram apart: top 5, worst 5, what the top ones share (topic, first words of the title, length, posting time).
Give me 5 new titles per channel from that, and one thing to stop. Say it openly where the numbers are too few.
```

ஒரே ஒரு file-ல automation ஆரம்பிக்க (புது ஆளுக்கு):

```
Read the attached handover and skill. Set up the same system for me, one step at a time, in simple Tamil.
My channel: <பேர்>. Topic: <topic>. Never ask for a key in chat; tell me which GitHub Secret to put it in. Wait for "done" after each step.
```

## எப்பவும் மறக்கக்கூடாதது

1. Key, password-ஐ எந்த chat-லயும், screenshot-லயும் காட்டாதீங்க.
2. BotFather-ல **Revoke** தொடாதீங்க.
3. பழைய Buffer-ல (Marketing Tips) புது key எடுக்காதீங்க.
4. Google Cloud-ல client delete, app access delete பண்ணாதீங்க. **In production**-ஐ Testing-க்கு மாத்தாதீங்க.
5. `tamil-shorts` repo-ஐ public ஆக்காதீங்க. உங்க குரல் அங்க இருக்கு.
6. ரெண்டாவது Kaggle account உருவாக்காதீங்க, ரெண்டுமே போயிடலாம்.
7. Ungal Nanban Tamilan-ல monetization review முடியுற வரைக்கும் எதையும் delete, பெரிய மாற்றம் பண்ணாதீங்க.
8. ஒரே மாதிரி video வரிசையா போட்டா YouTube காசு கொடுக்காது. ஒவ்வொண்ணும் வேற மாதிரி இருக்கணும்.
9. Finance video: tips கிடையாது, கல்விக்காக மட்டும்.

## 24/7 ஓட server வேணுமா?

**வேண்டாம்.** இப்பவே GitHub, Kaggle server-ல தான் 24 மணி நேரமும் ஓடுது. உங்க laptop, phone off-ல இருந்தாலும் நடக்கும்.

| | நம்ம automation-க்கு சரியா? |
| --- | --- |
| GitHub + Kaggle (இப்போ) | சரி. Free, குரலுக்கு GPU இருக்கு |
| InstaBox free server | சரி இல்ல. சும்மா இருந்தா 30 நிமிஷத்துல நிக்கும், 8 மணி நேரம் தான் அதிகபட்சம் |
| Hostinger VPS (மாசம் சுமார் ₹599, 2 வருஷத்துக்கு மொத்தமா) | இதுக்கு தேவையில்ல. GPU இல்லாததால குரல் மெதுவா ஆகும். Galaxy website, CRM, n8n, customer app-க்கு நல்லது |

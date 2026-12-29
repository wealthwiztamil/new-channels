# 1. எல்லாம் எப்படி பண்ணினோம்: Step by Step

இந்த document-ல password, key எதுவும் இல்ல. பேர், link, காரணம் மட்டும் தான். அதனால இதை எந்த AI-க்கும் கொடுக்கலாம்.

## ஒரே பார்வையில

Script எழுதுறோம் → Kaggle உங்க குரல்ல பேசுது → GitHub video உருவாக்குது → YouTube-ல Private-ஆ நேரத்தோட போகுது → அந்த நேரத்துல தானா Public → YouTube, Instagram-ல post ஆகுது → App-ல எண்கள் வருது.

எல்லாமே free account-கள்ல ஓடுது. Laptop on-ல இருக்க வேண்டாம்.

## நம்ம சேனல்கள்

| சேனல் | Folder | Key பேர் | Instagram |
| --- | --- | --- | --- |
| [Money Mastery Tamil](https://www.youtube.com/@MoneyMasteryTamil) | fintech | `YT_REFRESH_MONEY` | @moneymasterytamil (பழைய Buffer) |
| Galaxy Tech Corner | gtc | `YT_REFRESH_GTC` | @galaxytechcorner |
| Wallet & Wall Street | wallet | `YT_REFRESH_WALLET` | இல்ல |
| வழித்தோன்றல் | vazhi | `YT_REFRESH_VAZHI` | @vazhithondral |
| Nattu Boltu | nattu | `YT_REFRESH_NATTU` | @nattubolt |
| Zero Light Tamil | kalam | `YT_REFRESH_KALAM` | @zerolighttamil (பழைய Buffer) |
| Marketing Tips Tamil | தனி private repo | அங்கயே இருக்கு | @marketingtipstamil (பழைய Buffer) |
| Ungal Nanban Tamilan | எண்கள் மட்டும் | `YT_REFRESH_NANBAN` | இல்ல |

## எந்த account, எதுக்கு, எவ்வளவு தாங்கும்

| Account | எதுக்கு | அளவு |
| --- | --- | --- |
| [Gmail / YouTube](https://www.youtube.com/channel_switcher) | சேனல் | ஒரு phone number-ல வருஷத்துக்கு 2 சேனல் verify |
| [Google Cloud](https://console.cloud.google.com/apis/credentials) | Upload அனுமதி, எண்கள் | ஒரு project-ல ஒரு நாளைக்கு 100 upload. எல்லா சேனலுக்கும் ஒரே project |
| [GitHub](https://github.com/wealthwiztamil) | Script, editing, நேரம் | Public repo: limit இல்ல. Private: மாசம் 2,000 நிமிஷம் |
| [Kaggle](https://www.kaggle.com/settings) | குரல் | வாரம் சுமார் 30 மணி நேரம் GPU. ஒரே நேரத்துல 2 GPU job. ஒருத்தருக்கு ஒரே account |
| [Hugging Face](https://huggingface.co/settings/tokens) | குரல் model (IndicF5) | ஒரே ஒரு தடவை copy |
| [Buffer](https://publish.buffer.com/channels) | Instagram post, Reel எண்கள் | Free-ல 3 Instagram, ஒரே ஒரு key |
| [Telegram](https://t.me/BotFather) | Video, alert, உத்தரவு | எல்லா சேனலுக்கும் 2 bot |
| [Pixabay](https://pixabay.com/api/docs/) | இலவச footage | Free |
| NASA, NOAA | Space, கடல் footage | Key வேண்டாம் |

**ரெண்டு repo ஏன்?** உங்க குரல் sample யாருக்கும் கிடைக்கக் கூடாது, அதனால அது private `tamil-shorts`-ல. மத்த எல்லாம் public `new-channels`-ல, அங்க நிமிஷ கணக்கு இல்ல.

## எல்லா key-உம்: எங்க எடுத்தோம், எங்க போட்டோம், எதுக்கு

எல்லாம் போட்ட இடம்: [GitHub Secrets](https://github.com/wealthwiztamil/new-channels/settings/secrets/actions). புதுசு சேர்க்க: [New secret](https://github.com/wealthwiztamil/new-channels/settings/secrets/actions/new).

| Name | எங்க எடுத்தது | எதுக்கு | இல்லனா என்ன நிக்கும் |
| --- | --- | --- | --- |
| `YT_CLIENT_ID`, `YT_CLIENT_SECRET` | [Google Cloud Clients](https://console.cloud.google.com/auth/clients) | இந்த app உங்களோடதுனு Google-க்கு காட்ட | எல்லா YouTube upload |
| `YT_REFRESH_…` (சேனலுக்கு ஒண்ணு) | [OAuth Playground](https://developers.google.com/oauthplayground) | அந்த சேனல்ல upload பண்ண | அந்த சேனல் மட்டும் |
| `YT_API_KEY` | [Google Cloud Credentials](https://console.cloud.google.com/apis/credentials) | Subscribers, views, likes, comments | எண்கள் மட்டும் |
| `OLD_REPO_READ_TOKEN` | [GitHub tokens](https://github.com/settings/personal-access-tokens), பேர் read-old-repo | Private repo-ல இருந்து குரல் எடுக்க, voice ஆரம்பிக்க | புது video எதுவும் வராது |
| `BUFFER_API_KEY` | [Buffer API](https://publish.buffer.com/settings/api) | Reel post, Reel எண்கள் | 3 Instagram |
| `ALERT_BOT_TOKEN` | @BotFather, "Jeeva Channel Alert" | Status, alert, உத்தரவு | Alert வராது |
| `TELEGRAM_BOT_TOKEN` | @BotFather, "Marketing Tips Tamil" | ரெடியான video | Video, alert bot-ல வரும் |
| `TELEGRAM_CHAT_ID` | @userinfobot | Message உங்களுக்கு மட்டும் வர | Telegram எல்லாம் |
| `PIXABAY_API_KEY` | [Pixabay](https://pixabay.com/api/docs/) | Footage | Pixabay footage மட்டும் |
| `DASH_PASSWORD` | நீங்களே வச்ச password | App-ஐ பூட்ட | App மாறாது |

Private repo-ல தனியா இருக்கிறது: `KAGGLE_API_TOKEN`, `HF_TOKEN`, பழைய Buffer key, Marketing Tips-ஓட YouTube, Telegram key.

## Authentication எதுக்கு? எளிமையா

- **Client ID, secret:** வீட்டு முகவரி மாதிரி. "இந்த app Jeeva-வோடது".
- **Refresh token:** வீட்டு சாவி. அது ஒரு சேனலுக்கு மட்டும் திறக்கும். YouTube-ஓட password இல்லாமலே upload பண்ண முடியும்.
- **Scope:** சாவியால எந்த அறையை திறக்கலாம். நம்ம எடுத்தது upload மட்டும், அதனால இதால video-ஐ delete பண்ண முடியாது.
- **In production:** Testing-ல விட்டா சாவி 7 நாள்ல நின்னுடும்.
- **Secrets:** சாவி வைக்கிற பெட்டி. போட்டதுக்கு அப்புறம் யாராலயும் பார்க்க முடியாது.

## ஒரு video உருவாகுற வழி

1. **Script:** `scripts/<folder>/001.txt`. ஒரு வரி = `பேசுறது || screen-ல வர்றது || படம்`.
2. **Voice:** Kaggle, IndicF5 model, உங்க 10 நொடி sample. ஒவ்வொரு வரியும் தனி file.
3. **Editing:** GitHub-ல engine (branch `engine`) படம் வரைஞ்சு, குரல், இசை, sound சேர்க்கும்.
4. **Ready:** முடிஞ்ச video உடனே YouTube-ல Private-ஆ, நேரத்தோட இருக்கும். Money Mastery முழு video மட்டும் நீங்க Public பண்ணணும்.
5. **Post:** YouTube-ல நேரம் குறிச்சு upload. Reel, Buffer வழியா.

| எது | Format |
| --- | --- |
| Full video | 1920 x 1080, 30 fps, MP4 (H.264, AAC) |
| Short, Reel | 1080 x 1920, 30 fps, 60 முதல் 75 நொடி, 100 MB-க்குள்ள |
| Voice | WAV, 24 kHz, ஒரு வரிக்கு ஒரு file |
| Footage | MP4, முடிஞ்சா 1920 அகலம். எடுத்த இடம், பேர் `credits.json`-ல |
| Thumbnail | JPG |

## உங்க குரல்

Sample இருக்கிற இடம் (உங்க GitHub login இருந்தா மட்டும் திறக்கும்): [என் voice file](https://github.com/wealthwiztamil/tamil-shorts/blob/new-channels-voice/assets/presenter/reference_24k.wav)

புது voice app, புது version வந்தா இதே file-ஐ download பண்ணி அங்க கொடுங்க. **இதை யாருக்கும் அனுப்பாதீங்க**, இதை வச்சு உங்க குரல்ல பேச வைக்க முடியும்.

## Copy-paste: footage, படம், குரல்

Footage தேட:

```
Repo: https://github.com/wealthwiztamil/new-channels. Read PLAN.md.
Use tools/footage.py to find free footage for scripts/<folder>/<number>.txt from NASA, NOAA and Pixabay.
Pick clips that show exactly what the sentence says. No logos, no recognisable people.
Give me a list: line, clip name, source link, licence. Do not put anything in the video before I say OK.
```

படம் / scene உருவாக்க:

```
Make one 16:9 realistic 3D scene for this sentence: "<வரி>".
Male cartoon figure only, doing a real action (pointing with a stick, filling a form, using a calculator).
Few Tamil words on screen, finance and technical words in English. No real brand logo, no real person.
Show me a still picture first.
```

புது குரல் version:

```
I have a 10 second sample of my own voice and its exact text. Make this script in my voice.
One WAV file per sentence, 24 kHz, natural everyday Tamil: say பாக்கலாம், not பார்க்கலாம்.
Compare it with the sample and list the sentences that sound rushed or wrong.
```

# முழு setup guide: புது ஆளுக்கும், புது சேனலுக்கும்

இது முதல்ல கொடுத்த guide. ஒவ்வொரு step-லயும் link, எங்க என்ன paste பண்ணணும்னு இருக்கு.

## Step 1: Email மற்றும் YouTube சேனல்

✅ **முதல்ல பாருங்க:** வலது மேல photo-வை click பண்ணி, சரியான Gmail-ல இருக்கீங்களானு பாருங்க. வேற ID வந்தா Incognito window-ல திறங்க.

1. [புது Gmail](https://accounts.google.com/signup) create பண்ணுங்க. சேனல் பேரோட பொருந்துற ID நல்லது.
2. [2-Step Verification](https://myaccount.google.com/security)-ஐ on பண்ணுங்க.
3. [Channel list](https://www.youtube.com/channel_switcher) → **Create a channel** → பேர், handle.
4. மேல photo-வை click பண்ணி, புது சேனல் select ஆகியிருக்கானு பாருங்க.
5. [Phone verify](https://www.youtube.com/verify) → number → OTP. 15 நிமிஷத்துக்கு மேல video, custom thumbnail, live-க்கு இது வேணும்.
6. [YouTube Studio](https://studio.youtube.com) → Settings → Channel → Feature eligibility → **Intermediate features: Enabled**-னு இருக்கணும்.

சேனல் பேரை பின்னாடி மாத்தலாம், 14 நாளைக்குள்ள 2 தடவை மட்டும். எந்த சேனல் எந்த mail, எந்த number-னு ஒரு note-ல எழுதிக்கோங்க.

## Step 2: GitHub

✅ **முதல்ல பாருங்க:** [github.com](https://github.com) → வலது மேல photo → அங்க வர்ற username உங்களோடது தானா?

ரெண்டு repo வேணும்:

| Repo | என்ன இருக்கும் | மாச limit |
| --- | --- | --- |
| **Private** (உதாரணம் `my-voice`) | உங்க குரல் sample, voice job | 2,000 நிமிஷம் |
| **Public** (உதாரணம் `my-channels`) | Scripts, editing, upload, schedule | Limit இல்ல |

1. [GitHub signup](https://github.com/signup), email verify, [2FA](https://github.com/settings/security) on.
2. [Private repo create](https://github.com/new?name=my-voice&visibility=private) → **Add README: On** → **Create repository**.
3. [Public repo create](https://github.com/new?name=my-channels&visibility=public) → **Add README: On** → **Create repository**.
4. Public repo-ல **Actions** tab திறந்து, on ஆகியிருக்கானு பாருங்க.

⚠️ குரல் sample-ஐ public repo-ல போடாதீங்க. யார் வேணும்னாலும் உங்க குரலை clone பண்ணிடலாம்.

**Private repo-வை எப்படி திறக்கிறது?** உங்க account-ல login பண்ணி [Your repositories](https://github.com?tab=repositories) → பேர் பக்கத்துல **Private**-னு இருக்கும் → click. Login பண்ணாதவங்களுக்கு 404 தான் வரும். இன்னொருத்தருக்கு காட்ட: repo → Settings → Collaborators → Add people.

**Secret எங்க சேர்க்கிறது?** Repo → **Settings → Secrets and variables → Actions → New repository secret** → Name, Secret → **Add secret**. ஒரு தடவை சேர்த்தா யாராலயும் திரும்ப பார்க்க முடியாது, மாத்த மட்டும் தான் முடியும்.

## Step 3: Google Cloud, Client ID மற்றும் secret

இது ஒரே ஒரு தடவை. எல்லா சேனலுக்கும் இதே Client ID, secret தான்.

✅ **முதல்ல பாருங்க:** [Google Cloud](https://console.cloud.google.com) → வலது மேல photo → உங்க Gmail தானா? மேல இடது பக்கம் சரியான **project** select ஆகியிருக்கா?

1. [புது project](https://console.cloud.google.com/projectcreate) → பேர் → **Create** → அதை select பண்ணுங்க.
2. [YouTube Data API v3](https://console.cloud.google.com/apis/library/youtube.googleapis.com) → **Enable**.
3. [Google Auth Platform](https://console.cloud.google.com/auth/overview) → **Get started** → app பேர், email → Audience: **External** → Create.
4. [Audience](https://console.cloud.google.com/auth/audience) → **Publish app** → status **In production**-னு மாறணும்.
5. [Clients](https://console.cloud.google.com/auth/clients) → **Create client** → **Web application** → பேர்.
6. **Authorized redirect URIs → Add URI** → இதை paste பண்ணுங்க:

```
https://developers.google.com/oauthplayground
```

7. **Create** → வர்ற box-ல **Download JSON**. Client ID, Client secret ரெண்டும் அதுல இருக்கும்.
8. Public repo Secrets-ல சேருங்க: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`.

⚠️ Step 4-ஐ விட்டுட்டா (Testing-லயே இருந்தா) token 7 நாள்ல நின்னுடும்.

⚠️ புது project-ல இருந்து போடுற video, private-ல lock ஆகலாம். முதல்ல ஒரு test video போட்டு பாருங்க. Lock ஆனா [YouTube API audit form](https://support.google.com/youtube/contact/yt_api_form?hl=en) அனுப்பணும்.

## Step 4: OAuth Playground, refresh token

ஒவ்வொரு சேனலுக்கும் தனியா ஒரு refresh token. மாறுறது இது மட்டும் தான்.

1. [OAuth Playground](https://developers.google.com/oauthplayground) திறங்க.
2. **வலது மேல ⚙️ (gear)** → **Use your own OAuth credentials** tick → Client ID, Client secret paste → **Close**.
3. **இடது பக்கம் கீழ** “Input your own scopes” box-ல இதை paste பண்ணி **Authorize APIs**:

```
https://www.googleapis.com/auth/youtube.upload
```

4. சேனலோட Gmail → list வந்தா **சரியான சேனல்** select.
5. “Google hasn’t verified this app” வந்தா: **Advanced → Go to … → Continue / Allow**. இது உங்க சொந்த app, அதனால தான் வருது.
6. **Exchange authorization code for tokens** click.
7. **Refresh token** box-ல இருக்கிறதை copy பண்ணுங்க. அது `1//`-னு ஆரம்பிக்கும். Access token வேண்டாம்.
8. Public repo Secrets-ல சேனல் பேரோட சேருங்க, உதாரணம் `YT_REFRESH_CHANNEL1`.

✅ **சரி பாருங்க:** அடுத்த சேனலுக்கு Step 1-ல இருந்து புதுசா ஆரம்பிங்க. ஒரே token-ஐ ரெண்டு பேர்ல போட்டா, ரெண்டு சேனல் video-வும் ஒரே சேனலுக்கு போயிடும்.

## Step 5: Kaggle மற்றும் voice

உங்க குரல்ல பேசுற வேலை Kaggle-ஓட free GPU-ல நடக்குது. Voice model பேரு **IndicF5**, அது Hugging Face-ல இருக்கு.

**Hugging Face, Kaggle எப்படி சேருது?**

- **Hugging Face:** குரல் உருவாக்குற model (IndicF5) இங்க இருக்கு. இது உங்க குரலைக் கண்டுபிடிக்கிறது இல்ல; எழுத்தைப் பேச்சா மாத்துது.
- **உங்க sample:** 8-12 நொடி பதிவு. யாரோட குரல்ல பேசணும்னு model-க்கு இது காட்டுது.
- **Kaggle:** model, sample, script மூணும் இங்க சேருது. GPU அதை ஓட்டி audio file தருது.
- **இணைப்பு:** `HF_TOKEN` மூலமா model ஒரு தடவை Kaggle-ல private dataset-ஆ copy ஆகும். அப்புறம் Kaggle அந்த copy-ஐ எடுத்துக்கும்.

✅ **முதல்ல பாருங்க:** [Kaggle](https://www.kaggle.com) → வலது மேல photo → உங்க username தானா?

1. [Kaggle account](https://www.kaggle.com/account/login) → Gmail-ல register.
2. [Settings](https://www.kaggle.com/settings) → **Phone verification**. இது இல்லாம GPU கிடைக்காது. ஒருத்தருக்கு ஒரே account தான்.
3. அதே Settings page → **API** → token create → copy → GitHub Secrets-ல `KAGGLE_API_TOKEN`.
4. [Hugging Face account](https://huggingface.co/join) → [IndicF5 page](https://huggingface.co/ai4bharat/IndicF5) → terms accept.
5. [Access Tokens](https://huggingface.co/settings/tokens) → **Create new token** → type **Read** → GitHub Secrets-ல `HF_TOKEN`.
6. குரல் sample: 8-12 seconds, fan, TV, music சத்தம் இல்லாம, சாதாரணமா பேசுங்க. பேசினதை அப்படியே எழுதியும் வைங்க. ரெண்டையும் **private repo**-ல போடுங்க.

**GPU கணக்கு:** ஒரு 10 நிமிஷ video-ஓட குரலுக்கு சுமார் 20-25 நிமிஷம் ஆகுது. வாரம் 30 மணி நேரத்துல, தினமும் ஒரு 10 நிமிஷ video போடுற சேனல் 6-8 வரை முடியும். கொஞ்சம் மிச்சம் வைக்க 5-6-ல நிறுத்துங்க.

⚠️ Voice முடிஞ்சுதான்னு நிமிஷத்துக்கு ஒரு தடவை check பண்ண வைக்காதீங்க, GitHub நிமிஷம் வீணாகும். ஒரு தடவை start, 2 மணி நேரம் கழிச்சு ஒரு தடவை check.

⚠️ உங்க சொந்த குரலை மட்டும் clone பண்ணுங்க.

## Step 6: Instagram மற்றும் Buffer

Facebook page தேவையில்ல. Laptop-ல Incognito window-ல பண்ணுங்க.

1. Instagram app-ல account create. பழைய account-ஓட link பண்ண கேட்டா **Skip**, தனி email போடுங்க.
2. Settings → **Account type and tools** → **Switch to professional account** → Creator (company-ன்னா Business). Account **Public**-ஆ இருக்கணும்.
3. [Buffer](https://buffer.com) → Free account → mail-ல வர்ற link-ஐ click பண்ணி verify.
4. [Instagram](https://www.instagram.com)-ல அந்த account-ல login.
5. ✅ **பாருங்க:** Instagram-ல மேல தெரியுற பேர், சேர்க்க வேண்டிய account தானா?
6. [Buffer Channels](https://publish.buffer.com/channels) → **Connect New Channel → Instagram** → Professional கீழ **Connect to Instagram** → **Allow**.
7. Instagram-ல logout, அடுத்த account-ல login, திரும்ப 5-6. Free-ல 3 account வரை.
8. [Buffer API](https://publish.buffer.com/settings/api) → **Personal Access → + New Key** → உடனே copy. ஒரே ஒரு தடவை தான் காட்டும்.
9. GitHub Secrets-ல `BUFFER_API_KEY`.

⚠️ Free-ல ஒரே ஒரு key. புது key எடுத்தா பழையது உடனே நின்னுடும், அதை use பண்ற எல்லாம் நிக்கும்.

ஒரே நாள்ல நிறைய Instagram account create பண்ணாதீங்க. புது account-ஐ 3-4 நாள் சாதாரணமா use பண்ணிட்டு automatic ஆரம்பிங்க.

## Step 7: Telegram notification

Video post ஆனாலும், error வந்தாலும், தினசரி கணக்கும் phone-ல வரும்.

**Bot create**

1. Telegram-ல [@BotFather](https://t.me/BotFather) → **Start** → இதை அனுப்புங்க:

```
/newbot
```

2. Bot பேர் கொடுங்க, அப்புறம் username (கடைசில `bot` வரணும்).
3. வர்ற **token**-ஐ copy → GitHub Secrets-ல `TELEGRAM_BOT_TOKEN`.
4. உங்க புது bot-ஐ திறந்து **Start** press பண்ணி, `hi` அனுப்புங்க. இது இல்லனா bot-ஆல உங்களுக்கு message அனுப்ப முடியாது.

**உங்க Chat ID**

5. [@userinfobot](https://t.me/userinfobot) → **Start** → வர்ற **Id** number → GitHub Secrets-ல `TELEGRAM_CHAT_ID`.

**Bot ஏற்கனவே இருந்தா:** @BotFather → `/mybots` → bot → **API Token**. **Revoke** press பண்ணாதீங்க, பழைய automation நின்னுடும்.

**Test:** கீழ இருக்கிற link-ல `TOKEN`, `CHATID` ரெண்டையும் மாத்தி உங்க browser-ல மட்டும் திறங்க. Telegram-ல message வந்தா சரி.

```
https://api.telegram.org/botTOKEN/sendMessage?chat_id=CHATID&text=Test
```

**புதுசா ஒரு notification வேணும்னா** AI-க்கு இந்த prompt கொடுங்க:

```
My GitHub repo is <repo link>. Read HANDOVER.md first.
Add a Telegram notification: <what happened, e.g. a video failed to upload>.
Send it at <time, or "immediately">, in simple Tamil.
Use the secrets TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID. Never print them.
Send one test message and tell me when it is done.
```

## Step 8: Secrets list மற்றும் final check

Secrets GitHub-ல ஒரு தடவை போட்டா திரும்ப பார்க்க முடியாது. அதனால எது எங்க கிடைக்கும்னு இந்த table-ஐ வெச்சுக்கோங்க.

| Name | எங்க இருந்து | திரும்ப எடுக்க முடியுமா |
| --- | --- | --- |
| `YT_CLIENT_ID` | [Google Cloud Clients](https://console.cloud.google.com/auth/clients) | முடியும் |
| `YT_CLIENT_SECRET` | Download பண்ண JSON file | Client-ல புது secret சேர்க்கலாம் |
| `YT_REFRESH_<சேனல்>` | [OAuth Playground](https://developers.google.com/oauthplayground) | முடியும், Step 4 திரும்ப |
| `KAGGLE_API_TOKEN` | [Kaggle Settings](https://www.kaggle.com/settings) | புது token எடுக்கலாம் |
| `HF_TOKEN` | [Hugging Face Tokens](https://huggingface.co/settings/tokens) | புது token எடுக்கலாம் |
| `BUFFER_API_KEY` | [Buffer API](https://publish.buffer.com/settings/api) | முடியாது, புதுசு எடுத்தா பழசு நிக்கும் |
| `TELEGRAM_BOT_TOKEN` | @BotFather | முடியும் |
| `TELEGRAM_CHAT_ID` | @userinfobot | முடியும் |

**எது எந்த account-ல link ஆகியிருக்கு? இப்படி பாருங்க**

Link-ஐ திறந்து, மேல வலது பக்கம் உங்க photo-வைத் தொட்டா email தெரியும்.

| எது | எங்க பாக்கணும் | என்ன தெரியணும் |
| --- | --- | --- |
| YouTube சேனல் | [Channel list](https://www.youtube.com/channel_switcher) | அந்த Gmail-ல இருக்கிற எல்லா சேனல் பேரும் |
| Key எடுத்த Gmail | [Google connections](https://myaccount.google.com/connections) | உங்க Google Cloud app பேர் |
| Google Cloud project | [Clients page](https://console.cloud.google.com/auth/clients) | நீங்க உருவாக்கின client பேர் |
| Instagram | [Buffer Channels](https://publish.buffer.com/channels) | Connect ஆன Instagram பேர்கள் |
| GitHub login | [GitHub Emails](https://github.com/settings/emails) | Primary email |
| Kaggle login | [Kaggle Settings](https://www.kaggle.com/settings) | Email |
| Hugging Face login | [HF Account](https://huggingface.co/settings/account) | Email |

⚠️ Google connections page-ல app access-ஐ delete பண்ணாதீங்க. பண்ணினா அந்த Gmail-ஓட சேனல் key நின்னுடும்.

**முதல்ல சேனல், அப்புறம் key:** key எடுக்கிறதுக்கு முன்னாடி Channel list-ல சரியான சேனல் பேர் இருக்கான்னு பாருங்க. சேனல் இல்லாத Gmail-ல எடுத்த key-ல upload ஆகாது (`youtubeSignupRequired`). அதே Gmail-ல சேனல் உருவாக்கினா, பழைய key-யே வேலை செய்யும்.

**Password manager-ல குறிச்சு வைக்க வேண்டியது**

- ஒவ்வொரு சேனலோட Gmail, phone number, Instagram mail
- GitHub, Kaggle, Buffer, Hugging Face username, எந்த mail-ல login
- 2-Step Verification backup codes
- Client JSON file, Buffer key
- குரல் sample-ஓட ஒரு copy

**எப்பவும் பண்ணக்கூடாதது**

- Google Cloud client-ஐ delete பண்றது, token-ஐ revoke பண்றது
- Audience-ஐ திரும்ப Testing-க்கு மாத்துறது
- குரல் sample இருக்கிற repo-வை public பண்றது

**YouTube audit**

OAuth app-ஐ **In production**-ல வெச்சு, முதல் video-வை private-ஆ போட்டு பார்த்து, அப்புறம் public ஆகுதானு பாருங்க. Public ஆகாம lock ஆனா மட்டும் [audit form](https://support.google.com/youtube/contact/yt_api_form?hl=en) அனுப்புங்க. அதுல உண்மையை எழுதுங்க: சொந்த video-வை சொந்த சேனலுக்கு மட்டும் upload பண்ற private tool. குரல் AI-ல உருவானதால upload-ல **Altered content: Yes** இருக்கணும்.

**Final check**

- [ ] எல்லா secret பேரும் GitHub Secrets page-ல தெரியுது
- [ ] OAuth Audience: In production
- [ ] ஒவ்வொரு சேனலும் phone verified
- [ ] Buffer-ல சரியான Instagram account பேர்கள்
- [ ] Telegram test message வந்தது
- [ ] ஒவ்வொரு சேனலுக்கும் ஒரு private test video, **சரியான சேனல்ல** வந்தது
- [ ] Test video-ஓட title, description, குரல் சரி

## Copy-paste prompts

Claude, ChatGPT ரெண்டுக்கும் ஒரே prompt வேலை செய்யும். GitHub-ஐ connect பண்ண முடியலனா, repo-வை zip-ஆ download பண்ணி (repo → **Code → Download ZIP**) chat-ல attach பண்ணுங்க.

**1. புதுசா ஆரம்பிக்க**

```
I want a fully automated YouTube channel. Explain everything in simple Tamil, one step at a time.
Channel name: <name>. Topic: <topic>. Language: <language>. Video length: <minutes>. Posting time: <time IST>.
Use only free tools: GitHub Actions, Kaggle GPU, IndicF5 voice, YouTube Data API, Buffer, Telegram.
For each step give me: the exact link, what to click, what to copy, where to paste it, and how to check that it is right.
Before every login ask me to check that I am in my own account.
Never ask for a password, key or token in this chat; tell me to put it in GitHub Secrets.
Wait for my "done" before the next step.
```

**2. வேற account-ல இருந்து தொடர**

```
This is my running automation: <repo link or attached zip>.
Read HANDOVER.md, PLAN.md and state/work.json first. Do not change anything yet.
Then tell me in simple Tamil: what is running, what is finished, what is waiting, and the next 3 jobs.
After I say OK, continue with the first job. Keep the rules in PLAN.md.
```

**3. புது சேனல் சேர்க்க**

```
Read HANDOVER.md in <repo link>. Add a new channel.
Name: <name>. Topic: <topic>. Long video: <minutes>, <days>, <time IST>. Shorts: <yes/no>. Instagram: <yes/no>.
First check whether the weekly Kaggle hours are enough and show me the sum.
Then write 3 sample scripts and one sample video. Post nothing until I say OK.
```

**4. Script எழுத**

```
Read PLAN.md and one finished script in scripts/<channel>/. Write the next <number> scripts in the same format.
Hook first, welcome within 30 seconds, spoken <Tanglish / pure Tamil / English>.
Check every fact and number with a source, then run tools/lint.py and fix what it reports.
```

**5. ஏதாவது நின்னுட்டா**

```
My automation stopped. Repo: <repo link>. Error message: <paste it here, without any key>.
Find the reason from the GitHub Actions log. Explain it in simple Tamil, fix it, run one test and tell me the result.
Do not reset or revoke any token.
```

## அடிக்கடி வர்ற பிரச்சனை

| என்ன வருது | என்ன பண்ணணும் |
| --- | --- |
| `redirect_uri_mismatch` | Step 3-ல redirect URI சரியா இருக்கா, கடைசில `/` இல்லையானு பாருங்க |
| `invalid_grant` | Refresh token முடிஞ்சது. In production-ஆ பார்த்து, Step 4 திரும்ப |
| `invalid_client` | Client ID, secret மாறி இருக்கு |
| Video private-லயே இருக்கு | YouTube audit, Step 8 |
| தப்பான சேனல்ல video | Refresh token தப்பான பேர்ல இருக்கு, Step 4 திரும்ப |
| Buffer-ல அதே account திரும்ப வருது | Instagram-ல logout பண்ணி சரியான account-ல login |
| Telegram `chat not found` | Bot-ல Start press பண்ணல |
| Kaggle queued | GPU-ல கூட்டம், 2 மணி நேரம் கழிச்சு பாருங்க |

## Webinar video-க்கு screenshots

இந்த 12 screen-ஐ எடுங்க. Email, key, token தெரியுற இடத்தை மறைச்சிடுங்க.

1. YouTube Create a channel
2. YouTube phone verify
3. GitHub New repository
4. GitHub New secret (value இல்லாம)
5. Google Cloud: YouTube Data API Enable
6. Audience: In production
7. Create client, redirect URI
8. OAuth Playground ⚙️
9. OAuth Playground scope box, Authorize APIs
10. Kaggle Settings: phone verification, API
11. Buffer: Connect to Instagram
12. Telegram BotFather

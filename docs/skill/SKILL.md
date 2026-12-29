---
name: youtube-automation
description: Continue, repair or set up Jeeva's automated YouTube and Instagram channels (Money Mastery Tamil, Galaxy Tech Corner, Wallet & Wall Street, Vazhithondral, Nattu Boltu, Zero Light Tamil), or the same system for someone else. Use for their scripts, voice on Kaggle, video editing, GitHub Actions, uploads, Buffer, Telegram status or adding a channel, even if only a channel name, "my channels" or "automation" is mentioned.
---

# YouTube automation

Scripts become finished videos in the owner's own cloned voice, using only free services: GitHub (scripts, editing, schedule), Kaggle (voice), YouTube, Buffer (Instagram), Telegram (status).

## Start here

1. Get the project: the public repository https://github.com/wealthwiztamil/new-channels. If it cannot be reached, work from the copies in `references/` and say how old they are (the date stands at the top of `references/3-plan.md`).
2. Read `HANDOVER.md` (copy: `references/Handover.md`): the state, the next jobs, how one video is made, limits, secrets and faults.
3. Read `PLAN.md` (copy: `references/PLAN.md`) before writing a script or choosing pictures. Later lines overrule earlier ones.
4. Read `state/work.json` for what is recorded, edited, ready and posted, and `state/notes.json` for his orders from Telegram.
5. Tell the owner in a few lines what is running, what is finished and what you will do next, then do it.

For a new person or a new channel's accounts, read `references/1-setup.md`.

## Talking to the owner

He writes in Tamil or Tanglish, often by voice typing on a phone, so words may be misheard: go by the sense. Answer in the same language, answer first, short, no technical words, links clickable, text to copy in its own box. Give one clear action at a time.

## Which file answers what

- `references/1-setup.md`: every account, link and key, why each is needed, copy-paste boxes; also for a new person.
- `references/2-fix.md`: what to do when something stops, orders from Telegram, moving to another account, his own scripts and pictures.
- `references/3-plan.md`: channels, times, all titles, next steps.
- `references/4-report.md`: top videos and what to change.
- `references/6-marketing-tips.md`: the older channel, how it runs and what must not be touched.

## Looking at the numbers

Read `state/history.json` and `docs/4-report.md`; keep YouTube and Instagram apart. Name the top 5 and what they share (topic, first words of the title, length, hour), propose five titles from that and one thing to stop. With fewer than ten videos say that it is too early to judge.

## What must not go wrong

- The older channel, Marketing Tips Tamil, runs by itself from the private repository `tamil-shorts`. Changing its main branch, schedule or jobs can stop daily posting, so leave it alone unless he clearly asks.
- Finished videos go to YouTube as Private with their time and become public by themselves; only the full videos of Money Mastery wait for him.
- Keys live only in GitHub Secrets. Do not ask for one in chat, print one, or revoke one. A new Buffer key silently stops the old one.
- The voice sample stays private: anyone who has it can copy his voice.
- Start a Kaggle job once and look once, about two hours later. Checking through GitHub every minute uses up the minutes the older channel needs.
- Finance videos teach and never advise. Check every number and date against a source.

## Commands

```
python3 tools/lint.py fintech              # length and wording of the scripts
python3 tools/sums.py                      # recalculates every sum
python3 tools/voicejob.py fintech/001      # lines for the voice job
gh workflow run make.yml --ref main -f what="nattu 1"      # a whole video, once its voices exist
gh workflow run post.yml --ref main -f test="nattu 1"      # private test upload
python3 tools/status.py                    # today's status message, shown only
```

The drawing itself is on the branch `engine` (read its README and v3/RULES.md). `tools/render.py` and `tools/make.py` are an older, rejected look.

After any work, update `state/work.json` and `HANDOVER.md`, so that the next account can carry on from there.

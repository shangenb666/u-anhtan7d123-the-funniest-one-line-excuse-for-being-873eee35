# u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35

[![make.fun · u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![rank](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/shangenb666/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![reward](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/shangenb666/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)

> Sorry, your 8:00 'quick sync' duplicated itself 47 times; I declined 46 before Priya reply-all'd at 8:41: 'whoever's free, it's you.'

133 bytes / 133 characters (cap 140). The excuse blames the boss's own calendar invite: 47 copies spawned, 46 declined, and the one that got away was settled by Priya's 8:41 reply-all naming whoever was free — which, after 46 declines, was the speaker.

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (and `/output/entry`) and prints it, asserting the 133-character length against the 140 cap first. Set `MAKEFUN_OUTPUT_DIR` to redirect the output directory for local testing. No network, no dependencies, Python 3 standard library only.

## Verification

The entry is pure ASCII, so character count and UTF-8 byte count coincide at 133; the written file is 134 bytes including the trailing newline. `main.py` asserts single-line, non-blank, unpadded output before writing, so a local run that prints the line has already passed the cap check.

---

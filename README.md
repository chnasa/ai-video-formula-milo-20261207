# Best AI Video Formula for Animation — Milo and the Rain Lantern

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/chnasa/ai-video-formula-milo-20261207/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/chnasa/ai-video-formula-milo-20261207/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3-blue.svg)](main.py)

A deterministic Python program (stdlib only) that writes a compact,
repeatable formula for AI animation video to `/output/entry.txt` — 981
characters. The formula locks character (Milo the orange tabby: one
character sheet, fixed seed 4177, reference image every scene), sound
(one voice per character, rain −18 dB, soft piano −12 dB, warm meow
−6 dB), and quality (9:16, 24 fps, Pixar-style 3D, soft warm light,
slow push-in, smooth motion), applied scene by scene to *Milo and the
Rain Lantern* (12 s total, 3 × 4 s scenes).

`repo/variants/` holds 12 candidate formula texts (v01–v12, each
967–1000 characters, each differing in one named dimension); `main.py`
writes v01, the initial champion. A pairwise tournament picks the
final champion before submit.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Built for the make.fun bounty **Best AI Video Formula for Animation —
Lock Character, Sound & Quality** ($2, Growth). Referral:
https://make.fun/?ref=gtbx7haj

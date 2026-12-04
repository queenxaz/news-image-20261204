# THE WORLD TODAY — Friday 4 December 2026

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/queenxaz/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/queenxaz/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-image newspaper front page summing up the world's news of Friday
4 December 2026 — 26 stories, all first reported that day (up to about
08:30 UTC), across 5 regions and 8 fields.

## What is on the page

- Three lead stories with small drawn illustrations: the Abby Choi
  murder verdicts and life sentences in Hong Kong; Edmundo Gonzalez
  returning to Caracas after 27 months in exile; Asian shares whipsawing
  while bitcoin falls to about $52,000, its lowest in two years.
- Twelve more illustrated stories, numbered 4–15, from the Nikkei open
  to the US jobs report due at 13:30 UTC.
- An 11-item ALSO ON list of further stories from the day.
- A UTC timeline strip with only verified times, a dotted world map
  with 15 numbered pins, and a day-in-numbers strip.
- A DATE CHECK box that says plainly what is in this edition, what was
  left out because it was first reported on 3 December, and what had not
  happened yet at the cutoff.
- Region and field counts, a HOW SURE legend (CONFIRMED / REPORTED /
  OFFICIAL / FORECAST), and a sources footer.

The count is honest on purpose: only 26 stories could be verified as
first reported on 4 December UTC by the ~08:30 UTC cutoff, so the paper
says 26 instead of padding itself with older news.

## How to run it

```sh
python3 main.py
```

This writes `entry.png` (1024×1024) into `$MAKEFUN_OUTPUT_DIR`, or into
`./output` when that variable is not set. The drawing is fully
deterministic — no network, no clock, no randomness — so running it twice
produces identical bytes. It needs only Pillow and the DejaVu fonts.

## Licence

MIT — see `LICENSE`.

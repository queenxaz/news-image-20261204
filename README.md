[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/queenxaz/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/queenxaz/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# THE WORLD TODAY — Friday 4 December 2026

**26 stories · 5 regions · 8 fields · date-checked.**

The whole world's news of Friday 4 December 2026, on one page. Abby
Choi's killers are jailed for life, Edmundo Gonzalez comes home after
27 months in exile, and Asian shares whipsaw as AI doubts return. Every
story here happened — or was first reported — on 4 December 2026
somewhere on Earth, up to ~08:30 UTC, the first hours of the day only.
The DATE CHECK panel shows the work: the big 3 December stories are
listed as left out on purpose, and the later-today ones as not yet.

## Inside the page

- **Three leads** — the Abby Choi guilty verdicts (life sentences;
  the judge: "not just murder, it is slaughter"), Gonzalez landing in
  Caracas to crowds chanting "elections now", and Asian shares
  reversing gains with bitcoin at a two-year low.
- **Twelve more illustrated stories**, each with a flat glyph, a region
  tag, a confidence tag (CONFIRMED / REPORTED / OFFICIAL / FORECAST)
  and its source.
- **THE DAY IN UTC** — seven timed beats, from the 00:57 Nikkei open
  to the 13:30 US jobs report.
- **A dotted world map** with 15 numbered pins, one per illustrated
  story.
- **DATE CHECK** — TODAY (4 Dec, up to ~08:30 UTC) / LEFT OUT (3 Dec,
  named) / NOT YET (later today and after, named).
- **ALSO ON** — 11 further one-line stories, bringing the total to 26.
- **BY REGION, BY FIELD, THE DAY IN NUMBERS** — the counts, the fields,
  and the eight numbers that define the day.
- **HOW SURE legend and sources** — nineteen outlets, plus original
  drawings.

## Running it

`main.py` draws the page with Pillow (`render.py`) and writes
`/output/entry.png`. The drawing is fully deterministic — no network,
no clock, no randomness — so two runs produce identical bytes. If the
sandbox has no Pillow or fonts, `main.py` copies the shipped `entry.jpg`
instead; it is a byte-identical render of the same page.

```
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

## Licence

MIT — see `LICENSE`.

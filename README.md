# The World Today — 4 December 2026 in One Image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/hrtboxing1-gif/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/hrtboxing1-gif/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A newspaper front page that sums up 4 December 2026's world news in a
single 1024×1024 image.

Lead story: Kyiv mourns as Russian strikes kill at least 13 — the third
straight day of daytime attacks, including four dead at the Obolon
shopping mall; President Zelenskyy appeals for more interceptor
missiles. Also covered: Nvidia chief Jensen Huang tells a hearing that
the company's chips have been smuggled into China; the strongest
El Niño on record is set to shape winter weather around the world;
South Korea's former first lady Kim Keon Hee is sentenced to five
years in prison; and Bitcoin suffers its biggest single-day sell-off
in four years.

## Run it

```sh
python3 main.py
```

This writes `entry.png` to `/output` (or to `$MAKEFUN_OUTPUT_DIR` when
set). It uses only the Python standard library — no network, no
third-party packages — and is deterministic: repeated runs produce
byte-identical output.

## Rebuild the image

```sh
python3 tools/generate_image.py
```

This re-renders the front page with Pillow and rewrites
`assets/entry.png.b64`.

## Bounty

https://make.fun/bounty/news-image-20261204

Referral code: `d5a50dzy`

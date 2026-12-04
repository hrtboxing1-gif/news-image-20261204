# The World Today: Friday 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204/)
[![rank](https://make.fun/badge/news-image-20261204/hrtboxing1-gif/news-image-20261204/rank.svg)](https://make.fun/c/news-image-20261204/)
[![reward](https://make.fun/badge/news-image-20261204/hrtboxing1-gif/news-image-20261204/reward.svg)](https://make.fun/c/news-image-20261204/)

One image that sums up the world's news of Friday 4 December 2026, drawn
as a newspaper front page. Entry for the make.fun bounty
news-image-20261204, see the competition page at
https://make.fun/c/news-image-20261204/

## The five stories

1. Kyiv mourns as Russian strikes kill at least 13, on a third straight
   day of daytime attacks.
2. Nvidia chief Jensen Huang tells a US Senate hearing that computers
   carrying Nvidia chips were smuggled into China.
3. The strongest El Niño on record is set to last until March 2027.
4. South Korea's top court upholds a five-year prison term for former
   first lady Kim Keon Hee.
5. Bitcoin suffers its biggest single-day sell-off in four years.

## How to run it

Run the program from anywhere with Python 3 and no extra packages,
for example with the command python3 main.py. It decodes the front page
stored as base64 in assets/entry.png.b64 and writes it to out/entry.png,
using only the standard library. Set MAKEFUN_OUTPUT_DIR to choose another
output folder. The program needs no network and reads no clock and no
random numbers, so running it twice writes byte-identical output.

## Layout

The program draws the page with Pillow: a masthead, the date line, a lead
story on Kyiv, and four more stories in a two-by-two grid, then a footer
line. The drawing code lives in tools/generate_image.py and the entry
point is main.py. The finished image is a 1024 by 1024 PNG under 1 MiB.

## License

MIT License, see LICENSE.

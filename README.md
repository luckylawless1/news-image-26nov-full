[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/luckylawless1/news-image-26nov-full/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/luckylawless1/news-image-26nov-full/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# The World Today — Thursday 26 November 2026

A make.fun entry for `news-image-20261126`: the whole of Thursday
26 November 2026's world news summed up in one 1024x1024 image.
This is a complete-day edition: it covers the full UTC day, from the
Houthi claim on the Ras Tanura refinery and Brent settling at $96.57,
through the US tariff proposals on 14 partners, the UK migration
figures and the Kyiv mall strike, to the evening's Europa League,
the NFL Thanksgiving game and the postponed Macy's parade.

All 30 stories sit on one page in a broadcast news package system:
a lemon brand plate and gold date block in the masthead, four lead
tiles with code-drawn pictograms and a single BRENT $96.57 stamp,
then numbered rundown rows under WORLD, MARKETS & BUSINESS, SPORT
and CULTURE & MORE tabs, closed by a paper strap with the day line.
Every headline keeps to the plain reported claim, with attributions
preserved.

The poster is rendered entirely by `main.py`, a stdlib-only Python
program: a hand-built condensed bitmap font, its own pixel buffer
and drawing primitives, and a PNG encoder written from scratch with
`zlib` and `struct` — no Pillow, no network, no clock, no
randomness, so two runs produce byte-identical bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `out/entry.png` (1024x1024, well under 1 MiB). Without
the environment variable it defaults to `/output/entry.png`. A copy
of the generated poster is saved in this repo as `poster.png`. See
`DESIGN.md` for the design summary. MIT licensed — see `LICENSE`.

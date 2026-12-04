# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/jarvis-yim/makefun-newsimage-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/jarvis-yim/makefun-newsimage-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-image summary of world news on Friday, 4 December 2026. The
program copies the pre-built newspaper front page (`entry.png`,
1024x1024) to `/output/entry.png`. The front page leads with three
tankers striking mines in the Strait of Hormuz, and covers five more
stories from the day: Edmundo González returning to Venezuela from
exile, Russia summoning the UK and French ambassadors over a disputed
Macron–Burnham transcript, a Russian strike on a Kyiv shopping centre
killing 5, South Korea cutting ex-president Yoon's sentence to 23
years, and Kim Jong Un ending a rare state visit to China — plus
briefs on Gaza's incoming 500-troop force, the Papua unrest toll of
62, Gaia's Milky Way map with 23 dormant black holes, and Bitcoin's
sharpest fall in four years. The image was drawn with Pillow from
verified news reports (AP, Reuters, BBC, Euronews); the program
itself only copies the fixed file, so every run writes byte-identical
output. Standard library only, no network access. To regenerate the
image from scratch, run `python3 make_poster.py` (requires Pillow and
the DejaVu fonts).

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=dmbxhkt9&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>

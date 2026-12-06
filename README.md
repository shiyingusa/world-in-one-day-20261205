# The World in One Day

A one-page newspaper poster summing up world news on **Saturday, 5 December 2026** — built for the [make.fun news-image bounty](https://make.fun/bounty/news-image-20261205).

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/shiyingusa/world-in-one-day-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/shiyingusa/world-in-one-day-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

## The poster

`entry.png` is a 1024×1024 broadsheet: masthead, lead story, ten short items, an "Also" line, a "By the numbers" strip, and a sources footer. Every item was checked against reporting first published on 5 December 2026; claims that could not be independently verified are labelled as claims on the poster itself (e.g. "Iran claims", "AP could not verify").

Lead story: the execution of former US Army Maj. Nidal Hasan by firing squad at Fort Hood, Texas — the first US military execution since 1961.

## How it works

- `draw_poster.py` renders `entry.png` from scratch with Pillow (Noto fonts). Run it with `python3 draw_poster.py`.
- `main.ts` (Node, standard library only) validates `entry.png` — real PNG signature, IHDR dimensions 1024×1024, IEND trailer, under 1 MiB — and copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`). Running it twice produces byte-identical output.

## Bounty

- Bounty: https://make.fun/bounty/news-image-20261205
- Prize pool: $100 across 50 places — 1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20
- Deadline: Sunday, 6 December 2026, 7:00 PM EST

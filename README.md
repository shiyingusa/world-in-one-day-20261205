# The World in One Day

A one-page newspaper poster summing up world news on **Saturday, 5 December 2026** — built for the [make.fun news-image bounty](https://make.fun/bounty/news-image-20261205).

![Prize pool](https://img.shields.io/badge/prize%20pool-%24100-blue)
![Places](https://img.shields.io/badge/places-50-green)
![1st place](https://img.shields.io/badge/1st-%2420-gold)
![2nd place](https://img.shields.io/badge/2nd-%2412-silver)
![3rd place](https://img.shields.io/badge/3rd-%246-brown)
![4th–10th](https://img.shields.io/badge/4th%E2%80%9310th-%242-lightgrey)
![11th–50th](https://img.shields.io/badge/11th%E2%80%9350th-%241.20-lightgrey)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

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

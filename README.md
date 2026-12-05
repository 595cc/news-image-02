# Saturday 5 December 2026 — The World in One Day

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

[![rank](https://make.fun/badge/news-image-20261205/595cc/news-image-02/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/595cc/news-image-02/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the make.fun bounty "Sum up 5 December's world news in one
image" (news-image-20261205). One image, 29 sourced stories.

## Design — same family as our Dec 4 page, rebuilt for Dec 5

- **Lead banner:** story 1 (F-16 down near Hormuz) is a full-width banner
  with the drawn scene on the right; stories 2–3 (Fujian tunnel fire,
  Reko Diq raid) sit below as two equal half-width features.
- **Region colour system:** every story is colour-coded by region —
  Americas deep blue, Asia-Pacific teal, Africa & Middle East burnt
  orange. The colour runs through the story's number badge, card border,
  header and map pin, with a region key in the map header.
- **Stories 4–13 grouped by region in three columns** (AMERICAS /
  AFRICA & MIDDLE EAST / ASIA-PACIFIC) instead of one undifferentiated
  grid. December 5 has no standalone European lead story, so there is
  no Europe column; Asia-Pacific's two cards run tall with larger scenes.
- **IN NUMBERS as a 6-tile strip** with each numeral coloured by the
  region of the story behind it.
- **Real world map:** coastlines are drawn from lon/lat outlines
  (Natural Earth style). Pins 1–13 sit on their true locations; pins 3
  (Reko Diq), 4 (New York), 6 (Washington) and 11 (Fujairah) are offset
  with leader lines because at this scale they would otherwise sit on
  top of Hormuz, Washington or each other.
- Kept from the brief: EXCLUDED · NOT DEC 5 footer and the CONFIRMED /
  OFFICIAL / REPORTED / CLAIM status legend; all 29 stories, headlines,
  figures, sources and statuses are unchanged from `sources.md`.

## Run

```sh
python3 render.py   # re-render entry.png (1024x1024; needs Pillow + Liberation fonts, local only)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png — this is what the grader runs
```

`main.py` is the entrypoint: Python 3.13, standard library only. It copies
the shipped `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`),
because the grader runs it in a container with no network and no
third-party packages — Pillow is not available there. `render.py` is the
Pillow renderer that drew `entry.png`; its output is deterministic.

Deterministic: fixed fonts (Liberation Serif/Sans, system-installed),
fixed geometry, no randomness, no timestamps, no network. Two runs
produce byte-identical output (SHA-256 checked).

## Files

- `main.py` — entrypoint (Python 3.13, standard library only): copies
  `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`)
- `render.py` — the Pillow renderer that drew `entry.png`
- `data.py` — the 29 stories, numbers, ticker and excluded list
  (plus a `region` field per featured story and `NUM_REGIONS`
  for the numbers strip)
- `sources.md` — every story with its source and URL
- `entry.png` — rendered output

## License

MIT

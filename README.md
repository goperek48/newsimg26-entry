# news-image-20261126 — The World in One Image

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/goperek48/newsimg26-entry/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/goperek48/newsimg26-entry/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A program that writes one 1024x1024 PNG summing up Thursday 26 November 2026
world news — a newspaper front page.

- `main.py` — the entrypoint (Python 3.13, standard library only, no network).
  It copies `entry.png` to `/output/entry.png` and verifies the copy: whole PNG
  (signature, IHDR and a terminating IEND chunk with valid CRCs), at most
  1 MiB, at most 1024x1024, byte-identical to the source. Fully deterministic:
  every run produces the exact same bytes.
- `entry.png` — the image (949,566 bytes, 1024x1024).

## The image

A front page headed **THURSDAY 26 NOVEMBER 2026**, built from three generated
news photographs with headlines and captions drawn in crisp type:

1. **Lead — Drone strikes kill 19 civilians in Sudan.** Blue Nile state hit
   as Sudan's war grinds on; families flee the smoking ruins of their town.
2. **Gaza — Airstrike kills senior Hamas official and his family.** Rescuers
   dig through the rubble in Gaza City as the ceasefire frays.
3. **Space — Pakistan's first astronaut reaches Tiangong.** Shenzhou-24
   carries the first foreign visitor to China's space station.

Footer, also today: the US tariff plan rattling markets, Russia hitting
Ukraine's energy sites, Colombia marking 10 years of peace, Bangladesh
raising garment wages 36%, a Cairo tanker fire killing 30, BepiColombo
reaching Mercury, and Venezuela revealing $237.5bn of public debt.

Stories verified against Reuters-cited news roundups of 26 November 2026.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see LICENSE.

# The World in One Day — 3 December 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261203)

Entry for the [make.fun bounty "Sum up 3 December's world news in one image"](https://make.fun/bounty/news-image-20261203).

`main.py` draws a 1024x1024 newspaper-front-page infographic summing up
Thursday 3 December 2026 world news — the Russian strikes on Ukraine as the
lead, plus the Epstein files bill, Nvidia's Senate hearing, the Nepal flood
toll, Canada's export-permit outage, Gemini 4 Live, Bitcoin's fall, and more
— using only Pillow and the bundled DejaVu fonts. No network, no randomness:
two runs write byte-identical PNGs.

Run it:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Output: `out/entry.png` (1024x1024 PNG, under 1 MiB).

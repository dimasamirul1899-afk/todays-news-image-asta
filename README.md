# The Daily Frame

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/dimasamirul1899-afk/todays-news-image-asta/rank.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/dimasamirul1899-afk/todays-news-image-asta/reward.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A code-drawn newspaper front page for Sunday 6 December 2026 (UTC).

![Newspaper](entry.png)

Run `node main.ts` with Node 22.18+ to write `/output/entry.png`.
`MAKEFUN_OUTPUT_DIR` overrides the destination. The runtime reads the committed
artwork relative to its module, requires no dependencies, browser, or network,
sets output permissions to 0644, and validates its signature, dimensions and size.

`newspaper.svg` is the complete vector source. `python3 build-art.py` regenerates
it. The scene and icons are symbolic illustrations, not documentary photographs.
The supplied brief is the source of all five stories; it did not identify the
original news outlets. No outlet attribution has been guessed. The date on each
story is the reporting date; the lead explicitly dates the execution to Saturday.

To regenerate the PNG at build time, use headless Chromium:

```sh
chromium --headless --no-sandbox --disable-gpu --hide-scrollbars \
  --window-size=1024,1024 --force-device-scale-factor=1 \
  --screenshot=entry.png "file://$(pwd)/newspaper.svg"
```

Chromium is used only to author the committed image, never by `main.ts`.

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/wj-ship-it/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/wj-ship-it/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

# The World Front Page — Saturday, 5 December 2026

An entry for the [make.fun bounty **news-image-20261205**](https://make.fun/bounty/news-image-20261205): sum up 5 December's world news in one image.

## What it is

A newspaper front page, drawn from scratch with Python + Pillow (`render.py`), that names the day it sums up — **Saturday, 5 December 2026** — and gives the day's six most consequential stories, each with a headline and a two-line summary:

1. **F-16 down near the Strait of Hormuz** — a U.S. F-16 crashed and the pilot was rescued; Iran said another U.S. F-16 shot it down by mistake.
2. **Fort Hood gunman executed by firing squad** — the U.S. military executed Nidal Hasan, the first such execution since 1961.
3. **Russian strikes hit Kyiv and the Dnipro dam** — Ukraine said at least 12 people were killed.
4. **Waltz named White House press secretary** — Trump named U.N. ambassador Mike Waltz; he takes office on 1 January.
5. **Tianwen-2 completes first asteroid sampling** — China's probe sampled near-Earth asteroid 2016 HO3; the samples return in 2027.
6. **AI models find weakness in internet crypto** — OpenAI and Anthropic said in a joint statement that their unreleased models found a weakness in the mathematics behind internet cryptography.

## How it runs

`main.py` (Python standard library only) copies the shipped `news-frontpage.png` to the output location as `entry.png`:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
python3 main.py                          # writes output.png beside main.py
```

To redraw the image from scratch:

```sh
python3 render.py   # writes news-frontpage.png (1024x1024, under 1 MiB)
```

The program runs with no network and writes identical bytes on every run.

## Sources

The six stories are the events of Saturday, 5 December 2026 as reported by the wire services that day. The image is original work, drawn with Pillow using the system DejaVu fonts; no photographs or third-party artwork are used.

## License

MIT — see [LICENSE](LICENSE).

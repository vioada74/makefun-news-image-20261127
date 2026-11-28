# makefun-news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/vioada74/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/vioada74/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Sum up 27 November's world news in one image: a program-drawn newspaper front page of the day's biggest stories — the U.S. disabling the blockade-runner Pacific Archer in the Gulf of Oman, the drone strike that killed two Italians in Kuwait, the Houthi hit on Saudi Aramco's Jazan refinery, the EU summit ending with no deal on the Ukraine loan, and the day's market closes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` draws the page with Pillow and writes `out/entry.png` (1024×1024, deterministic). Where Pillow is unavailable it falls back to the pre-rendered `entry.png` shipped in this repository, so both paths write the same bytes.

---

Entered on [make.fun](https://make.fun/?ref=87cbxtnr&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards

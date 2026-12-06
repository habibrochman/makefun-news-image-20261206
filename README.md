# makefun-news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/habibrochman/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/habibrochman/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Sums up the world's news of Sunday 6 December 2026 in one image: the siege at Reko Diq ends with 8 killed and more than 1,000 rescued; the U.S. carries out its first military execution in 65 years at Fort Hood; China tests a satellite-based missile intercept; Bitcoin falls below $42,000 for the first time in three years; Nvidia delays its 10-Q filing; TSMC breaks ground on a fifth Arizona fab; Trump threatens 300% tariffs; U.S. stocks move toward 23-hour trading; the U.S. probes a possible friendly-fire F-16 loss near Iran; a tunnel fire in China kills 26; the U.K. puts Russian deaths in Ukraine above 600,000; Gaza braces for a new storm; Ukraine hits a chemical plant in Tver; the CIA says no Iran peace deal is needed; riots in Papua New Guinea kill 62; and U.S. jobs fall by 6,000.

The page is drawn programmatically (crisp text, zero garble) around a flat editorial illustration of the Reko Diq desert mine at dusk.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` renders `entry.png` (1024×1024, under 1 MiB) with Pillow from the hero illustration and typed story text; where Pillow is unavailable it copies the shipped `entry.png` instead — the same bytes either way. Run it twice and the bytes are identical.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>

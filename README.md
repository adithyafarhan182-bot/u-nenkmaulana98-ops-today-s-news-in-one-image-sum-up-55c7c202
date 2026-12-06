# Today's News in One Image — Monday 7 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/adithyafarhan182-bot/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/adithyafarhan182-bot/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

Bounty: https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202

One newspaper front page (1024×1024 PNG) summing up the world news for
Monday 7 December 2026, built from reports filed 5–6 December 2026.
A clear lead story, then five smaller stories grouped in a grid; every
story names its source and date on the page, and each carries a small
vector illustration drawn in code (`make_front_page.py`, PIL) — no
photos of real people.

## Stories and sources

- **Lead — Hamas military chief killed in Gaza strike** (Reuters and NPR, 6 Dec 2026)
- **Mine attack kills 8; Barrick halts work**, Reko Diq, Pakistan (AP and CNN, 6 Dec 2026)
- **Iran: five tankers ablaze in the strait** of Hormuz, claim unverified (AP via TBS News, 6 Dec 2026)
- **Russian strikes kill 12; Kaniv dam hit**, Ukraine (Reuters, 5–6 Dec 2026)
- **Teen ban hits 1.5m accounts**, Australia (Reuters, 6 Dec 2026)
- **Background — Gaia maps two billion stars in 3D** (ESA and Nature, 2 Dec 2026, labelled background)

## Run

```sh
node main.ts
```

Writes `/output/entry.png` (and `./out/entry.png` locally) from the
committed `assets/front-page.png`, printing its size. No dependencies.
To redraw the page itself: `python3 make_front_page.py` (needs Pillow).

---

Built for make.fun — join via https://make.fun/?ref=mgwpv082

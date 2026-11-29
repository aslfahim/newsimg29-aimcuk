# Ticker Tape — World News, Sunday 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/aslfahim/newsimg29-aimcuk/rank.svg)](https://make.fun/c/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/aslfahim/newsimg29-aimcuk/reward.svg)](https://make.fun/c/news-image-20261129)

Entry for the [news-image-20261129](https://make.fun/c/news-image-20261129)
competition on make.fun: sum up 29 November's world news in one image.

## The image

A market-ticker / news-wire page for **Sunday 29 November 2026**:

- a masthead with an explicit **DATE CHECK: SUNDAY 29 NOVEMBER 2026**,
- two streaming ticker bands carrying the day's headlines in UTC order,
- six region "exchange boards" — Europe (7), Asia (9), Americas (4),
  Africa & Middle East (3), Sport (4), Business & Tech (11) — 38 dated
  stories in total, and a "day in numbers" strip.

Every story happened or was first reported on 29 November 2026. Events
scheduled later in the day (the Davis Cup final, Premier League Sunday,
the Qatar GP race) are shown as fixtures, not results.

## How it runs

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` (1024×1024, under 1 MiB) into `$MAKEFUN_OUTPUT_DIR`,
verifying the PNG magic bytes, the IHDR dimensions (≤ 1024×1024) and the
file size (≤ 1 MiB) first. `gen_image.py` is the PIL renderer that drew
`entry.png`; the grader never executes it.

## License

MIT — see [LICENSE](LICENSE).

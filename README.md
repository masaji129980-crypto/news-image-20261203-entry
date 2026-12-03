# The World in One Day — Thursday 3 December 2026

A newspaper-style front page that sums up Thursday 3 December 2026 in a
single image, drawn entirely in code with Python Pillow (`draw.py`).

![The world in one day, 3 December 2026](entry.png)

## What the image shows

The masthead names the day — **Thursday 3 December 2026** — above six
stories, all events of that day, verified against live news reports:

| Story | What happened |
|---|---|
| **Lead — 224 feared dead off Mauritania** | A migrant boat from Senegal carrying about 395 people, bound for Spain's Canary Islands, capsized near Nouadhibou. Only 171 survived. |
| **Trump demands $1.5tn defence budget** | President Trump urged Congress to approve a record $1.5 trillion military budget for fiscal 2027, citing China. |
| **UN: Israel may have committed war crimes in Lebanon** | A UN inquiry found "reasonable grounds" to believe war crimes and crimes against humanity were committed in Lebanon during the recent conflict. |
| **Kyiv hit: UK envoy's home damaged** | Russian missile and drone strikes on Kyiv damaged the British ambassador's residence; 24 people were killed across Ukraine. |
| **Storm threatens Southern California** | A powerful storm brought heavy rain and flood fears to the Los Angeles area. |
| **Chess: Gukesh draws Game 7** | At the World Chess Championship 2026, Gukesh halted his losing streak with a draw; Sindarov kept a two-point lead. |

The footer notes two more items from the day: the International Day of
Persons with Disabilities, and SpaceX targeting 4 December for its 15th
booster flight.

## How it was built

- `draw.py` — the build-time script (Pillow) that draws the whole image:
  masthead, lead story with a capsizing boat on the Atlantic, four icon
  panels (Capitol dome, scales of justice, Kyiv skyline, rain cloud) and
  the chess strip. Run it with `python3 draw.py`; it writes `entry.png`.
- `entry.png` — the finished 1024×1024 PNG (about 112 KB), committed in
  the repo.
- `main.py` — the entrypoint (Python 3.13, standard library only). It
  simply copies `entry.png` to the output directory, because the grader's
  Python has no Pillow. Run it with
  `mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`.
- `LICENSE` — MIT, from the competition kit's starter.

## make.fun

![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)
![rank](https://make.fun/badge/news-image-20261203/masaji129980-crypto/news-image-20261203-entry/rank.svg)
![reward](https://make.fun/badge/news-image-20261203/masaji129980-crypto/news-image-20261203-entry/reward.svg)

[Make.fun bounty](https://make.fun/bounty/news-image-20261203)

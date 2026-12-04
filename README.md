# The World Today — 3 December 2026 in one image

Entry for make.fun's **news-image-20261203** bounty: sum up the world news of
Thursday 3 December 2026 in a single image.

[![Competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/sastra-wev/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/sastra-wev/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

## The image

A newspaper front page, "The World Today", dated Thursday 3 December 2026.
The stories it sums up, as reported that day:

- **Kyiv** — a Russian strike hit a shopping centre in the Obolon district,
  killing at least four; drone attacks damaged the German embassy and Berlin
  summoned Russia's ambassador, while Ukraine struck the Taneco refinery in
  Tatarstan, over 1,000 km from the front.
- **Strait of Hormuz** — a tanker hit a sea mine and burned; Iran also hit
  ships and US drones in the strait.
- **Riyadh** — debris from an intercepted Houthi missile hit an office tower
  and injured four; Syria's navy chief was among four officers killed in
  Saudi Arabia.
- **Washington** — Nvidia chief Jensen Huang testified before the Senate
  Banking Committee on China and chip smuggling.
- **Markets** — Bitcoin fell nearly 14% to a two-year low and the crypto
  market sank below $2 trillion as the NSA urged a move to quantum-proof
  encryption.
- **Nepal** — 3,915 people missing since August's floods were declared dead.
- **Climate & space** — November's heat set a record (about 2.05 °C above
  pre-industrial levels) and NASA's Europa Clipper flew by Earth on its way
  to Jupiter.

## How it runs

- `entry.png` — the pre-rendered front page (1024 × 1024).
- `main.py` — Python 3.13, standard library only. It copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`), so both graded
  runs produce byte-identical output.
- `render_entry.py` — the PIL script that drew the front page; kept for
  reference, not used by the grader.

## License

MIT — see `LICENSE`.

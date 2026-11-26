# The World in One Day — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/sanzuyy/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/sanzuyy/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A single newspaper front page that packs Thursday 26 November 2026
into one picture (1024×1024 PNG). The entrypoint is `main.ts` — Node
22, standard library only — which places `entry.png` at
`/output/entry.png` for the judge. The picture is drawn from scratch
by `draw.py` with Pillow: no photographs, no downloaded assets, so
every word is crisp and reads exactly as written. To draw it again,
run `python3 draw.py`.

## The stories on the page

- **Front page — trade.** After an eight-month Section 301 inquiry
  into excess factory capacity, the Trump administration proposes fresh
  tariffs on 14 trading partners. China is looking at 20%, climbing to
  40% if negotiations fail; the EU 15–20% and Vietnam up to 35%.
  Comments close 5 January, hearings start 25 January. Sources:
  Reuters (via Kitco), Longbridge, EuropeSays.
- **Cairo.** On the ring road at Warraq a fuel tanker overturns and
  bursts into flames. At least 31 people are dead and around 21 hurt,
  according to Egypt's health ministry. Source: Reuters World News
  Summary.
- **Riyadh / Yemen.** The Houthis say they hit Saudi ports, the Ras
  Tanura refinery and Riyadh's financial district. Sanaa is shaken by
  blasts after air strikes near the airport, while the Saudi-led
  coalition intercepts a missile above Riyadh. Source: Reuters World
  News Summary.
- **Ukraine.** Ukrainian forces strike Savasleyka airbase in Nizhny
  Novgorod, damaging five aircraft — three MiG-31s and two Su-34s.
  Russia answers by hitting Ukraine's energy grid, leaving five
  regions without power. Source: Reuters World News Summary.
- **Gaza.** In Gaza City an Israeli strike kills Mohammed Abu al-Ouf,
  Hamas's internal security chief in northern Gaza, together with his
  wife and two children. Source: Reuters World News Summary.
- **Also that day:** Shenzhou-24 carries the first Pakistani into
  orbit aboard China's Tiangong station; the AI stock sell-off
  deepens and the Nasdaq edges toward a bear market; an RSF drone
  strike kills 19 civilians in Blue Nile, Sudan; Lebanon plans to
  open a second international airport next month.

## The day in numbers

31 people killed in the Cairo tanker fire · 14 economies facing U.S.
tariffs · 5 warplanes damaged at Savasleyka · 19 civilians killed in
the RSF drone strike.

## How to run it

```sh
python3 draw.py            # draws entry.png again
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

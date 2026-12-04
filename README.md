# makefun-news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/tehpuxul-tech/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/tehpuxul-tech/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Sum up Thursday 3 December 2026's world news in one 1024×1024 image: 39 dated
stories, each verified against a source dated 3 December 2026 by first report,
across regions and beats — Ukraine, the Strait of Hormuz, the Middle East,
US politics, India, markets, tech and sport.

## The image

- **Ukraine** — overnight Russian strikes kill at least 24 nationwide, 90+
  wounded; a missile hits a Kyiv shopping mall in Obolon, killing 4;
  Zaporizhzhia toll rises to 5; two cargo vessels struck off Odesa; Rubio
  warns the war risks spreading; Moscow claims 918 drones downed (marked
  CLAIM); Kyiv declares a day of mourning.
- **Hormuz / Gulf** — Iran vows to break the US blockade; the IRGC claims
  fresh tanker-mine strikes; Brent crude nears $95.50.
- **Middle East** — Houthi missile debris hits a tower in Riyadh, 4 hurt;
  Trump says he will not back an Israeli strike on Iran until Israel has a
  new government; a Gaza stabilisation-force pilot deal is signed; a
  5-year-old boy drowns as a winter storm floods Gaza; the UAE quits the
  Sudan peace Quad.
- **US** — Nvidia CEO Jensen Huang faces the Senate over chip diversion to
  China; the House passes the BAAJA energy bill and the Senate unanimously
  passes the Epstein Files Transparency Act II; Trump sounds out replacements
  for Pete Hegseth; Lutnick agrees to testify on Nvidia behind closed doors.
- **India** — the Lok Sabha passes the Delimitation and Women's Reservation
  Bills; an expert panel rejects the 100m Aravalli height criterion.
- **Markets** — Bitcoin sinks below $56,000 (−5%) on US cryptography fears,
  ETH $1,576; Salesforce falls ~10% while Snowflake jumps 8.5%; US employers
  announced 75,321 job cuts in November, the most since 2022; ADP jobs
  +76,000; the yen breaks 160 per dollar.
- **Tech / sport / world** — Meta explores renting Google's AI chips; OpenAI
  reverses its Cursor cutoff; hackers are suspected of stealing 740,000 card
  records with AI agent tools; Big Tech backs the post-quantum encryption
  push; Gukesh trails Sindarov 4.5–2.5; the India–New Zealand Test ends 0–0;
  Oxford's Word of the Year is "slopaganda".

Stories first reported on 30 November–2 December, and one unverified
Warren Buffett item, were dropped rather than re-dated.

## Files

- `entry.png` — the entry image, 1024×1024, under 1 MiB.
- `draw.py` — the renderer (Python 3 + Pillow, deterministic: run it twice,
  the bytes are identical).
- `main.ts` — the Node 22 entrypoint: validates `entry.png` against the gate
  limits, prints the 39-story manifest, and copies it to the output dir.
- `README.md` — this file.
- `LICENSE` — MIT.

## Run it

```sh
python3 draw.py            # renders entry.png
MAKEFUN_OUTPUT_DIR=out node main.ts   # validates + copies to out/entry.png
```

## Sources

Reuters, AP, BBC, Al Jazeera, Wall Street Journal, Challenger Gray &
Christmas, and other outlets' reporting dated 3 December 2026.

---

<sub>Entered on [make.fun](https://make.fun/?ref=3zpa4ve3&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>

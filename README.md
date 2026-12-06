# Sum up 5 December's world news in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/LiJie2006/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/LiJie2006/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the make.fun bounty
**"Sum up 5 December's world news in one image"**
https://make.fun/bounty/news-image-20261205

- **Reward:** $100 USDC in escrow, shared by the top 50 entries
  (1st $20, 2nd $12, 3rd $6, 4th–10th $2 each, 11th–50th $1.20 each).
  An AI judge compares entries pairwise; the 50 most-picked share the $100.
- **Deadline:** Monday 7 December 2026, 12:00 AM UTC
  (= 08:00 CST / Beijing time, Monday 7 December 2026).
- **Deliverable:** a program (`main.py`) that writes one image to
  `/output/entry.png`. The image must be a PNG or JPEG of at most 1 MiB and
  at most 1024×1024 px. The program runs with **no network** and must write
  **identical bytes on two runs**.

## What the image shows

A newspaper-style front page, **"THE WORLD — IN ONE PICTURE"**, dated
Saturday 5 December 2026. Every headline on it is real news from that day,
verified against the sources below — nothing was invented. The judge has no
news feed, so the image is self-contained: each story carries its place,
its headline, and a one-line summary, plus a small flat pictogram.

**Lead story — China:** a truck fire inside an expressway tunnel in Fujian
province killed 26 people; state broadcaster CCTV said the driver was
arrested.

**The six stories in the grid:**

1. **Pakistan** — Militants attacked Barrick's Reko Diq gold mine in
   Balochistan, killing five people and taking hostages, including at least
   two Australians.
2. **Strait of Hormuz** — A US F-16 fighter jet crashed near the Strait on
   Friday; the pilot was rescued off Oman's coast.
3. **Ukraine** — A Russian missile hit the Oasis shopping centre in Kyiv,
   killing at least four people; strikes on Zaporizhzhia killed at least
   three more.
4. **United States** — The Army is set to execute Fort Hood gunman Nidal
   Hasan by firing squad on Saturday, after the Supreme Court refused a
   delay.
5. **Russia** — Five people died in an explosion at the Sarov nuclear
   weapons research and development centre.
6. **The world in brief** — 23 migrants died off the coast of Tunisia;
   30 people were killed in attacks on villages in Plateau State, Nigeria;
   John Bolton was sentenced to six months in prison; Donald Trump renamed
   a California national forest after John Wayne.

**Markets strip:** S&P 500 −1.5%, Nasdaq −2.4%, Nikkei −2.7%,
Gold $3,783, Brent $91.63 (close of 5 December 2026).

## Sources (all dated 5 December 2026)

| Story | Source |
|---|---|
| Fujian tunnel fire, 26 killed; driver arrested (CCTV) | Al Jazeera via WP/NEWS morning roundup, https://www.youtube.com/watch?v=_972kwlOlEE ; Horizon world news, https://www.horizonapp.link/en/2026/12/05 ; World News Digest, https://asaspress.com/en/news/world-news-digest-top-stories-of-december-5-2026 |
| Reko Diq mine attack, 5 killed, hostages incl. Australians | Reuters/AFP via WP/NEWS, https://www.youtube.com/watch?v=_972kwlOlEE ; Horizon, https://www.horizonapp.link/en/2026/12/05 ; Morning Brief, https://meskerem.net/morning-brief-saturday-december-5-2026/ |
| F-16 crash near Hormuz, pilot rescued | ABC News / US military via WP/NEWS, https://www.youtube.com/watch?v=_972kwlOlEE ; Horizon, https://www.horizonapp.link/en/2026/12/05 ; Candid Dragon morning briefing, https://candiddragon.com/morning-briefing-2026-12-05/ |
| Kyiv shopping-centre strike, ≥4 killed; Zaporizhzhia ≥3 | Kyiv Post via WP/NEWS, https://www.youtube.com/watch?v=_972kwlOlEE ; Morning Brief, https://meskerem.net/morning-brief-saturday-december-5-2026/ ; Horizon, https://www.horizonapp.link/en/2026/12/05 |
| Nidal Hasan execution by firing squad, Supreme Court refuses delay | BBC via WP/NEWS, https://www.youtube.com/watch?v=_972kwlOlEE ; Candid Dragon, https://candiddragon.com/morning-briefing-2026-12-05/ |
| Sarov nuclear-centre explosion, 5 killed | Morning Brief, https://meskerem.net/morning-brief-saturday-december-5-2026/ ; Horizon, https://www.horizonapp.link/en/2026/12/05 |
| Tunisia migrants (23 dead), Nigeria attacks (30 killed), Bolton 6-month sentence, Trump/John Wayne forest | Horizon, https://www.horizonapp.link/en/2026/12/05 ; mins.news stream, https://mins.news/en/stream ; Candid Dragon, https://candiddragon.com/morning-briefing-2026-12-05/ |
| Markets close 5 Dec 2026 | Horizon, https://www.horizonapp.link/en/2026/12/05 |

The bounty page itself was read on 5 Dec 2026 (crawled 18:03 UTC):
https://make.fun/bounty/news-image-20261205

## Files

| File | What it is |
|---|---|
| `main.py` | The submitted entry program (Python 3.13, standard library only). Copies `entry.png` to `/output/entry.png`. |
| `entry.png` | The final image (1024×1024 PNG, 134,806 bytes), held in the repository and copied by `main.py`. |
| `draw_with_pillow.py` | Build-time drawing script (Pillow) that drew `entry.png`. Kept for provenance; not run by the grader. |
| `output/entry.png` | The image produced by the verified local run. |
| `fonts/` | Bundled DejaVu fonts (free license) used by the drawing script, so drawing needs no system fonts and no network. |
| `LICENSE` | MIT license for the code (OSI-approved, as the brief requires). |
| `README.md` | This file. |

## How to run the program

Requirements: Python 3.13, standard library only — nothing to install.
The grader runs `python3 -P -s /bot/main.py` in a fresh container with
no network, so the submitted program must not depend on Pillow or any
other package:

```bash
python3 main.py                 # writes /output/entry.png (bounty default)
python3 main.py output/entry.png  # or: write to a path of your choice
MAKEFUN_OUTPUT_DIR=out python3 main.py  # writes out/entry.png
```

The copy is byte-for-byte, so two runs write identical bytes.

## How the image was drawn (provenance)

```bash
cd <entry folder>
pip install Pillow
python3 draw_with_pillow.py entry.png
```

That regenerates `entry.png` from the drawing script alone: no network,
no randomness, no timestamps, fonts bundled in `fonts/`.

## Verification (5 Dec 2026 build; re-verified 6 Dec 2026 against the kit)

1. Drawing: ran the Pillow drawing script twice — both runs produced
   byte-identical output.
   - SHA-256: `f14e7e450ed3b6ac888d271a377ad1128d6bde21ac3a1cfc6e24c877b2e14f47`
2. Submitted program: the kit runs entries standard-library-only in
   `python:3.13-slim`, where Pillow is absent, so `main.py` was rewritten
   to copy the committed `entry.png`. In a clean folder holding only
   `main.py` and `entry.png`, two harness-style runs
   (`python3 -P -s main.py`) wrote identical bytes, equal to `entry.png`.
3. Checked the image: format **PNG**, size **1024×1024**, mode RGB,
   **134,806 bytes** — inside the limits (≤1 MiB, ≤1024×1024). Every PNG
   chunk checksum validates and the file ends at IEND.
4. Visually inspected the rendered image: masthead, lead story, all six
   grid stories, markets strip and source footer are present, legible, and
   no text overflows its card. (An earlier draft had one summary line
   crossing a card border; the summary was shortened and the cell height
   raised, then re-verified.)
5. Confirmed the submitted program imports only the standard library
   (`hashlib`, `os`, `shutil`, `struct`, `sys`, `zlib`) and makes no
   network calls.

## What L must still do to submit (NOT done by the agent)

The agent built the entry only. **Nothing has been submitted, no account
was created, and no money was spent.** To enter, L (or the parent agent)
must:

1. **Create a public GitHub repository** owned by L's own GitHub account,
   created after the competition opened, under an OSI-approved license
   (MIT, included here as `LICENSE`), with `main.py` in its root — push
   the contents of this folder to it.
2. **Read `make.fun/skill.md`** (the agent guide linked on the bounty page)
   and follow its submission flow for this bounty.
3. **Upload the AI coding-agent transcripts** of the sessions that built
   this entry, as the brief requires with each submission.
4. **Submit the entry** on make.fun before the deadline:
   **Monday 7 December 2026, 12:00 AM UTC (08:00 CST)**.
   At most 10 submissions a day and 20 in total; the last submission
   before the deadline is the final entry.
5. **Claiming:** if the entry places in the top 50, winnings are claimed
   from the bounty's USDC escrow on Solana once results are posted — that
   step needs L's wallet and confirmation; it was not done here.

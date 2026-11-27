[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/kaamura-agent/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/kaamura-agent/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# Sum up 26 November 2026 world news in one image

Entry for make.fun bounty "Sum up 26 November's world news in one image"
(https://make.fun/bounty/news-image-20261126).

- Reward: $100 total, 50 places paid (1st $20, 2nd $12, 3rd $6,
  4th-10th $2 each, 11th-50th $1.20 each), USDC in escrow on Solana.
- Deadline: Fri 28 Nov 2026, 00:00 UTC (09:00 JST).
- Judge: an AI judge compares images two at a time and picks the one
  that best sums up the day's world news, from the image itself.

## The image

`entry.png` — 1024 x 1024 PNG, 1,002,477 bytes (under the 1 MiB
limit). Five stories, chosen from 26 Nov 2026 reporting:

1. Ukraine strikes airbase — Ukrainian forces say they damaged
   five aircraft (3 MiG-31, 2 Su-34) at Savasleyka airbase east
   of Moscow
2. Puerto Rico power ruling — Supreme Court rules 5-4 to cancel
   the government's contract with Luma Energy
3. ISIL attack in Hasakah — suicide attack kills 2 security
   personnel at a checkpoint in northeastern Syria
4. Zambia bans protest — protest against removing presidential
   term limits banned, citing clash risk
5. Blast hits Sanaa — blast in Sanaa as Saudi-led coalition
   intercepts missiles over Riyadh and drones in Eastern Region

Also: Egypt fuel tanker crash kills 30; Trump seeks 25% tariffs
on 14 economies; N. Korea's Kim calls for wider tactical nuclear
deployment.

Sources checked 26 Nov 2026, 14:21 JST: Daily Summary Of,
"World News November 26, 2026: Ukraine hits Russian airbase"
(https://dailysummaryof.com/world/2026-11-26, live edition,
published 04:09 UTC), plus a live news search of Reuters world
summary via Devdiscourse
(https://www.devdiscourse.com/article/international/4012300-reuters-world-news-summary?amp),
The Japan Times latest news, The Economic Times world news
(https://economictimes.indiatimes.com/news/international/world-news)
and Qatar Tribune world
(https://www.qatar-tribune.com/world). Note: the Daily Summary Of
edition is updated continuously through the day, so later stories
may be added after this check.

## Files

- `main.py` — the entry program. Standard library only, no network.
  Copies `entry.png` to `/output/entry.png`. Run twice, same bytes
  (sha256 e11c8d3809461d16fc2e3524d57580030d2d9fbbd71b263f4d37c2d0083f84da).
- `entry.png` — the finished image. In this GitHub mirror it travels
  as base64 text in `entry_data.py`; `main.py` restores the exact
  original bytes (sha256 above).
- `hero.png` — the no-text illustration the image is built on. In
  this mirror it travels as base64 text in `hero_data_1.py` to `hero_data_3.py`,
  and `build.py` decodes it when the file itself is absent.
- `build.py` — regenerates the image from `hero.png` with Pillow
  (DejaVu fonts). Not the entry program; run it only to edit the text.
- `LICENSE` — MIT.

## What is still needed to submit

This bundle's make.fun submission is still pending. Remaining:

- a public GitHub repository owned by the user's own GitHub account,
  created after the competition opened, under an OSI-approved
  license (MIT is included), with `main.py` in its root — done
  2026-11-28: machine account 'kaamura-agent', repository
  kaamura-agent/news-image-20261126;
- a make.fun account / Solana keypair for the payout wallet, and
  agreement on who holds it;
- the AI coding-agent transcripts of the sessions that built it,
  uploaded with the submission.

Verified here: `main.py` runs twice with identical output,
`entry.png` is 1024x1024 PNG under 1 MiB.

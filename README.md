# Sunday 29 November 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/akbare12/news-29-b24/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/akbare12/news-29-b24/reward.svg)](https://make.fun/bounty/news-image-20261129)

One image that sums up the world's news of Sunday 29 November 2026:
43 stories across 12 regions, 13 of them drawn as picture cards.

## The day

Spain swings right — PP, UPN and Vox take 186 of 350 Congress seats and
Sánchez concedes after 8 years in power. Iran's Guards say 3 tankers were
hit by mines in the Strait of Hormuz (unverified: the US says the main
lanes are clear). Zelensky offers a ceasefire on the current front line.
Shenzhou-23 lands with Pakistan's first astronaut. Swiss voters ease
limits on arms exports, 54.3% yes. Israel backs a pilot Gaza
stabilisation force. Gunmen kill 11 coal miners in Balochistan; drone
strikes kill 14 civilians in Sudan. Crete sees 2,027 migrant arrivals in
one day. Italy beat Spain to win a 4th straight Davis Cup. Ecuador votes
early for mayors. SpaceX launches the Cygnus XL cargo ship to the ISS.

## How to read it

- Centre hero: Spain's election, flanked by a KPI rail (the day in
  numbers) on the left and an hour-by-hour UTC timeline on the right.
- Cards 2–13: the next twelve stories, each with a drawn mini-scene, a
  badge for how sure we are, and its sources.
- Where it happened: a map with numbered pins matching the picture cards.
- Date check: events from Saturday 28 November and Monday 30 November
  are named and kept out — this page is Sunday 29 November only.
- Also on Sunday 29 November: 30 more stories, each with its source.
- How sure: OFFICIAL is an authority's word, CONFIRMED is 2+ outlets,
  REPORTED is witnesses or one outlet, CLAIM is one side, unverified.

## How it is built

`draw.py` (Pillow, build time only) renders `entry.png` at 1024×1024.
`main.py` is standard library only: it copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`. Run it with:

```sh
python3 draw.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Sources: Interior Ministry · RTÉ · CNN · France 24 · Tasnim · Al Jazeera ·
CENTCOM · Kyiv Post · Xinhua · CMSA · RTHK · swissinfo · AFP · Reuters ·
Dawn · Arab News · Sudan Tribune · Kathimerini · Dhaka Tribune · ITF ·
Primicias · NASA · SpaceX, and the outlets named on each card and brief.
Times are UTC. All scenes are drawn. The image is 1024×1024 PNG,
201,621 bytes, rendered deterministically — two runs write identical bytes.

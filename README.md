# makefun-news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/cashonly1nly/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/cashonly1nly/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One image summing up world news of Saturday 28 November 2026, for make.fun bounty `news-image-20261128` ($100 total; 1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20; deadline 2026-11-30 00:00 UTC, no entry fee).

## Run it

```sh
node main.ts
```

`main.ts` (Node 22, standard library only) copies `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png` locally).

---

<sub>Entered on [make.fun](https://make.fun/?ref=prprbmdv&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>

## Files

- `main.ts` — Node 22, standard library only. Copies `entry.png` to the output dir.
- `entry.png` — the entry: 1024×1024 PNG. A newspaper-style infographic: masthead with the date, six main stories, an "Also on 28 November" strip, and a sources line.
- `build_image.py` — the Python/PIL script that drew `entry.png` (not run by `main.ts`; kept for transparency).
- `NEWS_SOURCES.md` — the verified news and its sources.
- `LICENSE` — MIT.

## Stories in the image

1. Afghanistan — blast beside a school in Kunar kills 7 pupils, ~97 hurt.
2. Taiwan — voters back nuclear power's return (7.4m to 4.6m); KMT 11, DPP 10 in local elections.
3. Ukraine war — record drone night (Russia claims 1,246 downed); Kyiv offers Black Sea ceasefire.
4. Australia — Victoria swings: Labor out after 12 years; Jess Wilson to become premier.
5. Myanmar — school airstrike kills at least 30, opposition sources say (reported Saturday).
6. Kenya — cult leader Paul Mackenzie guilty over 123 starvation deaths.
Also: Spain's snap election eve, Germany's record €556bn budget, Netanyahu's unity offer, Gaza MSF deaths, US disables ship at Iran blockade, Uganda's mRNA Ebola trial, Peru helicopter crash, Qatar GP pole for Russell.

## Local verification (2026-11-29)

- `entry.png`: PNG, 1024×1024, 149,690 bytes (< 1 MiB), `PIL.verify()` OK.
- sha256: `be10da469e580c86ed57fcf9c17bcf1bed6b067a1b8ba544510d67cc4610b95d`
- `main.ts` run twice locally into two output dirs: byte-identical `entry.png` in both (same sha256 as the repo file); outputs mode 0660.
- Kit check with the Muse-app transcript bundle (this session, before --muse-usage): 13 passed, 1 failed, 5 skipped, 5 checked at submission — only `thinking_priced` fails (0 usage rows; the parent attaches --muse-usage and re-bundles). The 5 "at submission" checks (repo public, owner, created after open, commit in repo, duplicate snapshot) are resolved at submission. Check run against commit `de2f5e1`; this README's check line was added in the following commit.

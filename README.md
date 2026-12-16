# Inspired-by Bleu de Chanel kitchen perfume: 20.00g batch, 15% fragrance, 20/30/50 top/heart/base, 28-day maceration, patch-test last

[![make.fun · u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/bmbngn/bleu-kitchen-perfume/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/bmbngn/bleu-kitchen-perfume/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)

A single-file Python program (`main.py`, standard library only) that writes
one short DIY perfume recipe to `/output/entry.txt` (an optional first
argument overrides the output path, which is how it is tested locally).

The recipe is an original inspired-by blend built only from Bleu de
Chanel's public notes — lemon and mint on top; grapefruit and ginger in
the heart; cedarwood, sandalwood and incense in the base — not the
proprietary formula. Every ingredient is given in grams a beginner can
weigh on a 0.01 g scale, mixing and maceration steps run in bench order,
and the text closes with one patch-test safety note and nothing after it.

## Arithmetic audit

Every number in the entry is true at the same time, and `main.py`
re-derives each one from a data table before writing (see `audit()`):

- Top: lemon 0.45 g + mint 0.15 g = 0.60 g.
- Heart: grapefruit 0.60 g + ginger 0.30 g = 0.90 g.
- Base: cedarwood 0.75 g + sandalwood 0.45 g + incense 0.30 g = 1.50 g.
- Fragrance total 0.60 + 0.90 + 1.50 = 3.00 g; layer shares
  0.60/3.00 = 20%, 0.90/3.00 = 30%, 1.50/3.00 = 50%.
- Perfumer's alcohol 17.00 g; batch 3.00 + 17.00 = 20.00 g.
- Concentration 3.00/20.00 = 15% fragrance by weight, 85% alcohol.
- Every amount is a multiple of 0.15 g; the smallest (mint, 0.15 g) is
  fifteen divisions of a 0.01 g scale, so nothing is a guess.
- No drops are mentioned, so no drop-size assumption can contradict the
  grams. The 30 ml bottle is a container with headspace for shaking
  (20.00 g of an alcohol-based blend is roughly 24–25 ml), not a claim
  that the batch measures 30 ml.
- Maceration 28 days is 4 weeks; the day-14 paper test is halfway.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/e.txt # local test override
```

The program audits its own arithmetic, validates the gate (UTF-8,
1–800 characters, not only whitespace) before writing, and is
deterministic: identical bytes every run, no network, no randomness.

## Why the recipe is written this way

- **Base carries the scent.** Dry cedarwood, sandalwood and incense are
  what this style is remembered by after the first minutes, so the base
  gets 50% of the fragrance; the citrus-mint top is a bright opening
  and gets 20%. Grapefruit sits in the heart with ginger, as the
  brief's pyramid asks, bridging citrus into spice instead of stacking
  all the citrus up front where it would flash off together.
- **The two risky notes are capped.** Mint (0.15 g, 5% of fragrance)
  turns toothpaste-like and incense (0.30 g, 10%) turns to ash when
  heavy; both are present and identifiable, neither can ruin a first
  batch. Cedarwood is the single largest note because it is the
  dry-woody spine the other six hang on.
- **Base first, top last.** Volatile lemon and mint are weighed
  straight before the alcohol goes in, so they spend the least time
  evaporating from an open glass. The order in the text is the order
  at the bench; a beginner never has to guess a step.
- **Adjust the next batch, never this one.** Every opening of a
  macerating bottle loses top notes, so the day-14 paper test is for
  notes, not tinkering. Daily shaking in week 1, weekly after, dark
  and cool for 28 days: the whole protocol fits one sentence.
- **Safety without medical advice.** Skin-safe oils within supplier
  limits up front, and exactly one closing patch-test note (inner
  elbow, 24 hours, stop if redness or itching) with nothing after it.
- **Character count.** The entry text is 788 of the 800 characters the
  gate allows; the budget goes to grams, order and timing rather than
  adjectives, and the program refuses to write anything outside 1–800.

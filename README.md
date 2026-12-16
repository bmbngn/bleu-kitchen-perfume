# Bleu-style kitchen perfume: 20.00g at 15%, cedarwood 0.80g spine, mint capped at 0.10g, 48-hour rest, 4-week maceration, cold-filter finish

[![make.fun · u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/bmbngn/bleu-kitchen-perfume/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/bmbngn/bleu-kitchen-perfume/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)

A single-file Python program (`main.py`, standard library only) that writes
one short DIY perfume recipe to `/output/entry.txt` (an optional first
argument overrides the output path, which is how it is tested locally).

Resubmission: the first recipe scored 0.486 — correct maths, but written
like a datasheet at 788 of 800 characters, with mint, incense and ginger
all heavy enough to wreck a beginner's bottle. This version is a plain
numbered kitchen recipe: rebalanced pyramid, two-stage alcohol addition
with a 48-hour rest, 4-week maceration, and a cold-filtration finish the
first version lacked. Full reasoning is in the `main.py` docstring.

## Arithmetic audit

Every number in the entry is true at the same time, and `main.py`
re-derives each one from a data table before writing (see `audit()`):

- Base: cedarwood 0.80 g + sandalwood 0.50 g + incense 0.20 g = 1.50 g.
- Heart: grapefruit 0.70 g + ginger 0.20 g = 0.90 g.
- Top: lemon 0.50 g + mint 0.10 g = 0.60 g.
- Fragrance 1.50 + 0.90 + 0.60 = 3.00 g; shares 50/30/20 base/heart/top.
- Alcohol 8.50 g + 8.50 g = 17.00 g; batch 3.00 + 17.00 = 20.00 g.
- Concentration 3.00/20.00 = 15% fragrance by weight.
- Every amount is a multiple of 0.10 g; the smallest (mint, 0.10 g) is ten
  divisions of a 0.01 g scale, so nothing is a guess.
- Only the seven public notes are named, in bench order (base first,
  volatile top last), and the patch-test note closes the text.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/e.txt # local test override
```

The program audits its own arithmetic, validates the gate (UTF-8,
1–800 characters, not only whitespace) before writing, and is
deterministic: identical bytes every run, no network, no randomness.

## License

MIT — see [LICENSE](LICENSE).

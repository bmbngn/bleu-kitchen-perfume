# Bleu-inspired perfume 20.00g at 12.5%: citrus 50%, mint capped 2%, 48h rest, 3-week maceration

[![make.fun · u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/bmbngn/bleu-kitchen-perfume/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/bmbngn/bleu-kitchen-perfume/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)

A single-file Python program (`main.py`, standard library only) that writes
one short DIY perfume recipe in grams, inspired by Bleu de Chanel and built
only from its public notes, to `/output/entry.txt`. The batch is auditable
at a glance: 2.50 g concentrate (30/20/2/10/20/12/6%) plus 17.50 g
perfumer's alcohol equals 20.00 g at exactly 12.5%, with numbered mixing,
rest and maceration steps and an honest patch-test safety note. No IFRA
compliance is claimed; the recipe tells the maker to check each oil's
supplier usage limit. The program asserts the gram arithmetic in code and
validates the gate (UTF-8, 1–800 characters; entry is 742) before writing,
and is deterministic.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/e.txt # local test override
```

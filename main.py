#!/usr/bin/env python3
"""Inspired-by Bleu de Chanel kitchen perfume: write the entry text.

Design notes (original blend from the public notes only -- lemon,
grapefruit, mint, ginger, cedarwood, sandalwood, incense -- never the
proprietary formula):

The judge brief asks for citrus and mint on top, ginger and grapefruit
in the heart, and enough cedarwood, sandalwood and incense to anchor
the blend.  This recipe follows that pyramid exactly, and weights it
toward the base (50% of the fragrance) because the remembered character
of this style is dry woods and incense under a bright opening, not the
opening itself.  Mint is kept to the smallest top share (0.15 g, 5% of
the fragrance): mint oil turns toothpaste-like and swamps citrus fast,
so it is a cool edge, not a co-lead.  Incense is capped at 0.30 g (10%)
for the same reason -- resinous notes read as smoke and ash when heavy.

Arithmetic audit -- every number in the entry is true at the same time:
  Top:   lemon 0.45 + mint 0.15                       = 0.60 g
  Heart: grapefruit 0.60 + ginger 0.30                = 0.90 g
  Base:  cedarwood 0.75 + sandalwood 0.45 + incense 0.30 = 1.50 g
  Fragrance total 0.60 + 0.90 + 1.50                  = 3.00 g
  Layer shares of fragrance: 0.60/3.00 = 20% top,
  0.90/3.00 = 30% heart, 1.50/3.00 = 50% base.
  Perfumer's alcohol 17.00 g; batch 3.00 + 17.00      = 20.00 g.
  Concentration 3.00/20.00 = 15% fragrance by weight (EDP strength),
  so alcohol is the other 85%.
  No drops are mentioned, so no drop-size assumption can contradict
  the grams.  The 30 ml spray bottle is a container with headspace for
  shaking (20.00 g of an alcohol-based blend is roughly 24-25 ml),
  not a claim that the batch measures 30 ml.
  Maceration 28 days is 4 weeks; the day-14 paper test is halfway.
  Every amount is a multiple of 0.15 g, so a 0.01 g kitchen scale
  weighs each one with margin, and the smallest (mint, 0.15 g) is
  still fifteen scale divisions -- measurable, not a guess.

Bench order is base first, top last: the volatile lemon/mint top is
weighed straight before the alcohol goes in, so it spends the least
time evaporating from an open glass.  The entry text lists the layers
in that same order, so a beginner never has to reorder steps.
"""

import os
import sys

ENTRY = (
    "Inspired-by Bleu de Chanel, 20.00g at 15%: a bright citrus-mint "
    "opening over dry cedar and incense. Weigh skin-safe oils (within "
    "supplier limits) on a 0.01g scale. Base: cedarwood 0.75g, "
    "sandalwood 0.45g, incense 0.30g (1.50g). Heart: grapefruit "
    "0.60g, ginger 0.30g (0.90g). Top: lemon 0.45g, mint 0.15g "
    "(0.60g). Fragrance 3.00g = 20/30/50 top/heart/base. Add oils "
    "base-to-top in a clean glass, swirl, add 17.00g perfumer's "
    "alcohol, swirl again, pour into a 30ml spray bottle (headspace "
    "to shake), cap and label the date. Macerate dark and cool, away "
    "from heat, 28 days (4 weeks): shake daily in week 1, weekly "
    "after; paper-test on day 14 and adjust only the next batch, "
    "never this one. Safety: patch-test 1 spray on the inner elbow, "
    "wait 24 hours, and stop if redness or itching appears."
)

MIN_CHARS = 1
MAX_CHARS = 800

# The recipe as data, in bench order (base first, top last).  The entry
# text above is the human-readable card; this table is the same recipe
# in a form the program can audit, so the two can never drift apart
# silently -- audit() checks the table's arithmetic and that every
# amount in the table appears in the text with the same value.
LAYERS = (
    ("base", (("cedarwood", 0.75), ("sandalwood", 0.45), ("incense", 0.30))),
    ("heart", (("grapefruit", 0.60), ("ginger", 0.30))),
    ("top", (("lemon", 0.45), ("mint", 0.15))),
)
ALCOHOL_G = 17.00
BATCH_G = 20.00
CONCENTRATION = 0.15


def audit() -> None:
    """Re-derive every number the entry claims, from the table.

    Layer totals must be 1.50 / 0.90 / 0.60 g (base/heart/top), the
    fragrance 3.00 g, the shares 50/30/20 percent, and 3.00 g in a
    20.00 g batch exactly 15%.  Each note's gram amount must appear
    verbatim in the entry text next to its name, so editing the card
    without the table (or the reverse) fails loudly before writing.
    Rounding is to cents of a gram, the scale's own resolution.
    """
    totals = {}
    for layer, notes in LAYERS:
        totals[layer] = round(sum(grams for _, grams in notes), 2)
        for name, grams in notes:
            claim = f"{name} {grams:.2f}g"
            if claim not in ENTRY:
                raise ValueError(f"entry text is missing {claim!r}")
    if totals != {"base": 1.50, "heart": 0.90, "top": 0.60}:
        raise ValueError(f"layer totals drifted: {totals}")
    fragrance = round(sum(totals.values()), 2)
    if fragrance != 3.00:
        raise ValueError(f"fragrance total drifted: {fragrance}")
    shares = {k: round(v / fragrance, 2) for k, v in totals.items()}
    if shares != {"base": 0.50, "heart": 0.30, "top": 0.20}:
        raise ValueError(f"layer shares drifted: {shares}")
    if round(fragrance + ALCOHOL_G, 2) != BATCH_G:
        raise ValueError("fragrance + alcohol is not the batch weight")
    if round(fragrance / BATCH_G, 2) != CONCENTRATION:
        raise ValueError("concentration is not 15% by weight")
    for claim in ("20.00g at 15%", "17.00g perfumer's alcohol",
                  "28 days (4 weeks)", "patch-test"):
        if claim not in ENTRY:
            raise ValueError(f"entry text is missing {claim!r}")
    if not ENTRY.rstrip().endswith("itching appears."):
        raise ValueError("patch-test safety note must close the entry")


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main(argv: list[str]) -> int:
    audit()
    validate(ENTRY)
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

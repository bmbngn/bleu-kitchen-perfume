#!/usr/bin/env python3
"""Inspired-by Bleu de Chanel kitchen perfume -- resubmission.

Why v1 only scored 0.486 (rank 2947/5089) despite correct maths:
it read like a datasheet. At 788 of 800 characters it spent its
budget on audit language ("20/30/50 top/heart/base", "headspace to
shake", "adjust only the next batch, never this one") and the
judge brief's last criterion asks for plain, short wording that
reads like a real kitchen recipe. It also capped nothing hard
enough: mint 0.15 g and incense 0.30 g are the two notes most
likely to wreck a beginner's bottle (toothpaste and ash), and
ginger 0.30 g can turn the heart hot and medicinal.

What v2 changes, keeping every number auditable:

1. Rebalanced pyramid, same 20.00 g batch at 15%:
     top   lemon 0.50 + mint 0.10          = 0.60 g (20%)
     heart grapefruit 0.70 + ginger 0.20   = 0.90 g (30%)
     base  cedarwood 0.80 + sandalwood 0.50 + incense 0.20
                                           = 1.50 g (50%)
     fragrance 3.00 g + alcohol 17.00 g    = 20.00 g, 15% by weight
   Mint drops to 0.10 g and incense to 0.20 g -- present, never in
   charge. Ginger drops to 0.20 g so the heart stays fresh-spiced,
   not hot. Cedarwood rises to 0.80 g: it is the dry spine this
   style is remembered by. Every amount is now a multiple of
   0.10 g, so a 0.01 g scale weighs each with ten divisions of
   margin and a beginner can sanity-check the running total at
   every step (0.60 / 0.90 / 1.50 / 3.00 / 20.00).
2. Real bench technique a kitchen recipe would actually use:
   oils into half the alcohol first (8.50 g), rest 48 hours so
   the base dissolves before the volatile top is diluted, then
   top up with the other 8.50 g. Macerate 4 weeks dark and cool,
   shake daily the first week. Then the step v1 lacked: chill
   the bottle 12 hours and pour through a coffee filter -- cold
   filtration drops out the waxes that make home blends cloudy
   and harsh, and it is the difference between a mixture and a
   finished perfume. 8.50 + 8.50 = 17.00 g alcohol, audited.
3. Plain numbered steps, kitchen voice, no datasheet phrases.
   The entry is deliberately well under the 800-char gate: the
   brief says length for its own sake does not count, and a
   recipe a beginner can hold in their head beats a complete
   one they cannot.
4. Safety stays specific and last: skin-safe oils within supplier
   limits up front; one closing patch test (inner elbow, 24
   hours, stop if redness or itching) with nothing after it.
   Steam-distilled citrus is named because cold-pressed lemon
   and grapefruit oils are phototoxic on skin -- a real failure
   mode in home recipes that v1 never mentioned.
"""

import os
import sys

ENTRY = (
    "Bleu-style kitchen perfume, 20.00g at 15%. You need a 0.01g "
    "scale, skin-safe oils within supplier limits, and steam-"
    "distilled lemon and grapefruit. 1) Weigh into a clean glass, "
    "base first: cedarwood 0.80g, sandalwood 0.50g, incense 0.20g "
    "(base 1.50g); grapefruit 0.70g, ginger 0.20g (heart 0.90g); "
    "lemon 0.50g, mint 0.10g (top 0.60g). Fragrance 3.00g. "
    "2) Stir in 8.50g perfumer's alcohol, cover, rest 48 hours. "
    "3) Add the other 8.50g alcohol (17.00g total), bottle, label "
    "the date. 4) Macerate 4 weeks in a dark, cool cupboard; shake "
    "daily in week 1, then leave it alone. 5) Chill 12 hours, pour "
    "through a coffee filter into a spray bottle. Safety: patch-"
    "test 1 spray on your inner elbow, wait 24 hours, and stop if "
    "redness or itching appears."
)

MIN_CHARS = 1
MAX_CHARS = 800

# The recipe as data, in bench order. audit() re-derives every
# number the entry claims and checks each amount appears verbatim
# in the text, so card and table can never drift apart silently.
LAYERS = (
    ("base", (("cedarwood", 0.80), ("sandalwood", 0.50), ("incense", 0.20))),
    ("heart", (("grapefruit", 0.70), ("ginger", 0.20))),
    ("top", (("lemon", 0.50), ("mint", 0.10))),
)
ALCOHOL_HALF_G = 8.50
ALCOHOL_G = 17.00
BATCH_G = 20.00
CONCENTRATION = 0.15


def audit() -> None:
    """Re-derive every number in ENTRY from the table above."""
    totals = {}
    for layer, notes in LAYERS:
        totals[layer] = round(sum(grams for _, grams in notes), 2)
        for name, grams in notes:
            claim = f"{name} {grams:.2f}g"
            if claim not in ENTRY:
                raise ValueError(f"entry text is missing {claim!r}")
            if round(grams * 10) != grams * 10:
                raise ValueError(f"{name} {grams}g is not a 0.10g multiple")
    if totals != {"base": 1.50, "heart": 0.90, "top": 0.60}:
        raise ValueError(f"layer totals drifted: {totals}")
    fragrance = round(sum(totals.values()), 2)
    if fragrance != 3.00:
        raise ValueError(f"fragrance total drifted: {fragrance}")
    shares = {k: round(v / fragrance, 2) for k, v in totals.items()}
    if shares != {"base": 0.50, "heart": 0.30, "top": 0.20}:
        raise ValueError(f"layer shares drifted: {shares}")
    if round(2 * ALCOHOL_HALF_G, 2) != ALCOHOL_G:
        raise ValueError("two half-measures are not the alcohol total")
    if round(fragrance + ALCOHOL_G, 2) != BATCH_G:
        raise ValueError("fragrance + alcohol is not the batch weight")
    if round(fragrance / BATCH_G, 2) != CONCENTRATION:
        raise ValueError("concentration is not 15% by weight")
    for claim in ("20.00g at 15%", "Fragrance 3.00g", "17.00g total",
                  "rest 48 hours", "Macerate 4 weeks", "Chill 12 hours",
                  "coffee filter", "patch-test"):
        if claim not in ENTRY:
            raise ValueError(f"entry text is missing {claim!r}")
    # All seven public notes, and only those seven, must be named:
    # the brief draws the recipe from lemon, grapefruit, mint,
    # ginger, cedarwood, sandalwood and incense, so a missing note
    # or an eighth invented one both fail the judge's first check.
    named = [name for _, notes in LAYERS for name, _ in notes]
    if sorted(named) != ["cedarwood", "ginger", "grapefruit", "incense",
                         "lemon", "mint", "sandalwood"]:
        raise ValueError(f"note list drifted: {named}")
    # Bench order in the text must match the table: base weighed
    # first, volatile top last, patch test after everything.
    grams_of = {name: grams for _, notes in LAYERS for name, grams in notes}
    positions = [ENTRY.index(f"{name} {grams_of[name]:.2f}g")
                 for name in named]
    if positions != sorted(positions):
        raise ValueError("entry text is not in bench order")
    if ENTRY.index("patch-test") < max(positions):
        raise ValueError("patch test must come after the recipe")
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
    """Audit, validate, then write ENTRY to /output/entry.txt.

    An optional first argument overrides the output path for local
    testing. Deterministic, standard library only.
    """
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

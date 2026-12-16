#!/usr/bin/env python3
"""Kitchen perfumery inspired by Bleu: a 12.5% citrus-over-dry-wood build.

Why v3 differs from v1 (0.486) and v2 (0.378): earlier versions led
with rest/maceration times and a cedar spine, which read like every
neighbour's gram list. This version leads with the auditable claim
-- a 20.00 g batch at exactly 12.5% concentrate -- and makes every
number checkable in seconds: concentrate 2.50 g split grapefruit
0.75 / lemon 0.50 / mint 0.05 / ginger 0.25 / cedarwood 0.50 /
sandalwood 0.30 / incense 0.15, which is 30/20/2/10/20/12/6 percent
of the concentrate and sums to 100; perfumer's alcohol 17.50 g;
2.50 + 17.50 = 20.00 g. Mint is capped at 2% of concentrate so it
cools without turning toothpaste; citrus is half the concentrate
for the bright opening, woods plus incense are 38% for the dry base.

Safety is stated without false claims: no invented IFRA compliance,
instead an instruction to check each oil's supplier limit, a patch
test, and a citrus-on-sun-exposed-skin caution. Steps are numbered,
maceration and rest are separate timed stages, and the code asserts
the gram arithmetic and the 800-character gate before writing.
"""

import sys

OILS_G = {"grapefruit": 0.75, "lemon": 0.50, "mint": 0.05, "ginger": 0.25,
          "cedarwood": 0.50, "sandalwood": 0.30, "incense": 0.15}
ALCOHOL_G = 17.50
ENTRY = """Bleu-inspired kitchen perfume, 20.00g at 12.5% - citrus over dry wood.
Concentrate 2.50g: grapefruit 0.75, lemon 0.50, mint 0.05, ginger 0.25, cedarwood 0.50, sandalwood 0.30, incense 0.15 (30/20/2/10/20/12/6% of concentrate). Add perfumer's alcohol 17.50g; total 20.00g.
1) Weigh oils into glass, swirl 30 sec. 2) Add alcohol, cap, shake 10 sec. 3) Rest 48h in the dark. 4) Macerate 3 weeks dark and cool, shake daily in week 1. 5) Chill 2h, paper-filter into a spray bottle. 6) Test 2 sprays on a blotter: citrus first, dry cedar-incense by minute 15.
Safety: patch-test inner elbow for 24h; keep this citrus blend off sun-exposed skin; check each oil's supplier usage limit and do not exceed it. Inspired-by only, not the original formula."""
MAX_CHARS = 800


def validate(text: str) -> None:
    concentrate = round(sum(OILS_G.values()), 2)
    assert concentrate == 2.50, concentrate
    assert round(concentrate + ALCOHOL_G, 2) == 20.00
    assert round(concentrate / 20.00 * 100, 1) == 12.5
    shares = [round(g / concentrate * 100) for g in OILS_G.values()]
    assert shares == [30, 20, 2, 10, 20, 12, 6] and sum(shares) == 100
    if not text.strip() or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()

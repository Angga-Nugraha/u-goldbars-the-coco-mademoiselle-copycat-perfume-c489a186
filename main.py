#!/usr/bin/env python3
"""Write the make.fun entry text (stdlib only)."""
import os

ENTRY = """Weekend Mademoiselle — inspired-by, not a copy (30 ml)
Need: 3 shot glasses, dropper, funnel, 30 ml spray bottle, 27 ml perfumer's alcohol (or 190-proof grain alcohol), essential/fragrance oils below.
1. Base glass: white musk 10 drops, vanilla 8, patchouli 6, vetiver 3.
2. Heart glass: May rose 8, jasmine 8, lychee 6 — lychee is the bridge, its juicy sweetness stitches citrus to rose.
3. Top glass: Sicilian orange 10, bergamot (FCF, sun-safe) 8.
4. Sniff each glass, then funnel base, heart, top into the bottle; add alcohol, cap, shake 30 seconds. Rest 2 hours; usable tonight, rounder after 24 hours.
5. Spray paper, then patch-test wrist. Too sharp? +2 vanilla. Too sweet? +2 bergamot. Store away from sun.
Arc: sparkling orange-bergamot, rose-jasmine bloom, warm vanilla-musk dry-down.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

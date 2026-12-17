#!/usr/bin/env python3
"""Emit the candle recipe entry for the kitchen perfumery contest."""

import os

# Fragrance goes in at 65C: hot enough to bind, cool enough that the
# lavender top note does not flash off before the pour.
ENTRY = """Mahogany Teakwood, kitchen version - my own blend from the public notes (rich mahogany, black teakwood, dark oak, frosted lavender), not the proprietary formula.
Makes one 200 g candle in a 220 ml heatproof jar.
Wax: 184 g soy-coconut blend. Fragrance: 16 g, an 8% load under a 10% IFRA-style cap - mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g. Wick: CD-12, glued dead centre; warm the jar first.
Melt wax in a water bath to 80C. Off the heat stir down to 65C, add fragrance, stir 2 minutes, pour at 55C in one slow stream. Leave undisturbed 24 h. Sinkhole by the wick? Poke four holes with a skewer, re-melt reserved wax, fill level.
Cure 10 days. Wick test: burn 2 hours - melt pool should just reach the jar wall, flame small and steady, no mushrooming; if it tunnels, go one wick size up next batch.
Safety: trim wick to 5 mm before every burn, keep from drafts, never leave unattended, stop at 1 cm of wax left."""

LIMIT = 1000


def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside 1..{LIMIT}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars")


if __name__ == "__main__":
    main()

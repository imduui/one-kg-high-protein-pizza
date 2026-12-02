#!/usr/bin/env python3
"""Write the 1 kg high-protein pizza pitch to /output/entry.txt.

The pitch is a fixed text: the program's job is only to place it in the
output directory the grader reads (MAKEFUN_OUTPUT_DIR, default /output)
and to keep it inside the 1-600 character gate.
"""

import os
import sys

PITCH = (
    "One kilo of pizza, about 160 g of protein, and not a shred of sad diet food. "
    "The base is 200 g strong bread flour kneaded with 170 g Greek yoghurt "
    "and one egg - soft inside, crisp at the edges, no protein powder in sight. "
    "On top: rich tomato sauce, 130 g of mozzarella that actually stretches, "
    "and 280 g of paprika-roasted chicken breast with red onion and peppers. "
    "Twenty minutes in a 220\u00b0C home oven and it comes out blistered, golden and "
    "dripping - a whole kilo that eats like Friday-night takeaway and fuels like a "
    "gym meal. Bake it tonight."
)


def main() -> int:
    text = PITCH.strip()
    if not (1 <= len(text) <= 600):
        print(f"pitch is {len(text)} chars, outside the 1-600 gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

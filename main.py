#!/usr/bin/env python3
"""Baccarat Rouge 540 home recipe entry.

Writes one short DIY recipe to /output/entry.txt.
Deterministic: the same bytes on every run, no input, no network.

Blend arithmetic (20 drops = 1 mL): 40 drops of concentrate = 2 mL;
2 mL concentrate + 8 mL alcohol = 10 mL at 20% strength.
Base notes go in first, then heart, then top, so the lightest
notes sit on top of the blend instead of sinking through it.
"""
import os

RECIPE = """Baccarat Rouge 540 at home \u2014 an inspired-by blend (10 mL eau de parfum, 20%).

You need: saffron absolute, jasmine absolute, amberwood oil, ambergris accord, fir balsam absolute, cedarwood oil, ambroxan 10% dilution, sugar-cane absolute, oakmoss accord, perfumer's alcohol, and a 10 mL amber glass spray bottle. All aromatics from a perfumery supplier online.

Blend base first, then heart, then top \u2014 in drops: fir balsam 4, cedarwood 6, ambroxan 4, cane 3, oakmoss 2, amberwood 9, ambergris 4, jasmine 6, saffron 2. That is 40 drops, 2 mL of concentrate.

Add 8 mL alcohol, cap and shake 30 seconds. Macerate 4 weeks in a cool, dark place, shaking gently twice a week.

Wear: 1-2 sprays on pulse points; try one spray first \u2014 it is strong, sweet and long-lasting. Ready when the alcohol sharpness is gone and it smells round and amber-sweet on skin. Store cool and dark; use within 12 months.
"""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

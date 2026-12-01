#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes one short, vivid pitch for the 1 kg high-protein pizza recipe to
/output/entry.txt. Deterministic, standard library only, no network access.

The pitch is a fixed text: the numbers below are the recipe's real,
believable protein maths for a whole kilo of pizza, checked by hand:

  * 250 g Greek yoghurt + 200 g flour crust ......... 25 g + 20 g protein
  * 200 g chicken breast ............................ 62 g protein
  * 150 g mozzarella ................................ 33 g protein
  * 30 g parmesan ................................... 11 g protein
  * tomato sauce, herbs, veg (~170 g) ............... ~2 g protein
  Total: ~1,000 g pizza, ~153 g protein (rounded to 150 g in the pitch),
  about 19 g protein per 125 g slice.
"""

import os

PITCH = (
    "One kilo of pizza, 150 g of protein, zero compromise. "
    "A yoghurt crust — 250 g Greek yoghurt folded into 200 g flour — "
    "baked at 220\u00b0C for 12 minutes until golden and crisp, "
    "loaded with 200 g charred chicken breast, 150 g bubbling mozzarella, "
    "30 g parmesan and rich tomato sauce. "
    "Every 125 g slice carries 19 g of protein yet tastes like Friday night, "
    "not a diet: crackling edges, stretchy cheese, smoky chicken. "
    "Everything is shop-bought, your home oven does the rest — bake it tonight."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 600, f"pitch length {len(text)} outside 1-600 chars"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

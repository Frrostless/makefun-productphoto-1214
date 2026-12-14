#!/usr/bin/env python3
"""Product photo prompt formula, version 4 (macro detail cluster).

Rim-lit extreme close-up for texture and mechanism shots. Under 120
words / 780 characters.
"""

import os

TEXT = (
    "FORMULA: 'Extreme close-up of [PRODUCT DETAIL], [BACKGROUND], lit by [RIM LIGHT] "
    "from behind-right plus [FILL], shot [ANGLE] with [MACRO LENS] at f/[APERTURE], "
    "[STYLE], texture razor-sharp, label readable, no hands/text/reflections.' "
    "EXAMPLE: 'Extreme close-up of a steel watch crown and brushed case, dark gradient "
    "background, lit by a strip light from behind-right plus soft front fill, shot at "
    "20 degrees with 100mm macro lens at f/11, premium detail style, texture "
    "razor-sharp, logo readable, no hands, text or reflections.' Point it at any "
    "texture or mechanism; the rim light never moves."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

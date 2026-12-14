#!/usr/bin/env python3
"""Product photo prompt formula, version 1 (catalogue-lock cluster).

A fill-in template with every photographic decision locked as a slot
(lighting, background, angle, lens, style) plus one filled example.
Under 120 words and the 780-character gate.
"""

import os

TEXT = (
    "FORMULA: '[PRODUCT] on [SURFACE], [BACKGROUND], lit by [KEY LIGHT] at 45 degrees "
    "left + [FILL], shot [ANGLE] with [LENS] at f/[APERTURE], [STYLE], sharp label, "
    "soft shadow, no hands/text/props.' Fill only the brackets. "
    "EXAMPLE: 'Matte black earbud case on wet slate, seamless charcoal backdrop, lit by "
    "a softbox at 45 degrees left + white bounce card right, shot at 30 degrees above "
    "with 85mm lens at f/8, premium e-commerce style, sharp logo, soft shadow, no "
    "hands, text or props.' Swap product + surface for any small item; keep the light, "
    "angle and lens fixed so the whole catalogue matches."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

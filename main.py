#!/usr/bin/env python3
"""Product photo prompt formula, version 2 (lifestyle window-light cluster).

Same locked slots as v1 but a warm lifestyle scene: window light,
one prop, shallow depth of field. Under 120 words / 780 characters.
"""

import os

TEXT = (
    "FORMULA: '[PRODUCT] on [SURFACE] beside [ONE PROP], [BACKGROUND], lit by "
    "[WINDOW LIGHT] from the left, shot [ANGLE] with [LENS] at f/[APERTURE], "
    "[STYLE], true colours, no hands/text/clutter.' "
    "EXAMPLE: 'Amber candle jar on oak beside dried eucalyptus, cream plaster wall, "
    "lit by soft morning window light from the left, shot at 45 degrees with 50mm "
    "lens at f/2.8, warm lifestyle style, true colours, no hands, text or clutter.' "
    "Change only product, surface and prop; window, angle and lens stay fixed so "
    "every listing feels like one shop."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

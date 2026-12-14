#!/usr/bin/env python3
"""Product photo prompt formula, version 3 (top-down flat-lay cluster).

Overhead layout grid with copy space for listing text. Under 120
words / 780 characters.
"""

import os

TEXT = (
    "FORMULA: 'Top-down flat lay of [PRODUCT] on [BACKGROUND], [ARRANGEMENT], lit by "
    "[DIFFUSED LIGHT] overhead, shot 90 degrees overhead with [LENS] at f/[APERTURE], "
    "[STYLE], even edges, copy space top-left, no hands/text/shadows.' "
    "EXAMPLE: 'Top-down flat lay of wireless earbuds on sage linen, arranged diagonally "
    "with the case open, lit by diffused daylight overhead, shot 90 degrees overhead "
    "with 35mm lens at f/8, clean minimal style, even edges, copy space top-left, no "
    "hands, text or shadows.' Swap the product and background colour; keep the "
    "overhead light and layout grid unchanged."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

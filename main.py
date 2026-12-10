"""Baccarat Rouge 540, at home: an original inspired-by DIY recipe.

Writes the recipe as UTF-8 text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic: stdlib only, no randomness,
no clock, no network. Atomic write (temp file + os.replace, chmod 0644).
"""

import os

RECIPE = """BR540 at Home - an inspired-by DIY (not the commercial formula)

You need: saffron threads, jasmine absolute, amberwood oil, ambergris tincture (or ambroxan), fir balsam, cedarwood oil, sugar-cane absolute, oakmoss absolute, perfumer's alcohol. Find them at perfumery suppliers (Perfumer's Apprentice, Creating Perfumes, Hermitage Oils).

Blend, in drops into a 10 ml bottle, top first, then heart, then base: saffron 4, jasmine 12, amberwood 10, ambergris tincture 6, fir balsam 5, cedarwood 6, sugar cane 3, ambroxan 8, oakmoss 2. Swirl after each addition.

Dilute: top up with perfumer's alcohol to about 20% concentrate (2 ml blend + 8 ml alcohol). Macerate 4 weeks in a cool dark place, shaking weekly.

Wear: patch-test on one wrist first, then 1-2 sprays on warm skin; it blooms for hours. Store upright, away from light and heat; use within a year."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()

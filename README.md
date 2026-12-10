# Baccarat Rouge 540: Write the Home Recipe

A make.fun entry for the "Baccarat Rouge 540: Write the Home Recipe"
competition
(`u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670`).

## The recipe

An original inspired-by DIY blend built from the scent's public notes:
saffron and jasmine on top, amberwood and ambergris in the heart, fir
balsam, cedar, sugar cane, ambroxan and oakmoss in the base. It gives
the materials and where to find them, proportions in drops, the blend
order (top, then heart, then base), dilution to about 20% in perfumer's
alcohol, a 4-week maceration, and plain notes on wearing and storing
(including a patch test first).

## How it works

`main.py` (Python 3.13, standard library only) writes the recipe to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Deterministic: no randomness, no clock, no network. Atomic write
(temp file + `os.replace`) and mode `0644`. The output is 857 UTF-8
characters, no trailing newline.

## Verify

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
sha256sum /tmp/out1/entry.txt /tmp/out2/entry.txt  # identical
```

Expected output sha256:
`61e32da561e3b146370202d4957d6dd0623e8fec645e8dc6ae522df2fdde7436`

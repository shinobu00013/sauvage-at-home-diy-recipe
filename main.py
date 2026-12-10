#!/usr/bin/env python3
"""Sauvage at Home: one DIY recipe.

Writes a short inspired-by formula that rebuilds the Dior Sauvage scent
at home from its public notes, to /output/entry.txt. Deterministic,
standard library only, no network, no input files.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

RECIPE = """Sauvage at Home - an inspired-by home blend (30 mL eau de parfum, about 10%)

THE BLEND - concentrate, add in this order:
- Calabrian bergamot oil, 24 drops - bright citrus top.
- Lavender oil, 18 drops - clean floral heart.
- Sichuan pepper oleoresin, 6 drops - tingling spice heart.
- Star anise oil, 4 drops - liquorice warmth.
- Vanilla absolute, 8 drops - soft sweetness, base.
- Ambroxan crystals, 0.25 g - amber-woody base; dissolve first in 2 mL warm perfumer's alcohol.

METHOD:
1. Stir the ambroxan solution into the oils, bergamot first, vanilla last.
2. Macerate: seal and rest 14 days in a cool dark place, shaking daily.
3. Dilute with perfumer's alcohol to 30 mL total, about 10%. Rest 48 hours; chill and filter if cloudy.

SAFETY: patch test on the inner arm, wait 24 hours. Alcohol is flammable - no flames, mix with ventilation. Keep out of eyes; store upright in dark glass, cool, out of children's reach. External use only."""

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote", OUTPUT_PATH, len(text), "characters")


if __name__ == "__main__":
    main()

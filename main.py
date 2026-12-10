#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes one original inspired-by Dior Sauvage recipe to /output/entry.txt.
Standard library only; deterministic — every run writes the same text.
"""

import os

RECIPE = """Sauvage at Home — fresh-spicy EDP, 10 ml at 20%.
Concentrate (2.0 ml): bergamot oil 14 drops; lavender oil 8 drops; Sichuan pepper tincture 6 drops; star anise oil 3 drops; ambroxan 10% dilution 6 drops; vanilla absolute 10% dilution 4 drops.
Pepper tincture: crush 1 g Sichuan peppercorns, steep in 10 ml perfumer's alcohol 24 hours, then strain.
Method: blend the concentrate in a dark glass bottle and rest it 48 hours. Add perfumer's alcohol to 10 ml total, shake gently, and macerate 3 weeks in a cool dark place, shaking every 3 days. Chill 24 hours, filter, and bottle.
Safety: patch-test one drop on the inner forearm and wait 24 hours. Alcohol is flammable — keep away from flame and heat, and mix with ventilation. Bergamot can make skin sun-sensitive, so keep sprayed skin out of sun or use bergapten-free bergamot. Store in dark glass, cool, out of reach of children."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-1000")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

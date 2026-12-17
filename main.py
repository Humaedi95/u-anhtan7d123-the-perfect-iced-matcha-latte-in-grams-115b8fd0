# SPDX-License-Identifier: MIT
"""Write a concise, balanced iced matcha latte recipe, weighed in grams.

Ceremonial matcha is whisked separately, then gently layered over sweetened
cold milk and ice so the green layer stays clean until serving.
"""

import os

ENTRY = """4g ceremonial matcha, 60g water (75°C), 180g cold milk, 12g honey, 120g ice.
1. Sift matcha into a bowl, add water, whisk in fast M/W strokes 25s until frothy, no clumps.
2. Stir honey into milk, pour over ice in a tall glass.
3. Slowly pour matcha over the back of a spoon to layer on top; stir before drinking.
Tip: 75°C water (1:15 matcha:water), never boiling, keeps it sweet, not bitter."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

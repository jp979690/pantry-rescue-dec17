#!/usr/bin/env python3
# Revision: gate limits re-checked before submission.
"""Entry for Midnight Pantry Rescue Recipe Cards."""

import os

TEXT = """Midnight Pantry Rescue: Crispy Chickpea & Peanut Noodles
Serves: 1 | Time: 12 minutes | No fresh shopping needed

Ingredients (exact ratios):
- 85 g instant noodles (1 pack; save the seasoning)
- 120 g canned chickpeas, drained and patted dry
- Sauce 2:1:0.5:0.5 = 2 tbsp peanut butter, 1 tbsp soy sauce,
  1/2 tbsp sugar, 1/2 tbsp vinegar, plus 60 ml hot noodle water
- 1 tbsp oil, 1/2 tsp chili flakes, 50 g frozen peas (optional)

Method:
1. Boil noodles 3 minutes; reserve 60 ml water, then drain.
2. Fry chickpeas in oil 4 minutes until crisp; add chili.
3. Whisk peanut butter, soy, sugar, vinegar and hot water until glossy.
4. Add noodles and peas, pour sauce over, toss 1 minute to coat.

Pro tip: Add sauce off the heat, loosening a spoon of water at a time;
it should shine and cling, never clump."""

assert 600 <= len(TEXT) + 1 <= 950


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes the upgraded single-pack instant noodle recipe to /output/entry.txt
and prints it. Gate: UTF-8 text, 1-1000 characters, not only whitespace.
"""

import os

ENTRY = """ONE-PACK WONDER BOWL (1 pack instant noodles)
Broth boost: 500ml water, the seasoning sachet, 1 tsp soy sauce, 1 tsp sesame oil, 1 tsp peanut butter, 1 tsp rice vinegar, 1/2 tsp chilli flakes. Protein: 80g shredded rotisserie chicken. Veg: 40g spinach, 4 sliced mushrooms. Egg: 1. Toppings: 1 sliced spring onion, 1 tsp toasted sesame seeds, 1 lime wedge.
1) Boil water + broth boost on high. 2) Add noodles, cook 2 min on medium-high. 3) Stir in chicken, spinach, mushrooms, cook 1 min. 4) Crack in the egg, lid on, low heat 2 min until the white sets and the yolk stays runny. 5) Off the heat, rest 1 min, squeeze over the lime, top and serve.
Variations: swap chicken for 100g firm tofu + 1 tsp gochujang; or swap spinach for 60g frozen peas and sweetcorn.
Tips: cook noodles 1 min less than the pack says so they finish in the broth; stir peanut butter in off the boil so it stays silky; spoon off a little broth before topping so the bowl stays rich, never soggy."""

MAX_CHARS = 1000


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, must be 1-{MAX_CHARS}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"\n[chars: {len(text)} / {MAX_CHARS}]")


if __name__ == "__main__":
    main()

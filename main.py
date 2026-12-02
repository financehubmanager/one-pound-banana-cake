"""One Pound, One Perfect Banana Cake - entry for the make.fun bounty
u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.

Writes one complete classic banana cake recipe to /output/entry.txt.
Python standard library only, fully deterministic: no network, no clock,
no randomness, no environment input.

The recipe (994 characters, ASCII, inside the 1-1000 character gate):
  - 1 lb (454g) each of flour, butter, sugar, eggs (9 large) and very
    ripe bananas (about 4, mashed), plus baking powder, bicarb, vanilla
    and a pinch of salt
  - timed steps: cream soft butter 4 min, bake 60-70 min at 170C in a
    23cm round tin, skewer-clean + spring-back doneness tests, cool
    15 min, then turn out
  - two variations that are genuinely different from each other and
    from the base: chocolate-espresso folded in vs pecan crumble
    scattered on top
  - three fail-proof tips, each with a reason or a sign: moist crumb
    (don't overmix), even rise (never open the oven before
    45 min), banana flavour (black-spotted bananas only + salt)

Amounts check: 9 large eggs are about 450g shelled; 4 medium bananas
are about 450g peeled. Verified: output is 994 characters, inside
the 1-1000 gate, and two runs produce byte-identical files.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

RECIPE = (
    "ONE-POUND BANANA CAKE - moist crumb, warm banana scent.\n"
    "1 lb (454g) each: flour, butter, sugar, eggs (9 large), very ripe bananas (about 4, mashed).\n"
    "Plus: 1 tsp baking powder, 1/2 tsp bicarb, 1 tsp vanilla, pinch of salt.\n"
    "1. Heat oven 170C; butter and line a 23cm round tin.\n"
    "2. Cream soft butter and sugar 4 min till pale.\n"
    "3. Beat in eggs one at a time, then bananas and vanilla.\n"
    "4. Fold in flour, baking powder, bicarb and salt, just till no streaks.\n"
    "5. Bake 60-70 min till a skewer comes clean, top springs back; cool 15 min, then turn out.\n"
    "VARIATIONS: (1) Choc-espresso: fold in 150g dark chocolate + 1 tbsp instant espresso. (2) Pecan crumble: rub 50g butter, 75g flour, 50g sugar, 75g pecans; scatter over.\n"
    "TIPS: 1. Don't overmix - it bakes tough and dry. 2. Never open the oven before 45 min - cold air sinks it. 3. Black-spotted bananas only - pale ones taste of nothing, and salt makes the banana taste sweeter.\n"
    "Slice warm: butter melts into the golden crumb, banana almost like toffee."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

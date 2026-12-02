"""One Pound, One Perfect Banana Cake.

A program that writes one complete classic banana cake recipe to
/output/entry.txt. The recipe is built on one pound (454 g) each of
flour, butter, sugar, eggs and very ripe bananas, with every amount in
pounds and grams, ordered mixing and baking steps with times and
temperatures, two variation ideas and three fail-proof tips.
"""

import os

RECIPE = """ONE POUND, ONE PERFECT BANANA CAKE
Five pounds, one bowl: buttery, golden, banana-scented.
1 lb (454 g) each: flour; butter, soft; caster sugar; eggs (9); very ripe bananas, mashed. Also 2 tsp soda, 1 tsp baking powder, 1 tsp salt, 2 tsp vanilla.
1 Heat oven 175C/350F; grease and flour a 12-cup Bundt pan.
2 Beat butter and sugar 5 min until pale.
3 Beat in eggs one at a time, then vanilla and banana.
4 Sift in flour, soda, powder, salt; fold gently until no streaks.
5 Bake 60-65 min until a skewer comes out clean and the cake springs back. Cool 15 min in pan, turn out. Tender golden crumb, banana freckles, toffee-banana aroma.
Variations: (1) Add 150 g chocolate chips and 100 g chopped pecans. (2) Stir in zest of 1 orange and 1 tsp cinnamon.
Tips: (1) Moist crumb: room-temperature eggs and butter; never overmix once flour is in. (2) Even rise: keep the oven shut 40 min; cold air sinks the middle. (3) Banana flavour: mash with a fork, leave lumps; they bake into sweet pockets."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate refuses anything outside 1-1000 characters, so check first.
    assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()

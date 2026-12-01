"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch (1-600 chars, UTF-8) to /output/entry.txt.
Deterministic: the same bytes on every run. Stdlib only, offline.
"""

import os

PITCH = (
    "One kilo of pizza, about 150 grams of protein, zero guilt - and in your "
    "oven in 25 minutes. The crust is the trick: 250 g Greek yoghurt kneaded "
    "with 200 g self-raising flour and one egg, rolled thin and baked till it "
    "puffs golden. Then 120 g tomato passata, 180 g mozzarella, 150 g sliced "
    "chicken breast and 30 g parmesan over the top. That is roughly 150 g of "
    "protein in a whole kilo of pizza, built from things already in your "
    "fridge, not a tub of powder. It smells like a pizzeria, slices like a "
    "pizzeria, and eats like a cheat meal that isn't one. Tonight, skip the "
    "takeaway menu. Make the kilo."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()

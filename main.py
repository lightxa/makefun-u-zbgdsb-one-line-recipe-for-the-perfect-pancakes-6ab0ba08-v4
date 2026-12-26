"""Write a one-line pancake recipe built for lift.

The 4:3 flour-to-buttermilk ratio keeps the batter thick enough to rise
rather than spread. Baking powder gives steady lift while baking soda
reacts with the acidic buttermilk. Resting hydrates the flour, then
whipped whites are folded in last, after the rest, so their trapped air
survives to the pan. Medium-low heat cooks the centre before the base
over-browns, and popped surface bubbles signal the flip.
"""

import os

ENTRY = (
    "Mix 2c flour, 2T sugar, ½t salt, 2t baking powder, ½t baking soda, "
    "1½c buttermilk (4:3), 2 yolks; rest 10min, fold in whipped whites "
    "last for lift, fry in medium-low buttered pan, flip as bubbles pop."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

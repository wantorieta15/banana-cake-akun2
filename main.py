"""One Pound, One Perfect Banana Cake -- Make Fun entry (Account 2).

Writes the classic banana-cake recipe to /output/entry.txt.
Stdlib only. Writes directly (no temp file + rename) and sets mode 0644.
"""
import os

RECIPE = (
    "ONE-POUND BANANA CAKE \u2014 cinnamon, nutmeg, cream-cheese frosting.\n"
    "\n"
    "1 lb (454 g) EACH: plain flour, soft butter, caster sugar, shelled eggs "
    "(9 large), very ripe bananas, mashed. Plus 2 tsp baking powder, 1 tsp "
    "cinnamon, \u00bd tsp nutmeg, 1 tsp vanilla, pinch salt.\n"
    "\n"
    "1. Oven 180\u00b0C (350\u00b0F). Grease + line a 23 cm round tin.\n"
    "2. Beat butter + sugar 3 min till pale. Add eggs one at a time, then "
    "vanilla and banana.\n"
    "3. Fold in flour, baking powder, spices and salt until just combined.\n"
    "4. Bake 50\u201355 min until golden and a skewer comes out clean. Cool "
    "10 min in tin, then rack; frost thinly when cold.\n"
    "\n"
    "VARIATIONS: (1) Caramel banana top \u2014 fry banana slices in butter + "
    "brown sugar, lay on frosting. (2) Palm-sugar swap \u2014 swap half the "
    "sugar for palm sugar: deep caramel notes.\n"
    "\n"
    "TIPS: (1) Moist crumb \u2014 black-skinned bananas; stop once flour "
    "disappears. (2) Even rise \u2014 room-temp eggs and butter; no peeking "
    "before 40 min. (3) Banana flavour \u2014 mash with a fork, keep lumps; "
    "a pinch of salt lifts the fruit."
)


def main():
    out = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()

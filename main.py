"""One Pound, One Perfect Banana Cake -- Make Fun entry (Account 2).

Reviser rewrite: the recipe is no longer one flat string constant. It is
assembled from structured data (ingredient lists, numbered steps,
variation/tip tables) by small formatter functions, and a Recipe class
owns the section order and the final render. The rendered text is
byte-identical to the builder version: no trailing newline.

Stdlib only. Writes directly (no temp file + rename) and sets mode 0644.
"""
import os

TITLE = "ONE-POUND BANANA CAKE"
SUBTITLE = "cinnamon, nutmeg, cream-cheese frosting"

# The one-pound rule: 1 lb (454 g) of each base ingredient.
BASE_INGREDIENTS = [
    "plain flour",
    "soft butter",
    "caster sugar",
    "shelled eggs (9 large)",
    "very ripe bananas, mashed",
]
EXTRA_INGREDIENTS = [
    "2 tsp baking powder",
    "1 tsp cinnamon",
    "\u00bd tsp nutmeg",
    "1 tsp vanilla",
    "pinch salt",
]

STEPS = [
    "Oven 180\u00b0C (350\u00b0F). Grease + line a 23 cm round tin.",
    "Beat butter + sugar 3 min till pale. Add eggs one at a time, then "
    "vanilla and banana.",
    "Fold in flour, baking powder, spices and salt until just combined.",
    "Bake 50\u201355 min until golden and a skewer comes out clean. Cool "
    "10 min in tin, then rack; frost thinly when cold.",
]

# Each entry is (heading, body without its closing full stop).
VARIATIONS = [
    ("Caramel banana top",
     "fry banana slices in butter + brown sugar, lay on frosting"),
    ("Palm-sugar swap",
     "swap half the sugar for palm sugar: deep caramel notes"),
]

TIPS = [
    ("Moist crumb",
     "black-skinned bananas; stop once flour disappears"),
    ("Even rise",
     "room-temp eggs and butter; no peeking before 40 min"),
    ("Banana flavour",
     "mash with a fork, keep lumps; a pinch of salt lifts the fruit"),
]


def format_header():
    return "%s \u2014 %s." % (TITLE, SUBTITLE)


def format_ingredients():
    base = ", ".join(BASE_INGREDIENTS)
    extra = ", ".join(EXTRA_INGREDIENTS)
    return "1 lb (454 g) EACH: %s. Plus %s." % (base, extra)


def format_steps():
    numbered = ["%d. %s" % (n, step) for n, step in enumerate(STEPS, 1)]
    return "\n".join(numbered)


def format_numbered_block(label, entries):
    items = ["(%d) %s \u2014 %s." % (n, head, body)
             for n, (head, body) in enumerate(entries, 1)]
    return "%s: %s" % (label, " ".join(items))


class Recipe:
    """Owns the section order and renders the finished entry text."""

    def __init__(self):
        self.sections = [
            format_header(),
            format_ingredients(),
            format_steps(),
            format_numbered_block("VARIATIONS", VARIATIONS),
            format_numbered_block("TIPS", TIPS),
        ]

    def render(self):
        return "\n\n".join(self.sections)

    def write(self, path):
        text = self.render()
        out_dir = os.path.dirname(path)
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        os.chmod(path, 0o644)
        return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    Recipe().write(os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()

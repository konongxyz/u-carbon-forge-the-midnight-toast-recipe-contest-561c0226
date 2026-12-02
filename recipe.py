"""Midnight Toast entry: writes the recipe text to /output/entry.txt.

One slice of white bread, four ordinary pantry ingredients, one named
twist: a salty-sweet soy-honey glaze drizzled over hot peanut butter,
edges kept shatter-crisp. Butter counts as a pantry ingredient;
nothing else is added.
"""

import os

RECIPE = (
    "Midnight Soy-Honey Crunch Toast. "
    "Toast 1 slice white bread in 1 tsp butter until golden, "
    "2 minutes a side. "
    "Spread 1 tbsp peanut butter edge to edge while hot. "
    "Whisk 1 tsp honey with 1/2 tsp soy sauce; drizzle over in ribbons. "
    "The salty-sweet glaze melts in, the edges stay shatter-crisp. "
    "Eat it standing at the counter, still warm \u2014 "
    "sweet, salty, nutty, gone in four bites."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1-600 chars; this
    # recipe is 373 chars. Written fresh in the post-open session.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

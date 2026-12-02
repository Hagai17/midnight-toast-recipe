"""Midnight Toast — Salted Honey-Soy Toast.

Entry for make.fun bounty u-carbon-forge-the-midnight-toast-recipe-contest-561c0226
("The Midnight Toast Recipe Contest").

Writes the winning draft (D2 from candidates.md — it cleared the local
duel bar at 0.84 draft-first / 0.82 draft-second against five reconstructed
rival archetypes; see duels.md) to /output/entry.txt.

One slice of bread, four ordinary pantry ingredients, three minutes.
"""

import os

RECIPE = (
    "Salted Honey-Soy Toast\n"
    "One thick slice of white bread. You need: 1 tbsp salted butter, "
    "1 tbsp honey, 1/2 tsp soy sauce, 1 tsp toasted sesame seeds.\n"
    "Melt the butter in a pan and fry the bread until both sides are crisp "
    "and golden. Stir the honey and soy sauce together, then drizzle it over "
    "the hot toast \u2014 it turns glossy and smells like salted caramel. "
    "Shower over the sesame seeds. Sweet, salty, nutty and crackling at the "
    "edges: the kissaten toast you dream about at 2 a.m., made in four minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()

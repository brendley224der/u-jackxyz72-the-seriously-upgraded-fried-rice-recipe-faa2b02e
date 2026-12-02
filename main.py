#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun entry (program/v1).

Writes one complete fried rice recipe to /output/entry.txt.
Pure standard library only.

Revision history
----------------
v1: first draft — burnt-honey chilli-crisp fried rice. Complete on all five
judge criteria (sauce, protein, veg, egg, aromatics; steps with times and
heat; two variations; three tips) but 1171 characters, over the 1000-char
gate, and the egg step wasted a pan move (scramble, remove, return).
v2: second pass — cut 200 characters to fit the gate; egg now scrambles in
the same wok and the rice goes straight in (no remove/return); honey moved
into the sauce so one pour round the wok edge caramelises it; steps and tips
tightened without dropping any required element.
"""
import os

RECIPE = """Burnt-Honey Chilli-Crisp Fried Rice (serves 2)

Sauce: 1 tbsp light soy, 1 tsp dark soy, 1 tsp oyster sauce, 1 tsp rice vinegar, 1/2 tsp sesame oil, 1 tsp honey.
Protein: 150g chicken thigh, diced. Veg: 80g peas, 2 spring onions, 1 carrot, diced. Egg: 2. Aromatics: 3 garlic cloves, sliced; 1 tsp ginger; 1 tbsp chilli crisp.

1. 300g cold day-old rice, clumps broken. Mix the sauce.
2. Wok smoking hot on highest heat, 1 tbsp oil; fry chicken 2 min till golden, push aside.
3. Garlic and ginger 20 sec, then eggs in, scramble 30 sec.
4. Rice in, press flat, leave 2 min untouched to char the base, then toss.
5. Sauce round the wok edge; toss 1 min as the honey caramelises.
6. Peas and carrot in, toss 1 min. Off heat, chilli crisp and spring onions in.

Variations: prawns + lime zest; smoked tofu + mushrooms.
Tips: (1) cold day-old rice only — fresh rice clumps. (2) wok smoking hot; let the rice sit still to char. (3) sauce round the wok edge, so it sizzles, never soaks in.
"""


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

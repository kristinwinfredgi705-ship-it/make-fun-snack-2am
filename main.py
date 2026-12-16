"""Write the 2 AM three-ingredient snack recipe to the output directory.

Deterministic and offline: the recipe is fixed below and the only effect
is writing entry.txt, creating the output folder if needed.
"""

import os

ENTRY = """Fridge-Light Nachos (3 ingredients, 2 minutes)
Exactly 3: 2 handfuls tortilla chips, 1 handful shredded cheddar, hot sauce.
1. In the wide bowl you will eat from, layer half the chips, half the cheese, then repeat — no chip stays dry at the bottom.
2. Microwave 60 seconds; if the centre is still shreddy, 15 more. Stop when molten and stretchy, before chips go limp.
3. Rest 30 seconds, shake 6-8 dashes of hot sauce over it in a zigzag.
Eat with your fingers: salty crunch, molten cheese pull, sharp heat. No pan, no plate, one bowl to rinse — the 2 AM craving, solved.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

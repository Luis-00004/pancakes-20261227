#!/usr/bin/env python3
"""One-line recipe for the perfect pancakes (make.fun entry).

The trick: cornstarch tenderises the crumb, and ice-cold soda water is
folded in last with no rest, so its bubbles survive into the pan instead
of fizzing away while the batter sits.
"""

import os

LINE = (
    "Mix 250g flour, 25g cornstarch, 2tsp baking powder, ½tsp soda, "
    "1tbsp sugar, salt, 300ml buttermilk, 1 egg, 30g butter; "
    "fold 60ml ice soda last, no rest, medium pan, flip when bubbles pop, 1 min."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200  # kit gate: 1-200 characters
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()

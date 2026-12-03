#!/usr/bin/env python3
"""Midnight Honey-Butter Crunch Toast — make.fun entry.

Writes one fixed toast recipe to /output/entry.txt.
Pure Python standard library, deterministic, no network, no input.
"""

import os

RECIPE = """Midnight Honey-Butter Crunch Toast

One thick slice of white bread, toasted until golden at the edges. Spread generously with salted butter while it is still hot, so it melts deep into the crumb. Drizzle with runny honey, then a pinch of chilli flakes and a light dusting of cinnamon.

Sweet, salty, warm and just a little fiery — the honey turns sticky, the chilli wakes the whole thing up, and the cinnamon makes it smell like a bakery at midnight. Eat at once, still warm, standing over the sink."""


def main():
    # Gate guard: the sealed scorer only accepts 1-600 characters of
    # non-whitespace UTF-8 text. Fail loudly here instead of writing
    # an entry that could never be judged.
    if not 1 <= len(RECIPE) <= 600 or not RECIPE.strip():
        raise SystemExit("recipe fails the 1-600 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

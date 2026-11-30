#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line: raw instant noodles on ice cream.

The defense: crushed raw instant noodles over vanilla ice cream. The salty
crunch against the cold cream is the whole argument -- the packet snack of
childhood, dressed up, and one spoonful later the crunch melts into silk.
Pure Python stdlib: main.py writes the one line to /output/entry.txt
(1-199 characters, one line) and reads it back to confirm what landed.
"""

import os

ENTRY = "Crushed raw instant noodles over vanilla ice cream: salty crunch against cold cream \u2014 the childhood snack I stole from the packet, all dressed up \u2014 one spoonful later the crunch melts into silk."


def main():
    line = ENTRY
    if not 1 <= len(line) <= 199:
        raise SystemExit("entry line must be 1-199 characters")
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # Read it back: the gate reads this exact file, so confirm what landed.
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    if content != line + "\n":
        raise SystemExit("entry.txt does not match the entry line")
    if content.count("\n") != 1:
        raise SystemExit("entry.txt must hold exactly one line")


if __name__ == "__main__":
    main()

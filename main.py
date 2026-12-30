#!/usr/bin/env python3
"""Your Keys Locked Themselves Inside - One-Sentence Excuse.

Writes the single sentence the keys would say for locking themselves
inside, to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry \u2014 the door slammed, the latch clicked, and I stayed inside, "
    "because after six years in your coat pocket next to a dead battery "
    "and a mint from 2019, I deserve a day off."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

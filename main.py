#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry (program/v1).

Writes exactly one funny sentence, at most 200 characters, giving an
excuse for why a game studio has delayed its biggest game yet again,
to /output/entry.txt and nothing else.
"""

import os

# The joke blames the delay on the NPCs — and hands them a union card.
ENTRY = "We must delay the game: the NPCs formed a union, and their first demand is a four-day work week and dental."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

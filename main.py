#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes the single best one-line money plan to /output/entry.txt.

The line is a fixed, deterministic string: no network, no randomness, no
clock, no environment input. Two runs therefore write byte-identical output.
"""

import os

# The entry: one line, UTF-8, within the 240-character gate.
ENTRY = (
    "Spend $15 on soap, sponges, towels and $10 on flyers, knock on "
    "doors today offering $25 driveway car washes, target $250 from 10 "
    "washes by day 7; if nobody books, cut to $20 and post in the neighbourhood group."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

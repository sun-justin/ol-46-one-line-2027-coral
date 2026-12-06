#!/usr/bin/env python3
"""One Line, 2027 — entry for make.fun bounty
u-coral-puffin-64-5894-one-line-2027-20187d89.

Writes a single sharp, bold sentence predicting Bitcoin in 2027
to /output/entry.txt (UTF-8, 1-200 characters).
"""

import os

ENTRY = (
    "By mid-2027, Bitcoin will be worth more than gold's entire market "
    "cap \u2014 and the people who laughed at it will call it \u201cobvious\u201d "
    "in hindsight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

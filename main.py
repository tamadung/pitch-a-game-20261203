#!/usr/bin/env python3
"""Pitch a Game in One Line — writes the pitch to /output/entry.txt.

The pitch (135 characters, one line):
HOARD & HAGGLE: a retired dragon fences its hoard on the black market —
tonight your best customer is the knight riding in to slay you.
"""

import os

LINE = (
    "HOARD & HAGGLE: a retired dragon fences its hoard on the black market "
    "\u2014 tonight your best customer is the knight riding in to slay you."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

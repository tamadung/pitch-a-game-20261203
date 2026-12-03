#!/usr/bin/env python3
"""Pitch a Game in One Line — writes the pitch to /output/entry.txt.

The pitch (135 characters, one line):
HOARD & HAGGLE: a retired dragon fences its hoard on the black market —
tonight your best customer is the knight riding in to slay you.

Why 135 chars: the bounty gate requires a pitch of 1-140 characters, so the
line is kept just under the 140-char ceiling (5 chars of headroom) while
staying a single complete sentence — any future edit must keep it inside
that 1-140 range, which the guard in main() enforces before writing.
"""

import os

LINE = (
    "HOARD & HAGGLE: a retired dragon fences its hoard on the black market "
    "\u2014 tonight your best customer is the knight riding in to slay you."
)


def main():
    # Gate: the pitch must be a single line of 1-140 characters.
    # Fail loudly here so a future edit cannot silently break the gate.
    assert 1 <= len(LINE) <= 140, f"pitch line is {len(LINE)} chars, must be 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

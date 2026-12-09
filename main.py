#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun program/v1 entry.

Writes a single line (<=200 chars) describing Matt's black-and-white
tuxedo cat to /output/entry.txt. Pure stdlib.

Revision: the first draft (160 chars) said the cat "steals my chair every
night at 4 a.m. and then stares at me like I am the intruder" — wordy and
flat. The revised line (153 chars) swaps "steals" for "claims" and "stares"
for "glares", and contracts "I am" to "I'm": the same 4 a.m. chair crime,
tighter and funnier, with the exact marks (white face stripe, black spot on
the pink nose) that make this cat unmistakable.
"""

import os

LINE = (
    "My tuxedo cat \u2014 white stripe down his face, black spot on his pink "
    "nose \u2014 claims my chair at 4 a.m. every night, then glares at me "
    "like I'm the intruder."
)


def main():
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip() == LINE and "\n" not in LINE, "must be a single line"
    assert all(ord(ch) >= 32 for ch in LINE), "no control characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Round-trip check: what was written is exactly the line, one line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE + "\n"


if __name__ == "__main__":
    main()

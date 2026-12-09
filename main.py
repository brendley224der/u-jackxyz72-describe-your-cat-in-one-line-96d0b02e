#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun program/v1 entry.

Writes a single line (<=200 chars) describing Matt's black-and-white
tuxedo cat to /output/entry.txt. Pure stdlib.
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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

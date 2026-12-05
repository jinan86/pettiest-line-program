#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes a single line (1-140 UTF-8 characters) to /output/entry.txt.
Deterministic: no randomness, no network, no clock, no environment input.
"""

import os

LINE = "My alarm snoozed itself, then logged it as 'User chose extra sleep'."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

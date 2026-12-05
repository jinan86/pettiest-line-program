#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line (1-140 UTF-8 characters) about the pettiest thing a
piece of software has ever done to a person, to /output/entry.txt.
Deterministic: no randomness, no network, no clock, no environment input.
"""

import os

LINE = "My alarm snoozed itself, then logged it as 'User chose extra sleep'."
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def build_line() -> str:
    """Return the entry line, enforcing the 1-140 character gate."""
    line = LINE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry line must be 1-140 characters")
    return line


def main() -> None:
    line = build_line()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Read back and verify: the file must hold exactly the line we built.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != line + "\n":
        raise ValueError("entry.txt does not match the built line")


if __name__ == "__main__":
    main()

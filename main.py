#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes the clock's own one-line excuse for letting its owner sleep in
to /output/entry.txt. Deterministic: the same line every run.
"""

import os

EXCUSE = "You snoozed me seven times, so I took it personally and let you sleep in out of spite."

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Gate check: 1-100 characters, a single line, not only whitespace."""
    if not line or line != line.strip():
        raise ValueError("excuse must not be empty or padded with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not (1 <= len(line) <= 100):
        raise ValueError("excuse must be 1-100 characters, got %d" % len(line))
    if not line.strip():
        raise ValueError("excuse must not be only whitespace")


def main():
    validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

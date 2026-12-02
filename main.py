#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one sharp, funny sentence arguing an unpopular food opinion to
/output/entry.txt. Pure stdlib, deterministic.
"""

import os

LINE = "Salting food before tasting it isn't seasoning, it's telling the cook they failed before dinner."

OUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def write_entry(line):
    # Gate: the entry must be 1-180 characters, a single sentence.
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-180 characters"
    assert line.count(".") == 1 and line.endswith("."), "entry must be one sentence"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


def main():
    write_entry(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (one line, <=160 chars) to /output/entry.txt.
"""
import os
import sys

LINE = (
    "I entered a $2 make.fun bounty — first place pays $1 for real code, "
    "graded the same day — and one paid commit beat a hundred free "
    "tutorials."
)


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"line must be 1-160 chars, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"({len(line)} chars)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

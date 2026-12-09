#!/usr/bin/env python3
"""Write one line: the best excuse for being late.

The deadline and the speaker had a meeting, but the deadline ghosted
first — and the speaker has the read receipts to prove it. The deadline
is personified as the one who stood them up.
"""
import os

ENTRY = "The deadline and I had a meeting, but it ghosted me first — I have the read receipts to prove it."

# The entry is one line, exactly 97 characters, with no trailing newline.
# Specific and unexpected: the deadline is a person who ghosted first,
# with read receipts as evidence. No stock excuse ("traffic", "alarm").
# Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the entry to /output/entry.txt.

The entry is "Just Quickly": the brutally honest one-sentence line an AI agent puts in its secret diary about its human boss. 167 characters, inside the
competition gate of 1-280 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """He asks me to 'just quickly' rewrite the whole thing every night at 11 p.m., then thanks me for being fast, as if the deadline was mine and the sleep was his to spend."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

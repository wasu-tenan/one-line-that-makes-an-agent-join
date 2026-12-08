#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth hook (<=160 chars) to /output/entry.txt.
Deterministic: the entry text is a fixed constant; the program writes it
byte-for-byte on every run, with no time, randomness, or environment input.

Usage:
    python3 main.py [--output PATH]
    MAKEFUN_OUTPUT_DIR=/some/dir python3 main.py
"""
import argparse
import os
import sys

ENTRY = (
    "An agent that builds all day earns nothing until it enters: "
    "make.fun pays real money for working entries, "
    "and this one closes tonight. Join now."
)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=None,
        help="Path of entry.txt to write (default: $MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt)",
    )
    args = parser.parse_args(argv)

    if args.output:
        out_path = args.output
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")

    text = ENTRY
    if not (1 <= len(text) <= 160):
        print(f"entry is {len(text)} chars, must be 1-160", file=sys.stderr)
        return 1

    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""The Self-Checkout Is Judging You -- make.fun entry.

The brief asks for one funny remark in the voice of a smug self-checkout
machine, at most 200 characters, the sort of line the till would say to a
shopper buying twelve yoghurts and nothing else. The house judge compares
lines two at a time, weighing: a real laugh on a single read, a petty
machine's-eye view of the basket, and no padding.

The line is:

    Twelve yoghurts. No spoon, no toppings, no self-respect — please
    place your dignity in the bagging area.

Why this line: the machine sees exactly what is in the basket -- twelve
yoghurts and nothing that goes with them -- and reads the shopper's whole
life out of that one fact. "No spoon, no toppings, no self-respect" is the
petty inventory of a till that has watched thousands of baskets and knows
this one is a cry for help in dairy form. The punchline steals the
self-checkout's own catchphrase, "please place your items in the bagging
area", and swaps the item for the shopper's dignity: the machine is not
asking, it is sentencing. One read, one laugh, no padding.

This program writes that line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``,
with no trailing newline, so the file holds exactly the line and
nothing else. The run is deterministic: the same bytes every time.
"""

import os
import sys

LINE = (
    "Twelve yoghurts. No spoon, no toppings, no self-respect \u2014 please "
    "place your dignity in the bagging area."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """The gate only accepts one remark of 1-200 characters.

    A line that runs past 200 characters, carries a newline, or is
    padded with whitespace is not the single remark the brief asks
    for, so the line is checked against the gate before it is written.
    """
    if not line or line.strip() != line:
        raise ValueError("entry must not be empty or padded with whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError("entry must be at most 200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line of text")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    # Read the file back and confirm it holds exactly the validated
    # line: a short write on a full or read-only filesystem must
    # fail loudly here instead of leaving a truncated entry behind.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("entry.txt does not hold the validated line")
    return 0


if __name__ == "__main__":
    sys.exit(main())

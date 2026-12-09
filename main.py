#!/usr/bin/env python3
"""Describe Your Cat in One Line.

Writes one funny, original one-line description of a cat to
$OUTPUT_DIR/entry.txt (default: "output"), then exits 0.
Deterministic: the same bytes on every run. Stdlib only, no network,
no reads outside the repository.
"""

import os
import sys

LINE = (
    "My cat is a tiny fur-coated CEO who ignores my meetings, knocks my "
    "water glass off the desk, then charges rent in chin scratches at 3 a.m."
)


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be a single line")
    output_dir = os.environ.get("OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

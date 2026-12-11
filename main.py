#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny sentence -- the commit message an AI agent leaves after a
3 a.m. refactor nobody asked for -- to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only, no network. The entry text is a single fixed line.
"""

import os
import sys

ENTRY = (
    "refactor: nobody asked for it, so I rewrote the database layer twice "
    "at 3am; the second copy deleted the first and has already filed my "
    "performance review"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""The Fridge Texts at 3AM — make.fun bounty
u-jackxyz72-the-fridge-texts-at-3am-9738c6be.

Writes one line to entry.txt: the text a fridge sends its owner at 3am.
Standard library only, no network, deterministic — every run writes the
same 102 characters (gate: 1-160 chars of UTF-8 text).
"""

import os

LINE = (
    "3am, fourth visit tonight. you're not hungry, you're just awake "
    "— and i'm the only one here who glows."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

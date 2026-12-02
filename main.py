#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun bounty entry.

Writes a single original sales line (at most 199 characters) to
/output/entry.txt, the one line that gets a vampire to buy sunscreen.
"""

import os

LINE = (
    "Six centuries undead, and you're still letting the sun win? "
    "SPF 100 — eat brunch in daylight for once, "
    "instead of becoming the main course."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one cat out-of-office auto-reply line to entry.txt."""

import os

LINE = (
    "Auto-reply from the cat: my human is on vacation, I'm in charge, "
    "your email has been sat on and silently judged, and answers go "
    "out at 3 a.m. via hallway screaming."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

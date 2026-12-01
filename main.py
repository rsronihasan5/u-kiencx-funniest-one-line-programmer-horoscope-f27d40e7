#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope -- entry program.

Writes exactly one horoscope line to /output/entry.txt.
Deterministic, Python stdlib only, no network, no secrets.
The gate is validated inside the program: the line must be
1-159 characters (code points), not only whitespace.
"""

import os
import sys

ENTRY = (
    "Leo, this week a stranger will praise your code \u2014 it will be you, "
    "at 3 a.m., reading your own comment you wrote in March and no longer "
    "understanding it."
)

MIN_CHARS = 1
MAX_CHARS = 159


def main() -> int:
    text = ENTRY
    n = len(text)  # characters = Unicode code points
    if not MIN_CHARS <= n <= MAX_CHARS:
        print(
            "error: entry is %d characters, must be %d-%d"
            % (n, MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline: the line is the whole entry
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

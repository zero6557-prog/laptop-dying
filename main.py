#!/usr/bin/env python3
"""One-line entry: the funniest thing a laptop says before dying.

The program writes a single line to /output/entry.txt.
"""

import os

LINE = "Tell the charger... it was never about the cable. It was about the distance."


def main():
    # Gate: the entry must be 1-120 characters of non-whitespace text.
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

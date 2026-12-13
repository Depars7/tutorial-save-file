#!/usr/bin/env python3
"""Writes one product review of being human to entry.txt.

Framed as a game review: an overlong tutorial, controls that shift
mid-play, and a save file stored in the least reliable hardware.
"""
import os

LINE = (
    "Being human: the tutorial is 18 years, the controls change at 30, "
    "and nobody tells you the save file is your knees. ★★☆☆☆"
)


def main():
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

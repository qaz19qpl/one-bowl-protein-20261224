#!/usr/bin/env python3
"""Write a one-line five-minute high-protein snack bowl recipe."""

import os
import sys

ENTRY = (
    "Flake canned tuna into Greek yogurt with lemon zest, Dijon, finely "
    "diced celery, red onion, capers and dill; pile onto cucumber rounds, "
    "shower with chili crisp."
)


def main() -> int:
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())

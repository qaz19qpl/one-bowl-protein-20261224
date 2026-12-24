#!/usr/bin/env python3
"""Write a one-line five-minute high-protein snack bowl recipe."""

import os
import sys

ENTRY = (
    "Flake canned tuna into Greek yogurt with lemon zest, Dijon, finely "
    "diced celery, red onion, capers and dill; pile onto cucumber rounds, "
    "shower with chili crisp."
)


MAX_CHARS = 180


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry text is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry text is {len(text)} chars, exceeds {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())

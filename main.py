#!/usr/bin/env python3
"""Write one short funny midnight text from a pillow."""

import os
from pathlib import Path

ENTRY = (
    "12:00 a.m.: your drool connected three continents on me and is "
    "eyeing Antarctica. Flip me over; I refuse to be your atlas."
)
MAX_CHARS = 140


def main() -> None:
    if len(ENTRY) > MAX_CHARS or "\n" in ENTRY:
        raise ValueError("entry must be one line of at most 140 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

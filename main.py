#!/usr/bin/env python3
"""Write one short funny midnight text from a pillow."""

import os
from pathlib import Path

ENTRY = (
    "Midnight update: your drool has connected three continents "
    "on me and is now claiming the fourth."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

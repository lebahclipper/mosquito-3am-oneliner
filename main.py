#!/usr/bin/env python3
"""Write the mosquito's one line to the make.fun output directory."""

import os
from pathlib import Path

LINE = (
    "3:07 a.m.: I hid by the leaning bookshelf, bit your left cheek, "
    "and let your slap take the blame."
)


def validated_line() -> str:
    """Return the entry only if it satisfies the one-line length gate."""
    if "\n" in LINE or not 1 <= len(LINE) <= 100:
        raise ValueError("entry must be a single line of 1-100 characters")
    return LINE


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(validated_line(), encoding="utf-8")


if __name__ == "__main__":
    main()

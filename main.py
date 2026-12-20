#!/usr/bin/env python3
"""Write Santa's twelve-word cookie note to the competition output directory.

The note lives in the sibling ``entry.txt`` so the artifact has a single
source of truth. Output is byte-for-byte identical on every run.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def read_note() -> str:
    """Return the note text from the sibling entry.txt (UTF-8)."""
    with open(os.path.join(HERE, "entry.txt"), "r", encoding="utf-8") as f:
        return f.read()


def output_dir() -> str:
    """Competition output dir: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    dest = output_dir()
    os.makedirs(dest, exist_ok=True)
    with open(os.path.join(dest, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(read_note())


if __name__ == "__main__":
    main()

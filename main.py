#!/usr/bin/env python3
"""Would Beg Again — a dog's one-line Yelp review of living with its human.

Writes the review to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to
/output/entry.txt when the environment variable is not set.
"""

import hashlib
import os
import sys
from pathlib import Path

LINE = (
    "★★★★☆ — Chef serves me the same brown biscuits daily, calls his own "
    "dinner a tasting menu, then 'accidentally' drops one meatball every "
    "Sunday. Would beg again."
)


def check_gate(text):
    """The competition gate: exactly one line of 1-199 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-199")


def cross_check_beside():
    """If an entry.txt sits next to this script, it must match LINE."""
    beside = Path(__file__).resolve().parent / "entry.txt"
    if beside.is_file():
        on_disk = beside.read_text(encoding="utf-8")
        if on_disk != LINE:
            raise ValueError("entry.txt beside main.py does not match LINE")


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> int:
    check_gate(LINE)
    cross_check_beside()
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    written = target.read_bytes()
    if written != LINE.encode("utf-8"):
        raise ValueError("written bytes do not match the entry line")
    digest = hashlib.sha256(written).hexdigest()
    print(f"{target} sha256={digest} chars={len(LINE)} bytes={len(written)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

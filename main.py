#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Entry for make.fun bounty u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.

A cat reviews nine years of its human's life choices: four jobs, three
girlfriends, two apartments -- and one sunbeam. The sunbeam stayed.

Deterministic, no network: writes the single review line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), reads it back
and verifies it matches exactly, exiting non-zero on any mismatch.
"""

import os
import sys

LINE = (
    "I have lived with him for nine years. He has had four jobs, "
    "three girlfriends, two apartments, and one sunbeam. The sunbeam stayed."
)


def verify(path: str) -> bool:
    """Read entry.txt back and confirm it is exactly one clean line.

    Returns True only when the file holds LINE plus a single trailing
    newline, with no extra whitespace, no extra lines and no non-ASCII.
    """
    with open(path, encoding="utf-8") as f:
        back = f.read()
    if back != LINE + "\n":
        print("verification failed: entry.txt does not match LINE", file=sys.stderr)
        return False
    if not LINE.isascii():
        print("verification failed: LINE is not ASCII", file=sys.stderr)
        return False
    if len(LINE) < 1 or len(LINE) > 199:
        print(f"verification failed: length {len(LINE)} out of range", file=sys.stderr)
        return False
    return True


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR is a directory; entry.txt lives inside it.
    path = out_dir if out_dir.endswith(".txt") else os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    if not verify(path):
        return 1
    print(f"wrote {len(LINE)}-character review to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

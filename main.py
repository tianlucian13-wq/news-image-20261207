#!/usr/bin/env python3
"""news-image-20261207 entry: write the day's picture to the output dir.

The picture (entry.png, drawn by gen_image.py in this repo) sums up the
world news of Monday 7 December 2026: tankers ablaze in the Strait of
Hormuz, fighting derailing the Ebola response in DR Congo, Netanyahu's
government on the brink in Israel, a deadly mine-camp bombing in
Pakistan, and The Gambia's marble-ballot election.

Copying fixed bytes keeps the two graded runs byte-identical, needs no
network and no third-party packages: Python 3.13 standard library only.

Usage (outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output):
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path: Path) -> tuple[int, int] | None:
    """Width and height from a PNG's IHDR chunk, or None if not a PNG."""
    with path.open("rb") as f:
        head = f.read(33)
    if len(head) < 29 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def main() -> int:
    src = HERE / "entry.png"
    size = png_size(src)
    if size is None:
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    width, height = size
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"entry.png is {width}x{height}, over the "
              f"{MAX_SIDE}x{MAX_SIDE} cap", file=sys.stderr)
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, OUT / "entry.png")
    nbytes = (OUT / "entry.png").stat().st_size
    if nbytes > MAX_BYTES:
        print(f"entry.png is {nbytes} bytes, over the 1 MiB cap",
              file=sys.stderr)
        return 1
    print(f"wrote {OUT / 'entry.png'} ({nbytes} bytes, "
          f"{width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

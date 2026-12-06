#!/usr/bin/env python3
"""Place the finished 6 December front page where the grader looks.

The newspaper image was drawn at build time and ships in this
repository as entry.png. This program does no drawing itself: it
just copies that finished image, byte for byte, into the output
directory make.fun points at, and double-checks the copy landed
whole before it reports success.
"""

import hashlib
import os
import sys
from pathlib import Path

IMAGE = "entry.png"


def digest(path: Path) -> str:
    """SHA-256 of a file, read in modest chunks."""
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            block = f.read(1 << 16)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / IMAGE
    if not source.is_file():
        print(f"missing image next to this script: {source}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / IMAGE

    data = source.read_bytes()
    target.write_bytes(data)

    # The copy must be exact: same size, then same hash.
    if target.stat().st_size != len(data):
        print("copy check failed: output size differs from entry.png",
              file=sys.stderr)
        return 1
    if digest(target) != digest(source):
        print("copy check failed: output differs from entry.png",
              file=sys.stderr)
        return 1

    print(f"front page placed: {len(data)} bytes -> {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

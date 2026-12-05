#!/usr/bin/env python3
"""Rapid BTC Call Sprint — make.fun entry.

Writes one line calling where the Bitcoin price goes next, after the drop
below $46,000: a reclaim of $48,000 within 72 hours, on the read that a
15% flush wiping out leveraged longs is capitulation, and capitulation
bottoms bounce first.

Python 3.13 standard library only, no network access. Deterministic: the
entry text is a constant, so every run produces byte-identical output.
"""

import os
import sys

ENTRY = (
    "Bitcoin reclaims $48,000 within 72 hours — a 15% flush that wiped "
    "out leveraged longs is capitulation, and capitulation bottoms bounce "
    "first."
)


def validate_entry(text: str) -> str:
    """Validate the entry against the platform gate before writing.

    Gate: 1-160 characters, not only whitespace, UTF-8 text. The gate
    mirrors the sealed scorer: entry.txt must be a single committed call,
    so a length or whitespace failure here stops the run before anything
    is written. Raises ValueError with a clear message when it fails.
    """
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length {len(text)} outside 1-160 gate")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    return text


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        line = validate_entry(ENTRY)
    except ValueError as exc:
        print(f"entry rejected: {exc}", file=sys.stderr)
        return 1
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read-back check: the written file must be exactly the validated line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        print("entry.txt does not match validated entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

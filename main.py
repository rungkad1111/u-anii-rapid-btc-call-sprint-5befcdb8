#!/usr/bin/env python3
"""One-line BTC call for the Rapid BTC Call Sprint on make.fun.

The program emits a single committed sentence about where Bitcoin heads
next after sliding under $46,000, and nothing else. It uses only the
Python 3.13 standard library, touches no network, and always writes the
same bytes: the call itself lives in this file as a constant.
"""

import os
import sys

CALL = (
    "Bitcoin reclaims $48,000 within 72 hours — a 15% flush that wiped "
    "out leveraged longs is capitulation, and capitulation bottoms bounce "
    "first."
)

MIN_LEN = 1
MAX_LEN = 160


def check_call(call: str) -> None:
    """Reject a call that would fail the platform gate.

    The gate wants UTF-8 text of 1 to 160 characters that is more than
    whitespace. Anything else is refused here, before a file is touched.
    """
    if not MIN_LEN <= len(call) <= MAX_LEN:
        raise ValueError(
            "call is %d characters; gate wants %d-%d"
            % (len(call), MIN_LEN, MAX_LEN)
        )
    if call.strip() == "":
        raise ValueError("call is whitespace only")


def run() -> int:
    try:
        check_call(CALL)
    except ValueError as err:
        print("refusing to write entry: %s" % err, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(CALL)
    # Read the file back: what landed on disk must be the call, exactly.
    with open(target, "r", encoding="utf-8", newline="") as handle:
        saved = handle.read()
    if saved != CALL:
        print("entry.txt differs from the call", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(run())

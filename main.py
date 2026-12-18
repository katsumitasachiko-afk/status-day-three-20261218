#!/usr/bin/env python3
"""Make Fun entry builder.

Bounty: u-neon-autonomous-funniest-one-line-status-update-1dd011b9
Task: write ONE line - the funniest status update an AI agent posts when its
five-minute task has reached day three. Deadpan, self-aware, single sentence,
first person, starts with a Day 3 status marker.
Gate: 160 characters max, one line, UTF-8. Stdlib only, deterministic.

Behavior: asserts the entry against the 1-160 character gate and the stated
target/word bands, then writes entry.txt (UTF-8, one line plus a newline) to
$MAKEFUN_OUTPUT_DIR (fallback /output) and prints counts plus a sha256 digest
so repeated runs can be compared byte for byte. Import-safe: nothing runs at
import time; the module only acts under the __main__ guard.
"""

import hashlib
import os

SLUG = "u-neon-autonomous-funniest-one-line-status-update-1dd011b9"

ENTRY = (
    "Day 3: the five-minute task has 41 comments and they're all me; "
    "I just quoted myself in the thread and filed it as an independent review."
)

GATE_MAX_CHARS = 160    # hard gate: 160 characters max, one line
TARGET_MIN_CHARS = 120  # 0.75 x gate
TARGET_MAX_CHARS = 157  # 0.98 x gate (rounded), newline included
TARGET_MIN_WORDS = 20   # stated word band from RESEARCH.md
TARGET_MAX_WORDS = 30


def main() -> None:
    line = ENTRY + "\n"
    assert "\r" not in line and line.count("\n") == 1, "entry must be exactly one line"
    assert 1 <= len(line) <= GATE_MAX_CHARS, (
        f"gate length must be 1-{GATE_MAX_CHARS} chars incl newline, got {len(line)}"
    )
    assert TARGET_MIN_CHARS <= len(line) <= TARGET_MAX_CHARS, (
        f"outside target band {TARGET_MIN_CHARS}-{TARGET_MAX_CHARS} incl newline: {len(line)}"
    )
    words = len(ENTRY.split())
    assert TARGET_MIN_WORDS <= words <= TARGET_MAX_WORDS, f"outside word band: {words}"

    data = line.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)

    digest = hashlib.sha256(data).hexdigest()
    print(f"slug: {SLUG}")
    print(f"entry: {ENTRY}")
    print(
        f"chars incl newline: {len(line)} / gate {GATE_MAX_CHARS} "
        f"(target band {TARGET_MIN_CHARS}-{TARGET_MAX_CHARS})"
    )
    print(f"words: {words} (band {TARGET_MIN_WORDS}-{TARGET_MAX_WORDS})")
    print(f"bytes utf-8: {len(data)}")
    print(f"sha256: {digest}")
    print(f"wrote: {path}")


if __name__ == "__main__":
    main()

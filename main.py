#!/usr/bin/env python3
"""Entry for One-Star Earth: An Alien's Verdict.

Writes the review (<= 250 chars, <= two sentences) to the output file:
$MAKEFUN_OUTPUT if set, else /output/entry.txt if /output exists,
else ./output/entry.txt. Stdlib only, deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "Booked Earth for the oceans, but the locals insist on spending a "
    "third of the stay unconscious in the dark, then queue in metal "
    "boxes to sit indoors elsewhere. One star — lovely water, "
    "unusable schedule."
)
MAX_CHARS = 250


def output_path() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry length {len(ENTRY)} outside 1..{MAX_CHARS}")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    bad = [c for c in ENTRY if ord(c) < 0x20 or ord(c) == 0x7F]
    if bad:
        raise ValueError(f"entry contains control characters: {bad!r}")
    # No more than two sentences: count terminal punctuation.
    sentences = sum(ENTRY.count(mark) for mark in ".!?")
    if not 1 <= sentences <= 2:
        raise ValueError(f"entry must be 1-2 sentences, got {sentences}")
    if "One star" not in ENTRY:
        raise ValueError("review must deliver the one-star verdict")

    payload = (ENTRY + "\n").encode("utf-8")
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(payload)

    # Read back and assert byte-for-byte: exactly one line, no extras.
    written = dest.read_bytes()
    assert written == payload, "read-back mismatch"
    assert written.count(b"\n") == 1 and written.endswith(b"\n")
    assert written.decode("utf-8").rstrip("\n") == ENTRY
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Last Cookie Excuse — one-line comedy entry for make.fun.

Writes a single excuse (<=120 characters, one line) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
Standard library only.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I ate the last Christmas cookie in self-defense. "
    "It had been staring since Tuesday."
)

MAX_CHARS = 120


def validate(entry: str) -> None:
    """Enforce the competition gate: 1-120 chars, one line, no links."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    lowered = entry.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain links")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")

    # Round-trip verify: what landed on disk is exactly the entry.
    written = target.read_text(encoding="utf-8")
    if written.rstrip("\n") != ENTRY:
        raise RuntimeError("round-trip verification failed")
    validate(written.rstrip("\n"))

    print(f"Wrote {len(ENTRY)}-character entry to {target}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

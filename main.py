#!/usr/bin/env python3
"""Rated for Drizzle — one-sentence entry.

Writes the exact entry text to ``entry.txt`` inside ``OUTPUT_DIR``
(default ``/output``), with no trailing newline. Deterministic:
no randomness, no network, no timestamps.
"""

import os
import sys
from pathlib import Path

ENTRY = "Technically I'm rated for drizzle, and that gust outside your 9 a.m. meeting was a sideways hurricane, so I did what any responsible umbrella would do and turned into a satellite dish."
MAX_CHARS = 200


def validate(entry: str) -> str | None:
    """Return an error message if the entry breaks a rule, else None."""
    if not entry or entry != entry.strip():
        return "entry must be non-empty with no surrounding whitespace"
    if "\n" in entry or "\r" in entry:
        return "entry must be a single line"
    if len(entry) > MAX_CHARS:
        return f"entry is {len(entry)} chars, max is {MAX_CHARS}"
    if entry[-1] not in ".!?":
        return "entry must end with terminal punctuation"
    return None


def main() -> int:
    error = validate(ENTRY)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="")
    print(f"wrote {output_dir / 'entry.txt'} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

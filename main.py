#!/usr/bin/env python3
"""Rated for Drizzle — one-sentence entry.

Writes the exact entry text to ``entry.txt`` inside ``OUTPUT_DIR``
(default ``/output``), with no trailing newline. Deterministic:
no randomness, no network, no timestamps.
"""

import os
import sys
import tempfile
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
    if output_dir.is_file():
        print(f"error: OUTPUT_DIR {output_dir} is an existing file, not a directory", file=sys.stderr)
        return 1
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Atomic write: stage in the same directory, then rename over the target,
    # so an interrupted run never leaves a truncated entry.txt behind.
    fd, tmp_name = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as tmp:
            tmp.write(ENTRY)
        # mkstemp creates the file mode 0600 and os.replace preserves it,
        # which would leave entry.txt unreadable to the grader; make it
        # world-readable before the atomic rename.
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise
    print(f"wrote {target} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

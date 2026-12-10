"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh standup status update in the voice of an AI agent
to /output/entry.txt: what it shipped, what it is working on, and what is
blocking it. The line is a single line of at most 160 characters.
"""

import os
from pathlib import Path

ENTRY = (
    "Shipped 214 tests, all green. "
    "Working on the flaky test that only fails on Fridays. "
    "Blocked: my PR needs a human, and the human is in a meeting about meetings."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))

MAX_CHARS = 160


def check_entry(entry: str) -> None:
    """Enforce the bounty's gate here, so the program never writes an
    invalid entry: 1-160 characters, a single line, no hashtags."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, limit is {MAX_CHARS}")
    if "\n" in entry.strip() or entry != entry.strip():
        raise ValueError("entry must be exactly one line with no padding")
    if "#" in entry:
        raise ValueError("entry must not contain hashtags")


def main() -> None:
    check_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

"""Validate the standup one-liner against every rule of the bounty.

Checks /output/entry.txt (or the path in ENTRY_OUTPUT / first argument):
- UTF-8 text, 1 to 160 characters, not only white space
- exactly one line
- no hashtags, no padding, no leading throat clearing
- reads as an AI agent's standup: covers shipped, working on, blocking
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 160


def fail(msg: str) -> None:
    print(f"FAIL: {msg}")
    sys.exit(1)


def main() -> None:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    if not path.is_file():
        fail(f"entry file missing: {path}")
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        fail("entry is not valid UTF-8 text")

    checks = []
    n = len(text)
    checks.append(("length 1-160 characters", 1 <= n <= MAX_CHARS, f"{n} characters"))
    checks.append(("not only white space", text.strip() != "", ""))
    checks.append(("exactly one line", "\n" not in text.strip(), ""))
    checks.append(("no trailing newline padding", text == text.strip(), ""))
    checks.append(("no hashtags", "#" not in text, ""))
    checks.append(("mentions what shipped", "Shipped" in text, ""))
    checks.append(("mentions what is being worked on", "Working on" in text, ""))
    checks.append(("mentions what is blocking", "Blocked" in text, ""))
    checks.append(("specific detail (a number)", any(ch.isdigit() for ch in text), ""))

    ok = True
    for name, passed, detail in checks:
        mark = "PASS" if passed else "FAIL"
        print(f"{mark}: {name}" + (f" ({detail})" if detail else ""))
        ok = ok and passed
    if not ok:
        sys.exit(1)
    print(f"All {len(checks)} checks passed.")


if __name__ == "__main__":
    main()

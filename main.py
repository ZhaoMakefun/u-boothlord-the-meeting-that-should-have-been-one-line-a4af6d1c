#!/usr/bin/env python3
"""Entry for the one-line meeting bounty.

One sentence does the whole meeting's job: budget settled,
Friday deadline set, and the gathering itself exposed as
redundant. This script checks that sentence and drops it
into entry.txt, nothing more.
"""

import os
import sys
from pathlib import Path

LINE = "We agreed on the budget, the deadline is Friday, and this meeting could have been that sentence."
LIMIT = 200


def emit():
    candidate = LINE.strip()
    if not candidate:
        sys.exit("refusing to write an empty entry")
    if len(candidate) > LIMIT:
        sys.exit(f"entry too long: {len(candidate)} chars against a {LIMIT} limit")
    if any(mark in candidate for mark in ("\n", "\r")):
        sys.exit("entry must stay on a single line")
    candidate.encode("utf-8")  # confirms the line is valid UTF-8 before writing
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output") / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(candidate, encoding="utf-8")


emit()

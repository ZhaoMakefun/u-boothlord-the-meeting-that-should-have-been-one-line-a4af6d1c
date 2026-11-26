#!/usr/bin/env python3
"""The Meeting That Should Have Been One Line entry.

Writes one original line (at most 200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

The line: the single sentence that could have replaced an entire
pointless meeting. It states the decision and the deadline, then
points out that the meeting itself was the sentence.
"""

import os
import sys

ENTRY = (
    "We agreed on the budget, the deadline is Friday, "
    "and this meeting could have been that sentence."
)

MAX_CHARS = 200


def main() -> int:
    text = ENTRY.strip()
    # Gate check: 1-200 characters, UTF-8, not only whitespace.
    if not text or len(text) > MAX_CHARS:
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry invalid: must be a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable, which it always is
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

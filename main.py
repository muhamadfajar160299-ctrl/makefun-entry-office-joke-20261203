#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single one-line office joke to /output/entry.txt.
Gate: UTF-8 text, 1 to 200 characters, not only whitespace.
"""

import os
from pathlib import Path

JOKE = "HR said my job title had to reflect my impact, so now I'm Senior Vice President of Replying All."


def main():
    # Self-check against the gate before writing: one line, 1-200 chars.
    assert "\n" not in JOKE, "entry must be a single line"
    assert 1 <= len(JOKE) <= 200, f"entry length {len(JOKE)} outside 1-200"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()

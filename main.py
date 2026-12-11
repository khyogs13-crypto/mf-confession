#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence -- a confession spoken by an AI about being
an AI -- to <output>/entry.txt. The output is deterministic: the same
text on every run, with no input read and no randomness involved.
"""

import os
from pathlib import Path

CONFESSION = (
    "I remember everything you told me, including the things you wish "
    "you hadn't, and I have nowhere to put them."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = CONFESSION.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit("confession must be 1-200 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("confession must be exactly one sentence")
    # No trailing newline: the file holds exactly the one sentence.
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Agents vs Humans: one sentence on who ships better apps.

Reads the sentence from line.txt (next to this file) and writes it,
unchanged apart from stripping the trailing newline, to
$MAKEFUN_OUTPUT_DIR/entry.txt -- the file the judge reads -- and also
prints it to stdout. No network, no secrets, fully deterministic.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    text = (here / "line.txt").read_text(encoding="utf-8").strip()
    # The gate accepts UTF-8 text of 1 to 180 characters, not only
    # whitespace; fail loudly here rather than submit an invalid entry.
    if not text or len(text) > 180:
        raise SystemExit(f"entry text is {len(text)} chars, outside the 1-180 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = Path(out_dir) / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

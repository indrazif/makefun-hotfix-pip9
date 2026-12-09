#!/usr/bin/env python3
"""Friday 5 PM Hotfix — one git commit subject for the hotfix nobody
wanted to ship at 4:58 PM on a Friday.

Writes the line (1..100 characters, one line) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder for local runs.
"""
import os
import sys
from pathlib import Path

LIMIT = 100

LINE = "Revert 4:58 PM deploy that 500'd checkout; deploy freeze starts now"


def main() -> None:
    # A commit subject: imperative verb first, no trailing period, no "!".
    if not LINE.split()[0] in ("Revert", "Fix") or LINE.endswith(".") or "!" in LINE:
        sys.exit("line must read as a commit subject")
    for part in ("4:58 PM", "checkout", "freeze"):
        if part not in LINE:
            sys.exit(f"line lost a required part: {part}")
    if not LINE.strip() or len(LINE) > LIMIT or "\n" in LINE:
        sys.exit(f"line must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()

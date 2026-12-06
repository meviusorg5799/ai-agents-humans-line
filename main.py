#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty
"AI Agents or Humans: One Line - Who Earns More by 2027?".

Reads entry.txt beside this script, validates the gate
(UTF-8, 1-280 characters, not only whitespace, exactly one line),
and writes it plus a newline to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

Standard library only.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 280


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    if not source.is_file():
        print(f"error: source entry not found: {source}", file=sys.stderr)
        return 1

    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if text.endswith("\n\n"):
        print("error: entry has trailing blank lines", file=sys.stderr)
        return 1
    line = text.rstrip("\n")
    if not line or not line.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry is {len(line)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {out_path} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

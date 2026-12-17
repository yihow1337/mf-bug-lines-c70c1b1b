#!/usr/bin/env python3
"""Write this entry's bug-report subject line to the competition output dir.

Reads the line from entry.txt (next to this file) and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def line() -> str:
    """The subject line, read from entry.txt and checked against the gate."""
    text = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= 200:
        sys.exit("entry.txt must hold 1-200 characters of text")
    return text


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # write_bytes keeps the output byte-identical on every run and platform.
    target.write_bytes(line().encode("utf-8"))
    print(f"wrote {target}")


if __name__ == "__main__":
    main()
